"""SQLite storage: users, profiles, activity streaks, assessments, roadmap
tasks, project ideas, project reviews, badges and tutor notifications.

Uses only the Python standard library.
"""
import hashlib
import json
import os
import secrets
import sqlite3
from datetime import date, datetime, timedelta

DB_PATH = os.environ.get("PATHPILOT_DB", "pathpilot.db")


def _conn():
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with _conn() as c:
        c.executescript("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            pw_hash TEXT NOT NULL,
            salt TEXT NOT NULL,
            display_name TEXT,
            avatar TEXT DEFAULT '🦊',
            color TEXT DEFAULT '#2563EB',
            target_role TEXT,
            bio TEXT DEFAULT '',
            photo TEXT,
            theme TEXT DEFAULT 'light',
            created_at TEXT
        );
        CREATE TABLE IF NOT EXISTS activity (
            user_id INTEGER, day TEXT, PRIMARY KEY (user_id, day)
        );
        CREATE TABLE IF NOT EXISTS assessments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER, role TEXT, scores TEXT, created_at TEXT
        );
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER, week INTEGER, week_title TEXT,
            title TEXT, resource TEXT, done INTEGER DEFAULT 0, done_at TEXT
        );
        CREATE TABLE IF NOT EXISTS project_ideas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER, title TEXT, description TEXT,
            skills TEXT, difficulty TEXT
        );
        CREATE TABLE IF NOT EXISTS submissions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER, title TEXT, link TEXT, description TEXT,
            score INTEGER, review TEXT, created_at TEXT
        );
        CREATE TABLE IF NOT EXISTS badges (
            user_id INTEGER, badge_id TEXT, earned_at TEXT,
            PRIMARY KEY (user_id, badge_id)
        );
        CREATE TABLE IF NOT EXISTS notifications (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER, message TEXT, kind TEXT,
            created_at TEXT, read INTEGER DEFAULT 0
        );
        """)
        # upgrade databases made by the first version of the app
        cols = {r["name"] for r in c.execute("PRAGMA table_info(users)")}
        if "photo" not in cols:
            c.execute("ALTER TABLE users ADD COLUMN photo TEXT")
        if "theme" not in cols:
            c.execute("ALTER TABLE users ADD COLUMN theme TEXT DEFAULT 'light'")
        if "skill_prefs" not in cols:
            c.execute("ALTER TABLE users ADD COLUMN skill_prefs TEXT")


def _now():
    return datetime.now().isoformat(timespec="seconds")


# ------------------------------------------------------------------ auth ---
def _hash(password, salt):
    return hashlib.pbkdf2_hmac("sha256", password.encode(), salt.encode(), 200_000).hex()


def create_user(username, password, display_name):
    """Returns the new user id, or None if the username is taken."""
    username = username.strip().lower()
    salt = secrets.token_hex(16)
    try:
        with _conn() as c:
            cur = c.execute(
                "INSERT INTO users (username, pw_hash, salt, display_name, created_at) VALUES (?,?,?,?,?)",
                (username, _hash(password, salt), salt, display_name.strip() or username, _now()))
            return cur.lastrowid
    except sqlite3.IntegrityError:
        return None


def verify_user(username, password):
    """Returns the user id if the password is correct, else None."""
    with _conn() as c:
        row = c.execute("SELECT * FROM users WHERE username=?", (username.strip().lower(),)).fetchone()
    if row and secrets.compare_digest(row["pw_hash"], _hash(password, row["salt"])):
        return row["id"]
    return None


def get_user(user_id):
    with _conn() as c:
        row = c.execute("SELECT * FROM users WHERE id=?", (user_id,)).fetchone()
    return dict(row) if row else None


def update_profile(user_id, **fields):
    allowed = {"display_name", "avatar", "color", "target_role", "bio", "photo", "theme", "skill_prefs"}
    fields = {k: v for k, v in fields.items() if k in allowed}
    if not fields:
        return
    sets = ", ".join(f"{k}=?" for k in fields)
    with _conn() as c:
        c.execute(f"UPDATE users SET {sets} WHERE id=?", (*fields.values(), user_id))


def save_skill_prefs(user_id, prefs):
    """prefs = {"skills": [...], "level": "...", "hours": 6, "goal": "..."}"""
    update_profile(user_id, skill_prefs=json.dumps(prefs))


def get_skill_prefs(user_id):
    """Returns the saved skill preferences dict, or None if the user hasn't set them up yet."""
    user = get_user(user_id)
    try:
        return json.loads(user["skill_prefs"]) if user and user.get("skill_prefs") else None
    except ValueError:
        return None


# -------------------------------------------------------------- streaks ---
def log_activity(user_id, day=None):
    day = (day or date.today()).isoformat()
    with _conn() as c:
        c.execute("INSERT OR IGNORE INTO activity VALUES (?,?)", (user_id, day))


def active_days(user_id):
    with _conn() as c:
        rows = c.execute("SELECT day FROM activity WHERE user_id=?", (user_id,)).fetchall()
    return {date.fromisoformat(r["day"]) for r in rows}


def get_streaks(user_id, today=None):
    """Returns (current_streak, longest_streak) in days."""
    days = active_days(user_id)
    if not days:
        return 0, 0
    today = today or date.today()
    # current streak: counts back from today (or yesterday, so it isn't lost before you log in)
    start = today if today in days else today - timedelta(days=1)
    current = 0
    while start - timedelta(days=current) in days:
        current += 1
    # longest streak ever
    longest, run, prev = 0, 0, None
    for d in sorted(days):
        run = run + 1 if prev and d - prev == timedelta(days=1) else 1
        longest = max(longest, run)
        prev = d
    return current, longest


def was_active_yesterday(user_id):
    return (date.today() - timedelta(days=1)) in active_days(user_id)


# ----------------------------------------------------------- assessment ---
def save_assessment(user_id, role, scores):
    with _conn() as c:
        c.execute("INSERT INTO assessments (user_id, role, scores, created_at) VALUES (?,?,?,?)",
                  (user_id, role, json.dumps(scores), _now()))
    update_profile(user_id, target_role=role)


def get_latest_assessment(user_id):
    with _conn() as c:
        row = c.execute("SELECT * FROM assessments WHERE user_id=? ORDER BY id DESC LIMIT 1",
                        (user_id,)).fetchone()
    if not row:
        return None
    return {"role": row["role"], "scores": json.loads(row["scores"]), "created_at": row["created_at"]}


# -------------------------------------------------------------- roadmap ---
def save_roadmap(user_id, weeks):
    """weeks = [{"week": 1, "title": "...", "tasks": [{"title": "...", "resource": "..."}]}]"""
    with _conn() as c:
        c.execute("DELETE FROM tasks WHERE user_id=?", (user_id,))
        for w in weeks:
            for t in w.get("tasks", []):
                c.execute("INSERT INTO tasks (user_id, week, week_title, title, resource) VALUES (?,?,?,?,?)",
                          (user_id, int(w.get("week", 1)), w.get("title", ""),
                           t.get("title", ""), t.get("resource", "")))


def get_tasks(user_id):
    with _conn() as c:
        rows = c.execute("SELECT * FROM tasks WHERE user_id=? ORDER BY week, id", (user_id,)).fetchall()
    return [dict(r) for r in rows]


def set_task_done(user_id, task_id, done):
    with _conn() as c:
        c.execute("UPDATE tasks SET done=?, done_at=? WHERE id=? AND user_id=?",
                  (1 if done else 0, _now() if done else None, task_id, user_id))


def roadmap_progress(user_id):
    """Returns (done, total)."""
    tasks = get_tasks(user_id)
    return sum(t["done"] for t in tasks), len(tasks)


# ------------------------------------------------------------- projects ---
def save_project_ideas(user_id, ideas):
    with _conn() as c:
        c.execute("DELETE FROM project_ideas WHERE user_id=?", (user_id,))
        for p in ideas:
            skills = p.get("skills", [])
            c.execute("INSERT INTO project_ideas (user_id, title, description, skills, difficulty) VALUES (?,?,?,?,?)",
                      (user_id, p.get("title", ""), p.get("description", ""),
                       ", ".join(skills) if isinstance(skills, list) else str(skills),
                       p.get("difficulty", "")))


def get_project_ideas(user_id):
    with _conn() as c:
        rows = c.execute("SELECT * FROM project_ideas WHERE user_id=?", (user_id,)).fetchall()
    return [dict(r) for r in rows]


def save_submission(user_id, title, link, description, score, review):
    with _conn() as c:
        c.execute("INSERT INTO submissions (user_id, title, link, description, score, review, created_at) "
                  "VALUES (?,?,?,?,?,?,?)",
                  (user_id, title, link, description, int(score), json.dumps(review), _now()))


def get_submissions(user_id):
    with _conn() as c:
        rows = c.execute("SELECT * FROM submissions WHERE user_id=? ORDER BY id DESC", (user_id,)).fetchall()
    out = []
    for r in rows:
        d = dict(r)
        d["review"] = json.loads(d["review"])
        out.append(d)
    return out


# --------------------------------------------------------------- badges ---
def award_badge(user_id, badge_id):
    """Returns True if the badge is newly earned."""
    with _conn() as c:
        cur = c.execute("INSERT OR IGNORE INTO badges VALUES (?,?,?)", (user_id, badge_id, _now()))
        return cur.rowcount == 1


def get_badges(user_id):
    with _conn() as c:
        rows = c.execute("SELECT * FROM badges WHERE user_id=? ORDER BY earned_at", (user_id,)).fetchall()
    return {r["badge_id"]: r["earned_at"] for r in rows}


# -------------------------------------------------------- notifications ---
def add_notification(user_id, message, kind="tutor"):
    with _conn() as c:
        c.execute("INSERT INTO notifications (user_id, message, kind, created_at) VALUES (?,?,?,?)",
                  (user_id, message, kind, _now()))


def get_notifications(user_id, limit=20):
    with _conn() as c:
        rows = c.execute("SELECT * FROM notifications WHERE user_id=? ORDER BY id DESC LIMIT ?",
                         (user_id, limit)).fetchall()
    return [dict(r) for r in rows]


def unread_count(user_id):
    with _conn() as c:
        return c.execute("SELECT COUNT(*) FROM notifications WHERE user_id=? AND read=0",
                         (user_id,)).fetchone()[0]


def mark_all_read(user_id):
    with _conn() as c:
        c.execute("UPDATE notifications SET read=1 WHERE user_id=?", (user_id,))


def last_notification_day(user_id, kind):
    with _conn() as c:
        row = c.execute("SELECT created_at FROM notifications WHERE user_id=? AND kind=? ORDER BY id DESC LIMIT 1",
                        (user_id, kind)).fetchone()
    return row["created_at"][:10] if row else None
