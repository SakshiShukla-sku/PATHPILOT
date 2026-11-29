"""PathPilot — a personalised, AI-powered career development platform.

Run with:  streamlit run app.py
"""
import html as htmllib
import os
import re
from datetime import date, timedelta

import altair as alt
import pandas as pd
import streamlit as st

import ai
import db
import logic
from data import (BADGES, CAREER_SURVEY, EXPERIENCE_LEVELS, FIELDS, FUN_AVATARS, GOALS, NOT_SURE_GOAL, ROLE_INFO,
                  ROLES, SKILLS, STREAK_MILESTONES, THEME_COLORS, TRAITS)
from graphics import (ANIME_AVATARS, ANIME_FEMALE, ANIME_MALE, avatar_html, avatar_src, bot_svg, chat_avatar,
                      data_uri, hero_svg, process_photo)
from styles import PALETTES, theme_css

st.set_page_config(page_title="PathPilot", page_icon="🧭", layout="wide", initial_sidebar_state="collapsed")
db.init_db()

# Load the Gemini key from .streamlit/secrets.toml if present
if not os.environ.get("GEMINI_API_KEY"):
    try:
        os.environ["GEMINI_API_KEY"] = st.secrets["GEMINI_API_KEY"]
    except Exception:
        pass

PAGES = ["🏠 Home", "🧠 Skills", "🗺️ Roadmap", "🛠️ Projects", "🏅 Badges", "🎨 Profile"]
NOT_SURE_LABEL = "🤔 Not sure"
ALL_LABEL = "✨ All"

# skills grouped by career field (each skill appears once, under the first field that uses it)
SKILL_GROUPS = {}
for _label, _field in FIELDS.items():
    SKILL_GROUPS[_label] = []
for _role, _skills in ROLES.items():
    _label = next(l for l, f in FIELDS.items() if f == ROLE_INFO[_role][0])
    for _s in _skills:
        if not any(_s in v for v in SKILL_GROUPS.values()):
            SKILL_GROUPS[_label].append(_s)


# ============================================================== helpers ===
def html(markup):
    st.markdown(markup, unsafe_allow_html=True)


def plate(icon, title, sub="", small=False):
    """A visible name plate (title banner) shown at the top of every tab."""
    html(f"<div class='pp-plate{' small' if small else ''}'><div class='ic' style='color:#fff'>{icon}</div>"
         f"<div><div class='nm'>{esc(title)}</div>{f'<div class=sub>{esc(sub)}</div>' if sub else ''}</div></div>")


def celebrate(new_badges):
    if new_badges:
        st.balloons()
        for b in new_badges:
            st.toast(f"{BADGES[b]['icon']} Badge unlocked: {BADGES[b]['name']}!")


def refresh_badges():
    st.session_state.setdefault("pending_celebration", []).extend(logic.check_badges(st.session_state.user_id))


def next_streak_goal(longest):
    return next((m for m in STREAK_MILESTONES if longest < m), None)


def esc(text):
    return htmllib.escape(str(text or ""))


def md_inline(text):
    """Escape text, then turn **bold**, *italic* and new lines into HTML (markdown isn't parsed inside HTML)."""
    t = esc(text)
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
    t = re.sub(r"\*(.+?)\*", r"<i>\1</i>", t)
    return t.replace("\n", "<br>")


def bar_html(fraction, label=""):
    pct = max(0, min(100, round(fraction * 100)))
    return f"<div class='pp-bar'><div style='width:{pct}%'></div></div><small>{label}</small>"


def bar(fraction, label=""):
    html(bar_html(fraction, label))


def skill_chart(scores, user):
    dark = user.get("theme") == "dark"
    pal = PALETTES["dark" if dark else "light"]
    df = pd.DataFrame({"Skill": list(scores), "Score": list(scores.values())})
    base = alt.Chart(df).encode(
        y=alt.Y("Skill:N", sort="-x", title=None),
        x=alt.X("Score:Q", scale=alt.Scale(domain=[0, 100]), title=None))
    bars = base.mark_bar(cornerRadiusEnd=8, size=20).encode(
        color=alt.condition(alt.datum.Score < 60, alt.value("#F59E0B"), alt.value(user["color"])),
        tooltip=["Skill", "Score"])
    labels = base.mark_text(align="left", dx=6, fontWeight="bold", color=pal["text"]).encode(text="Score:Q")
    chart = ((bars + labels).properties(height=46 * len(df))
             .configure(background="transparent")
             .configure_axis(labelColor=pal["text"], gridColor=pal["border"], domain=False, ticks=False,
                             labelFontSize=13, labelLimit=200)
             .configure_view(strokeWidth=0))
    st.altair_chart(chart, use_container_width=True, theme=None)
    html("<small>🟧 Orange bars are skill gaps (below 60)</small>")


# ================================================================ auth ===
def auth_page():
    st.markdown(theme_css("#4F46E5", "light"), unsafe_allow_html=True)
    left, right = st.columns([1.15, 1], gap="large")
    with left:
        html("""<div class='pp-brand' style='margin-top:20px'><div class='logo'>🧭</div>
                <div>PathPilot<small>Your AI career co-pilot</small></div></div>""")
        html("<h1 style='font-size:2.6rem;line-height:1.1;margin:28px 0 10px'>Find your gaps.<br>Follow your path."
             "<br><span style='color:#4F46E5'>Level up daily.</span></h1>")
        html("<p style='font-size:1.05rem;color:#64748B'>Take a quick skill quiz, get an AI roadmap for 14 careers "
             "across tech, design, business and media, build real projects and collect badges as you grow.</p>")
        html(f"<div style='max-width:420px'>{hero_svg('#4F46E5')}</div>")
    with right:
        html("<div style='height:60px'></div>")
        tab_in, tab_up = st.tabs(["Sign in", "Create account"])
        with tab_in:
            plate("🔐", "Welcome back", "Sign in to continue your journey", small=True)
            with st.form("signin"):
                u = st.text_input("Username")
                p = st.text_input("Password", type="password")
                if st.form_submit_button("Sign in →", use_container_width=True):
                    uid = db.verify_user(u, p)
                    if uid:
                        login(uid)
                    else:
                        st.error("Wrong username or password.")
        with tab_up:
            plate("✨", "Join PathPilot", "Create a free account in 10 seconds", small=True)
            with st.form("signup"):
                name = st.text_input("Your name")
                u = st.text_input("Choose a username")
                p = st.text_input("Choose a password (min 6 characters)", type="password")
                if st.form_submit_button("Create my account ✨", use_container_width=True):
                    if len(u.strip()) < 3 or len(p) < 6:
                        st.error("Username needs 3+ characters and password 6+.")
                    else:
                        uid = db.create_user(u, p, name)
                        if uid:
                            db.add_notification(uid, f"🎉 Welcome to PathPilot, {name or u}! I'm your AI tutor. "
                                                     "Start with the Skills tab.", kind="welcome")
                            login(uid)
                        else:
                            st.error("That username is taken.")


def login(uid):
    st.session_state.user_id = uid
    st.session_state.pending_celebration = logic.daily_checkin(uid)
    st.session_state.chat = []
    st.session_state.onboarding_skipped = False
    st.rerun()


# ============================================================== header ===
def toggle_theme():
    db.update_profile(st.session_state.user_id, theme="dark" if st.session_state.dark_toggle else "light")


def header(user):
    uid = user["id"]
    streak, _ = db.get_streaks(uid)
    c_brand, c_streak, c_mode, c_bell, c_set, c_me = st.columns([3.2, 1.1, 1.1, 0.9, 0.9, 1.6],
                                                                 vertical_alignment="center")
    with c_brand:
        html("<div class='pp-brand'><div class='logo'>🧭</div><div>PathPilot<small>Your AI career co-pilot</small>"
             "</div></div>")
    with c_streak:
        html(f"<div style='font-weight:700'>🔥 {streak} day{'s' if streak != 1 else ''}</div>")
    with c_mode:
        st.toggle("🌙 Dark", value=user["theme"] == "dark", key="dark_toggle", on_change=toggle_theme)
    with c_bell:
        unread = db.unread_count(uid)
        with st.popover(f"🔔 {unread}" if unread else "🔔", use_container_width=True):
            html("<div class='pp-section'>Tutor inbox</div>")
            for n in db.get_notifications(uid, 12):
                html(f"<div class='pp-msg'>{'🆕 ' if not n['read'] else ''}{md_inline(n['message'])}<br>"
                     f"<small>{n['created_at'].replace('T', ' ')[:16]}</small></div>")
            if st.button("Mark all as read", use_container_width=True):
                db.mark_all_read(uid)
                st.rerun()
    with c_set:
        with st.popover("⚙️", use_container_width=True):
            html("<div class='pp-section'>Settings</div>")
            if ai.ai_enabled():
                st.success("AI connected ✨")
            else:
                key = st.text_input("Gemini API key (optional)", type="password",
                                    help="Free key from aistudio.google.com/apikey. "
                                         "Without it the app uses built-in content.")
                if key:
                    os.environ["GEMINI_API_KEY"] = key
                    st.rerun()
                st.caption("AI: offline mode (built-in content)")
            st.divider()
            st.caption("🎬 Demo tools: show judges the streak badges without waiting days.")
            if st.button("Add 10 past streak days", use_container_width=True):
                cur, _ = db.get_streaks(uid)
                first = date.today() - timedelta(days=cur)
                for i in range(10):
                    db.log_activity(uid, first - timedelta(days=i))
                refresh_badges()
                st.rerun()
            st.divider()
            if st.button("Log out", use_container_width=True):
                st.session_state.clear()
                st.rerun()
    with c_me:
        html(f"<div style='display:flex;align-items:center;gap:10px;justify-content:flex-end'>"
             f"<div style='text-align:right;line-height:1.2'><b>{esc(user['display_name'])}</b><br>"
             f"<small>{user['target_role'] or 'Explorer'}</small></div>{avatar_html(user, 44)}</div>")


# ================================================================ home ===
def home(user):
    uid = user["id"]
    streak, longest = db.get_streaks(uid)
    done, total = db.roadmap_progress(uid)
    badges = db.get_badges(uid)
    role = user["target_role"]

    plate("🏠", "Home", "Your dashboard: streak, progress and today's message")
    if not db.get_skill_prefs(uid):
        html("<div class='pp-banner'><span style='font-size:26px'>📝</span><div style='flex:1;min-width:220px'>"
             "<b>Finish your profile setup</b><br><small>Tell us which skills you like so PathPilot can match careers "
             "and plan your roadmap.</small></div></div>")
        st.button("✨ Finish setup now", on_click=reopen_onboarding, key="finish_setup")
    chips = f"<span class='chip'>{ROLE_INFO[role][1]} {role}</span>" if role in ROLE_INFO else ""
    if user["bio"]:
        chips += f"<span class='chip'>{esc(user['bio'])}</span>"
    html(f"""<div class='pp-hero'><div style='flex:1'>
        <div style='display:flex;align-items:center;gap:14px;margin-bottom:10px'>{avatar_html(user, 62)}</div>
        <h1>Hey {esc(user['display_name'])}! 👋</h1>
        <p>{'Keep going, every small step counts.' if role else 'Pick a career in the Skills tab to get started.'}</p>
        {chips}</div><div class='art'>{hero_svg(user['color'])}</div></div>""")

    pct = round(done / total * 100) if total else 0
    html(f"""<div class='pp-stats'>
      <div class='pp-stat'><div class='ic'>🔥</div><div><div class='v'>{streak}</div><div class='l'>Day streak</div></div></div>
      <div class='pp-stat'><div class='ic'>🏔️</div><div><div class='v'>{longest}</div><div class='l'>Longest streak</div></div></div>
      <div class='pp-stat'><div class='ic'>🗺️</div><div><div class='v'>{pct}%</div><div class='l'>Roadmap · {done}/{total} tasks</div></div></div>
      <div class='pp-stat'><div class='ic'>🏅</div><div><div class='v'>{len(badges)}/{len(BADGES)}</div><div class='l'>Badges</div></div></div>
    </div>""")

    goal = next_streak_goal(longest)
    if goal:
        bar(longest / goal, f"Next streak badge: <b>{goal} days</b> · {goal - longest} to go")

    left, right = st.columns([1.15, 1], gap="large")
    with left:
        daily = [n for n in db.get_notifications(uid, 30) if n["kind"] == "daily"]
        html(f"""<div class='pp-card accent' style='display:flex;gap:14px;align-items:flex-start;margin-top:16px'>
            <img src='{data_uri(bot_svg(user['color']))}' style='width:52px;height:52px;border-radius:14px;
            background:linear-gradient(135deg,var(--accent),var(--accent2));padding:4px'/>
            <div><h4>Message from your AI tutor</h4>{md_inline(daily[0]['message']) if daily else 'Welcome!'}</div></div>""")
        if st.button("✨ New motivational quote"):
            st.session_state.quote = ai.random_quote()
        if "quote" in st.session_state:
            q, a = st.session_state.quote
            html(f"<div class='pp-card'><i>“{q}”</i><br><small>— {a}</small></div>")

        html("<div class='pp-section'>📌 Up next</div>")
        pending = [t for t in db.get_tasks(uid) if not t["done"]][:3]
        if pending:
            html("".join(f"<div class='pp-card' style='padding:12px 16px'><small>Week {t['week']}</small><br>"
                         f"<b>{esc(t['title'])}</b></div>" for t in pending))
        elif total:
            st.success("Roadmap complete! 🎉 Generate a new one or build a project.")
        else:
            html("<div class='pp-card'>No roadmap yet. Take the quiz in the <b>Skills</b> tab first.</div>")

    with right:
        html("<div class='pp-section' style='margin-top:16px'>📊 Your skill map</div>")
        a = db.get_latest_assessment(uid)
        if a:
            skill_chart(a["scores"], user)
        else:
            html("<div class='pp-card'>Take the skill quiz to see your skill map here.</div>")
        html("<div class='pp-section'>🏅 Recent badges</div>")
        recent = list(badges)[-4:]
        if recent:
            html("<div class='pp-badges'>" + "".join(
                f"<div class='pp-badge got'><div class='icon'>{BADGES[b]['icon']}</div><b>{BADGES[b]['name']}</b></div>"
                for b in reversed(recent)) + "</div>")


# ============================================================== skills ===
def skills(user):
    uid = user["id"]
    a = db.get_latest_assessment(uid)
    picking = st.session_state.get("picking_role", a is None)
    quiz_role = st.session_state.get("quiz_role")

    if quiz_role:
        quiz(user, quiz_role)
    elif picking:
        role_picker(user)
    else:
        plate("🧠", f"Your skills: {a['role']}", f"Assessed on {a['created_at'][:10]}")
        c1, c2 = st.columns([1.4, 1], gap="large")
        with c1:
            skill_chart(a["scores"], user)
        with c2:
            gaps = ai.skill_gaps(a["scores"])
            if gaps:
                html("<div class='pp-card accent'><h4>Skill gaps to work on</h4>" +
                     "".join(f"<span class='pp-tag gap'>{g}</span>" for g in gaps) +
                     "<br><br>Your roadmap focuses on these first.</div>")
            else:
                html("<div class='pp-card accent'><h4>No major gaps 🎯</h4>You're in great shape for this role.</div>")
            html("<div class='pp-card'>👉 Open the <b>🗺️ Roadmap</b> tab to get your personalised plan.</div>")
            b1, b2 = st.columns(2)
            if b1.button("🔁 Retake quiz", use_container_width=True):
                st.session_state.quiz_role = a["role"]
                st.rerun()
            if b2.button("🔀 Change career", use_container_width=True):
                st.session_state.picking_role = True
                st.rerun()


def choose_not_sure():
    st.session_state.field_filter = NOT_SURE_LABEL


def start_quiz(role):
    st.session_state.quiz_role = role
    st.session_state.picking_role = False


def role_cards(roles, user, cols_n=3):
    fav = set((db.get_skill_prefs(user["id"]) or {}).get("skills", []))
    cols = st.columns(cols_n, gap="medium")
    for i, role in enumerate(roles):
        _, icon, desc = ROLE_INFO[role]
        with cols[i % cols_n]:
            tags = "".join(f"<span class='pp-tag'>{s}</span>" for s in ROLES[role])
            current = " · current" if role == user["target_role"] else ""
            match = len(fav & set(ROLES[role]))
            star = f"<span class='pp-tag' style='background:rgba(245,158,11,.18);color:#D97706'>⭐ {match} of your skills</span>" if match else ""
            html(f"<div class='pp-role'><div class='ic'>{icon}</div><div class='t'>{role}"
                 f"<small>{current}</small></div><div class='d'>{desc}</div>{star}{tags}</div>")
            st.button("Choose →", key=f"pick_{role}", use_container_width=True, on_click=start_quiz, args=(role,))
            html("<div style='height:10px'></div>")


def role_picker(user):
    plate("🎯", "Choose your career", "Browse by field, or pick 🤔 Not sure and we'll help you find your fit.")
    labels = {ALL_LABEL: None}
    for lab, f in FIELDS.items():
        n = sum(1 for r in ROLES if ROLE_INFO[r][0] == f)
        labels[f"{lab} · {n}"] = f
    labels[NOT_SURE_LABEL] = "survey"
    choice = st.radio("Field", list(labels), horizontal=True, key="field_filter", label_visibility="collapsed")
    field = labels[choice]

    if field == "survey":
        career_survey(user)
    elif field is None:
        html("<div class='pp-notsure'><div class='big'>🤔</div><div><b>Not sure what to pick?</b><br>"
             "<small>Take a 2-minute survey and we'll suggest the careers that suit you best.</small></div></div>")
        st.button("Help me decide →", key="help_decide", on_click=choose_not_sure)
        for lab, f in FIELDS.items():
            roles = [r for r in ROLES if ROLE_INFO[r][0] == f]
            plate(lab.split()[0], f"{lab.split(' ', 1)[1]} careers", f"{len(roles)} careers", small=True)
            role_cards(roles, user)
    else:
        lab = next(l for l, f in FIELDS.items() if f == field)
        roles = [r for r in ROLES if ROLE_INFO[r][0] == field]
        plate(lab.split()[0], f"{lab.split(' ', 1)[1]} careers", f"{len(roles)} careers · pick one to take a 2-minute skill check", small=True)
        role_cards(roles, user)

    if db.get_latest_assessment(user["id"]) and st.button("← Back to my results"):
        st.session_state.picking_role = False
        st.rerun()


def retake_survey():
    st.session_state.pop("survey_result", None)
    for i in range(len(CAREER_SURVEY)):
        st.session_state.pop(f"survey_{i}", None)


def career_survey(user):
    uid = user["id"]
    plate("🤔", "Not sure? Let's find your path", "10 quick questions. No right or wrong answers, just be honest!", small=True)
    result = st.session_state.get("survey_result")
    if result:
        ranked, totals = result
        medals = ["🥇", "🥈", "🥉"]
        html("<div class='pp-section'>✨ Your best-fit careers</div>")
        for i, (role, pct) in enumerate(ranked[:3]):
            _, icon, desc = ROLE_INFO[role]
            html(f"<div class='pp-match'><div class='medal'>{medals[i]}</div><div class='body'><b>{icon} {role}</b><br>"
                 f"<small>{desc}</small>{bar_html(pct / 100)}</div><div class='pct'>{pct}%</div></div>")
            st.button(f"Take the {role} skill check →", key=f"survey_pick_{role}", on_click=start_quiz, args=(role,),
                      use_container_width=True)
        top = sorted(totals.items(), key=lambda x: -x[1])[:3]
        html("<div class='pp-card' style='margin-top:14px'><h4>💪 Your strongest traits</h4>" +
             "".join(f"<span class='pp-tag' style='font-size:.85rem'>{TRAITS[t]}</span>" for t, v in top if v) +
             "<br><small>Also worth a look: " + ", ".join(r for r, _ in ranked[3:5]) + "</small></div>")
        st.button("🔁 Retake the survey", key="retake_survey", on_click=retake_survey)
        return

    with st.form("career_survey"):
        answers = {}
        for i, q in enumerate(CAREER_SURVEY):
            answers[i] = st.radio(f"**{i + 1}. {q['q']}**", list(q["options"]), index=None, key=f"survey_{i}")
        submitted = st.form_submit_button("Show my matches ✨", use_container_width=True)
    if submitted:
        left = sum(v is None for v in answers.values())
        if left:
            st.error(f"Please answer all questions ({left} left).")
        else:
            ranked, totals = logic.rank_careers(answers)
            st.session_state.survey_result = (ranked, totals)
            db.log_activity(uid)
            db.add_notification(uid, f"🤔 Your career survey says **{ranked[0][0]}** is your best match "
                                     f"({ranked[0][1]}%). Take its skill check to see where you stand!", kind="reminder")
            st.rerun()


def quiz(user, role):
    uid = user["id"]
    plate(ROLE_INFO[role][1], f"Skill check: {role}", "Two short parts: rate yourself, then a 10-question quiz")
    st.caption("Rate yourself honestly, then answer 10 quick questions. Score = 40% self-rating + 60% quiz.")
    if st.button("← Pick a different career"):
        st.session_state.quiz_role = None
        st.session_state.picking_role = True
        st.rerun()

    with st.form("quiz"):
        html("<div class='pp-section'>Part 1 · How confident are you?</div>")
        ratings = {}
        c1, c2 = st.columns(2)
        for i, skill in enumerate(ROLES[role]):
            ratings[skill] = (c1 if i % 2 == 0 else c2).slider(
                f"**{skill}**", 0, 5, 2, help="0 = never heard of it · 5 = could teach it")
        html("<div class='pp-section' style='margin-top:14px'>Part 2 · Quick quiz</div>")
        answers = {}
        for skill in ROLES[role]:
            html(f"<span class='pp-tag' style='font-size:.85rem'>{skill}</span>")
            for i, q in enumerate(SKILLS[skill]["questions"]):
                answers[(skill, i)] = st.radio(q["q"], q["options"], index=None, key=f"{role}_{skill}_{i}")
        submitted = st.form_submit_button("See my results 🚀", use_container_width=True)

    if submitted:
        correct = {}
        for (skill, i), choice in answers.items():
            q = SKILLS[skill]["questions"][i]
            if choice == q["options"][q["answer"]]:
                correct[skill] = correct.get(skill, 0) + 1
        db.save_assessment(uid, role, ai.score_assessment(role, ratings, correct))
        db.log_activity(uid)
        refresh_badges()
        st.session_state.quiz_role = None
        st.session_state.picking_role = False
        st.rerun()


# ============================================================= roadmap ===
def toggle_task(task_id):
    uid = st.session_state.user_id
    done = st.session_state[f"task_{task_id}"]
    db.set_task_done(uid, task_id, done)
    if done:
        db.log_activity(uid)
    refresh_badges()


def roadmap(user):
    uid = user["id"]
    plate("🗺️", "Your AI roadmap", "A week-by-week plan built around your skill gaps")
    a = db.get_latest_assessment(uid)
    if not a:
        html("<div class='pp-card accent'>Take the quiz in the <b>🧠 Skills</b> tab first so the AI knows "
             "what to focus on.</div>")
        return

    tasks = db.get_tasks(uid)
    with st.expander("⚙️ Generate a new roadmap", expanded=not tasks):
        c1, c2 = st.columns(2)
        weeks = c1.slider("Length (weeks)", 3, 12, 6)
        hours = c2.slider("Hours you can study per week", 2, 20, 6)
        if tasks:
            st.caption("⚠️ This replaces your current roadmap and its progress.")
        if st.button("🪄 Generate my roadmap"):
            with st.spinner("Your AI mentor is planning your path..."):
                plan = ai.generate_roadmap(a["role"], a["scores"], weeks, hours)
            db.save_roadmap(uid, plan)
            db.add_notification(uid, f"🗺️ Your {len(plan)}-week {a['role']} roadmap is ready. "
                                     "Tick off tasks as you go!", kind="reminder")
            refresh_badges()
            st.rerun()

    if not tasks:
        return
    done = sum(t["done"] for t in tasks)
    html(f"<div class='pp-card'><h4>{ROLE_INFO.get(a['role'], ('', '🎯'))[1]} {a['role']} journey</h4>"
         + bar_html(done / len(tasks), f"<b>{done}</b> of {len(tasks)} tasks done · "
                                       f"{round(done / len(tasks) * 100)}%") + "</div>")

    weeks_map = {}
    for t in tasks:
        weeks_map.setdefault((t["week"], t["week_title"]), []).append(t)
    for (week, title), items in weeks_map.items():
        w_done = sum(t["done"] for t in items)
        icon = "✅" if w_done == len(items) else ("🟡" if w_done else "⚪")
        with st.expander(f"{icon}  Week {week} · {title}   ({w_done}/{len(items)})", expanded=0 < len(items) - w_done):
            for t in items:
                c1, c2 = st.columns([6, 1], vertical_alignment="center")
                c1.checkbox(t["title"], value=bool(t["done"]), key=f"task_{t['id']}",
                            on_change=toggle_task, args=(t["id"],))
                if t["resource"]:
                    c2.link_button("Open ↗", t["resource"], use_container_width=True)


# ============================================================ projects ===
def projects(user):
    uid = user["id"]
    plate("🛠️", "Projects", "Get ideas, build them and have your AI tutor review them")
    tab_ideas, tab_submit, tab_history = st.tabs(["💡 Ideas for you", "📤 Get it checked", "📜 My reviews"])

    with tab_ideas:
        plate("💡", "Ideas for you", "Project ideas matched to your skill gaps", small=True)
        a = db.get_latest_assessment(uid)
        if not a:
            html("<div class='pp-card'>Take the skill quiz first so ideas match your gaps.</div>")
        else:
            if st.button("🪄 Suggest projects for me"):
                with st.spinner("Thinking of projects you'll love..."):
                    ideas = ai.suggest_projects(a["role"], a["scores"])
                db.save_project_ideas(uid, ideas)
                st.rerun()
            level = {"Beginner": "🟢", "Intermediate": "🟡", "Advanced": "🔴"}
            ideas = db.get_project_ideas(uid)
            cols = st.columns(2, gap="medium")
            for i, p in enumerate(ideas):
                with cols[i % 2]:
                    tags = "".join(f"<span class='pp-tag'>{s.strip()}</span>" for s in p["skills"].split(",") if s.strip())
                    html(f"<div class='pp-card' style='min-height:170px'><span class='pp-tag'>"
                         f"{level.get(p['difficulty'], '⚪')} {p['difficulty']}</span><h4>{esc(p['title'])}</h4>"
                         f"<div style='color:var(--muted);font-size:.9rem;margin-bottom:8px'>{esc(p['description'])}</div>"
                         f"{tags}</div>")
                    if st.button("I'll build this 💪", key=f"build_{p['id']}", use_container_width=True):
                        st.session_state.project_title = p["title"]
                        st.toast("Great choice! Submit it in 'Get it checked' when you're done. 💪")

    with tab_submit:
        plate("📤", "Get it checked", "Submit a finished project for an AI score and feedback", small=True)
        st.caption("Finished a project? Your AI tutor will review it and score it out of 100.")
        with st.form("submit_project"):
            title = st.text_input("Project title", value=st.session_state.get("project_title", ""))
            link = st.text_input("GitHub / demo link (optional)")
            desc = st.text_area("What does it do? What did you use and learn?", height=120)
            code = st.text_area("Paste key code (optional)", height=160)
            go = st.form_submit_button("Submit for review 🚀", use_container_width=True)
        if go:
            if not title or not desc:
                st.error("Please add a title and a description.")
            else:
                with st.spinner("Your AI tutor is reviewing your project..."):
                    review = ai.review_project(title, desc, link, code)
                db.save_submission(uid, title, link, desc, review["score"], review)
                db.log_activity(uid)
                db.add_notification(uid, f"🛠️ Project **{title}** reviewed: {review['score']}/100.", kind="review")
                refresh_badges()
                st.session_state.last_review = review
                st.rerun()
        if "last_review" in st.session_state:
            show_review(st.session_state.last_review)

    with tab_history:
        plate("📜", "My reviews", "Every project you've had reviewed", small=True)
        subs = db.get_submissions(uid)
        if not subs:
            html("<div class='pp-card'>No reviews yet.</div>")
        for s in subs:
            with st.expander(f"{s['title']}  ·  {s['score']}/100  ·  {s['created_at'][:10]}"):
                if s["link"]:
                    st.markdown(f"🔗 {s['link']}")
                show_review(s["review"])


def show_review(r):
    html(f"<div class='pp-card accent'><h4>Score: {r['score']}/100</h4>"
         + bar_html(r["score"] / 100, esc(r.get("verdict", ""))) + "</div>")
    c1, c2 = st.columns(2)
    c1.markdown("**✅ Strengths**\n" + "\n".join(f"- {s}" for s in r.get("strengths", [])))
    c2.markdown("**🔧 Improve**\n" + "\n".join(f"- {s}" for s in r.get("improvements", [])))
    if r.get("next_step"):
        st.info("👉 Next step: " + r["next_step"])


# ============================================================== badges ===
def badges_page(user):
    uid = user["id"]
    earned = db.get_badges(uid)
    _, longest = db.get_streaks(uid)
    plate("🏅", "Badges", "Collect them all by keeping your streak and finishing tasks")
    bar(len(earned) / len(BADGES), f"You've unlocked <b>{len(earned)} of {len(BADGES)}</b> badges")
    cards = []
    for bid, b in BADGES.items():
        got = bid in earned
        extra = f"Earned {earned[bid][:10]}" if got else "🔒 Locked"
        if not got and bid.startswith("streak_"):
            extra = f"🔒 {longest}/{bid.split('_')[1]} days"
        cards.append(f"<div class='pp-badge {'got' if got else 'locked'}'><div class='icon'>{b['icon']}</div>"
                     f"<b>{b['name']}</b><small>{b['desc']}</small><small><b>{extra}</b></small></div>")
    html("<div class='pp-badges' style='margin-top:14px'>" + "".join(cards) + "</div>")


# ============================================================= profile ===
def pick_avatar(avatar_id):
    db.update_profile(st.session_state.user_id, avatar=avatar_id, photo=None)
    st.toast("Avatar updated! ✨")


def use_photo(photo):
    db.update_profile(st.session_state.user_id, photo=photo)
    st.toast("Profile picture updated! 📸")


def remove_photo():
    db.update_profile(st.session_state.user_id, photo=None)
    st.toast("Photo removed.")


def avatar_grid(user, ids, key_prefix, per_row=6):
    """A grid of avatar tiles, each with a Use button. Picking one saves it straight away."""
    for start in range(0, len(ids), per_row):
        cols = st.columns(per_row, gap="small")
        for col, a in zip(cols, ids[start:start + per_row]):
            with col:
                sel = a == user["avatar"] and not user.get("photo")
                src = avatar_src(a)
                name = ANIME_AVATARS[a]["name"] if a in ANIME_AVATARS else ""
                inner = f"<img src='{src}'/>" if src else f"<div class='emo'>{a}</div>"
                html(f"<div class='pp-av{' sel' if sel else ''}'>{inner}<small>{name or '&nbsp;'}</small>"
                     f"<div class='tick'>{'✓ Selected' if sel else ''}</div></div>")
                st.button("Selected" if sel else "Use", key=f"{key_prefix}_{a}", on_click=pick_avatar, args=(a,),
                          use_container_width=True, disabled=sel)


def avatar_tabs(user, key_prefix):
    t_girl, t_boy, t_fun = st.tabs(["👧 Anime girls", "👦 Anime boys", "🦊 Fun icons"])
    with t_girl:
        avatar_grid(user, ANIME_FEMALE, f"{key_prefix}_f")
    with t_boy:
        avatar_grid(user, ANIME_MALE, f"{key_prefix}_m")
    with t_fun:
        avatar_grid(user, FUN_AVATARS, f"{key_prefix}_e")


def photo_uploader(user, key_prefix):
    """Upload or take a photo, preview it as a circle, then confirm with one button."""
    t_up, t_cam = st.tabs(["📁 Upload a photo", "📸 Take a selfie"])
    for tab, kind in ((t_up, "upload"), (t_cam, "camera")):
        with tab:
            if kind == "upload":
                f = st.file_uploader("Drag a photo here or browse (PNG, JPG, WEBP)", type=["png", "jpg", "jpeg", "webp"],
                                     key=f"{key_prefix}_photo_upload")
            else:
                # only start the webcam when asked, so the browser doesn't request camera access on page load
                f = (st.camera_input("Smile! 😄", key=f"{key_prefix}_photo_camera")
                     if st.toggle("Turn on my camera", key=f"{key_prefix}_cam_on") else None)
            if f is None:
                continue
            photo = process_photo(f)
            if not photo:
                st.error("That image is too big. Try one under 1.5 MB.")
                continue
            is_current = photo == user.get("photo")
            c1, c2 = st.columns([1, 2], vertical_alignment="center")
            c1.markdown(f"<img src='{photo}' style='width:110px;height:110px;border-radius:50%;object-fit:cover;"
                        f"box-shadow:0 0 0 4px {user['color']}55'/>", unsafe_allow_html=True)
            with c2:
                st.caption("Preview: we crop it to a square circle for you.")
                st.button("✓ This is your photo" if is_current else "✅ Use this photo", key=f"{key_prefix}_use_{kind}",
                          on_click=use_photo, args=(photo,), disabled=is_current, use_container_width=True)


def skill_prefs_fields(prefix, existing=None):
    """Skill preference widgets, shared by the first-login setup and the Profile page."""
    existing = existing or {}
    html("<div class='pp-section'>🧠 Which skills do you like or want to learn?</div>")
    st.caption("Tap as many as you like. There's a tab for each field.")
    chosen = []
    tabs = st.tabs(list(SKILL_GROUPS))
    for tab, (label, skills) in zip(tabs, SKILL_GROUPS.items()):
        with tab:
            default = [x for x in existing.get("skills", []) if x in skills]
            picked = st.pills(label, skills, selection_mode="multi", default=default,
                              key=f"{prefix}_skills_{label}", label_visibility="collapsed")
            chosen += list(picked or [])
    st.caption(f"Selected: **{len(chosen)}** skill{'s' if len(chosen) != 1 else ''}")
    level = st.select_slider("Your overall experience level", EXPERIENCE_LEVELS,
                             value=existing.get("level") if existing.get("level") in EXPERIENCE_LEVELS else EXPERIENCE_LEVELS[0],
                             key=f"{prefix}_level")
    hours = st.slider("Hours you can learn per week", 1, 30, int(existing.get("hours", 5)), key=f"{prefix}_hours")
    goal = st.radio("What's your main goal?", GOALS, key=f"{prefix}_goal",
                    index=GOALS.index(existing["goal"]) if existing.get("goal") in GOALS else 0)
    return {"skills": chosen, "level": level, "hours": hours, "goal": goal}


def profile(user):
    uid = user["id"]
    plate("🎨", "Customise your profile", "Photo or avatar, name, bio, colours and skill preferences")
    left, right = st.columns([1.35, 1], gap="large")
    with left:
        html("<div class='pp-section'>📸 Profile picture</div>")
        html(f"<div class='pp-photo-card'>{avatar_html(user, 84)}<div><div class='now'>"
             f"{'Your photo' if user['photo'] else 'Your avatar'}</div><ul><li>Upload a photo, take a selfie or "
             f"pick an anime avatar</li><li>Photos are cropped to a square automatically</li></ul></div></div>")
        photo_uploader(user, "prof")
        if user["photo"]:
            st.button("🗑️ Remove my photo", on_click=remove_photo, key="remove_photo")
        html("<div class='pp-section' style='margin-top:14px'>🎭 Or choose an avatar</div>")
        avatar_tabs(user, "prof")

        html("<div class='pp-section' style='margin-top:12px'>🙂 About you</div>")
        name = st.text_input("Display name", user["display_name"])
        bio = st.text_input("Short bio", user["bio"], max_chars=60, placeholder="e.g. AIML student · anime fan")

        html("<div class='pp-section' style='margin-top:12px'>🎨 Theme colour</div>")
        names = list(THEME_COLORS) + ["Custom"]
        current = next((n for n, c in THEME_COLORS.items() if c.lower() == user["color"].lower()), "Custom")
        choice = st.radio("Theme", names, index=names.index(current), horizontal=True, label_visibility="collapsed")
        color = st.color_picker("Custom colour", user["color"]) if choice == "Custom" else THEME_COLORS[choice]
        st.caption("Tip: switch light/dark mode with the 🌙 toggle at the top.")
        if st.button("💾 Save profile", use_container_width=True):
            db.update_profile(uid, display_name=name or user["display_name"], bio=bio, color=color)
            st.toast("Profile saved! 🎨")
            st.rerun()

        html("<div class='pp-section' style='margin-top:18px'>🎯 Skill preferences</div>")
        with st.expander("Edit my skill preferences", expanded=not db.get_skill_prefs(uid)):
            prefs = skill_prefs_fields("prof_pref", db.get_skill_prefs(uid))
            if st.button("💾 Save skill preferences", use_container_width=True):
                db.save_skill_prefs(uid, prefs)
                st.toast("Skill preferences saved! 🎯")
                st.rerun()

    with right:
        html("<div class='pp-section'>Preview</div>")
        preview = dict(user)
        earned = "".join(BADGES[b]["icon"] for b in db.get_badges(uid))
        streak, _ = db.get_streaks(uid)
        html(f"""<div class='pp-profile-card' style='background:linear-gradient(135deg,{color},var(--accent2))'>
            {avatar_html(preview, 110)}<h3>{esc(name)}</h3><div>{esc(bio)}</div>
            <div style='margin-top:10px;font-weight:600'>{user['target_role'] or 'Explorer'} · 🔥 {streak}</div>
            <div style='margin-top:12px;font-size:22px;letter-spacing:4px'>{earned}</div></div>""")


# ======================================================== first-login setup ===
def finish_onboarding():
    uid = st.session_state.user_id
    prefs = {"skills": [], "level": st.session_state.get("onb_level", EXPERIENCE_LEVELS[0]),
             "hours": st.session_state.get("onb_hours", 5), "goal": st.session_state.get("onb_goal", GOALS[0])}
    for label in SKILL_GROUPS:
        prefs["skills"] += list(st.session_state.get(f"onb_skills_{label}") or [])
    if not prefs["skills"] and prefs["goal"] != NOT_SURE_GOAL:
        st.session_state.onb_error = "Pick at least one skill, or choose 'Not sure yet' as your goal. You can also skip for now."
        return
    st.session_state.pop("onb_error", None)
    db.save_skill_prefs(uid, prefs)
    st.toast("Profile setup complete! 🎉")
    if prefs["goal"] == NOT_SURE_GOAL:
        st.session_state.nav = "🧠 Skills"
        st.session_state.picking_role = True
        st.session_state.field_filter = NOT_SURE_LABEL


def skip_onboarding():
    st.session_state.onboarding_skipped = True
    st.session_state.pop("onb_error", None)
    uid = st.session_state.user_id
    if db.last_notification_day(uid, "setup") != date.today().isoformat():
        db.add_notification(uid, "📝 You skipped profile setup. Finish it anytime from the Home tab or Profile → "
                                 "Skill preferences.", kind="setup")
    st.toast("No problem! You can finish setup later from Home or Profile.")


def reopen_onboarding():
    st.session_state.onboarding_skipped = False


def onboarding(user):
    html("<div class='pp-brand' style='margin:4px 0 6px'><div class='logo'>🧭</div><div>PathPilot</div></div>")
    plate("🚀", f"Welcome, {user['display_name']}! Let's set up your profile",
          "Takes about a minute. It helps PathPilot match careers and plan your roadmap.")
    html("<div class='pp-steps'><span class='on'>1 · Avatar</span><span class='on'>2 · Skills</span>"
         "<span class='on'>3 · Level & goal</span></div>")

    html("<div class='pp-section'>🎭 Pick your avatar <small>(optional)</small></div>")
    with st.expander("Choose an anime avatar or icon", expanded=False):
        avatar_tabs(user, "onb")
    st.caption("You can also upload a photo later in the Profile tab.")

    skill_prefs_fields("onb")
    if st.session_state.get("onb_error"):
        st.error(st.session_state.onb_error)
    c1, c2 = st.columns(2)
    c1.button("✅ Save & continue", key="onb_save", type="primary", on_click=finish_onboarding, use_container_width=True)
    c2.button("⏭️ Skip, I'll set up later", key="onb_skip", on_click=skip_onboarding, use_container_width=True)


# ===================================================== floating AI tutor ===
def ask_tutor(question):
    st.session_state.chat.append({"role": "user", "content": question})
    st.session_state.chat.append({"role": "assistant",
                                  "content": ai.tutor_reply(st.session_state.chat, st.session_state.tutor_context)})
    db.log_activity(st.session_state.user_id)


def floating_tutor(user):
    uid = user["id"]
    a = db.get_latest_assessment(uid)
    streak, _ = db.get_streaks(uid)
    done, total = db.roadmap_progress(uid)
    st.session_state.tutor_context = (
        f"Name: {user['display_name']}. Target role: {user['target_role'] or 'undecided'}. "
        f"Skill scores: {a['scores'] if a else 'not assessed'}. Streak: {streak} days. "
        f"Roadmap progress: {done}/{total} tasks.")
    chat = st.session_state.setdefault("chat", [])

    with st.container(key="fab"):
        with st.popover("AI tutor"):
            with st.container(key="chatpanel"):
                html(f"<div class='pp-chat-head'><img src='{data_uri(bot_svg(user['color']))}'/>"
                     f"<div><b>Pilot, your AI tutor</b><span>{'Online ✨' if ai.ai_enabled() else 'Offline mode'}"
                     f"</span></div></div>")
                box = st.container(height=320, border=False)
                with box:
                    with st.chat_message("assistant", avatar="🤖"):
                        st.markdown(f"Hi {user['display_name']}! Ask me about careers, concepts, "
                                    "interview prep or what to learn next.")
                    for m in chat:
                        with st.chat_message(m["role"], avatar=chat_avatar(user) if m["role"] == "user" else "🤖"):
                            st.markdown(m["content"])
                if not chat:
                    c1, c2, c3 = st.columns(3)
                    for col, q in zip((c1, c2, c3), ("What next?", "Interview tips", "Motivate me")):
                        col.button(q, key=f"sugg_{q}", on_click=ask_tutor, args=(q,), use_container_width=True)
                with st.form("tutor_form", clear_on_submit=True, border=False):
                    c1, c2 = st.columns([5, 1.3], vertical_alignment="bottom")
                    msg = c1.text_input("Message", placeholder="Ask anything...", label_visibility="collapsed")
                    sent = c2.form_submit_button("Send", use_container_width=True)
                if sent and msg.strip():
                    with st.spinner("Thinking..."):
                        ask_tutor(msg.strip())
                    st.rerun()


# ================================================================ main ===
def main():
    if "user_id" not in st.session_state:
        auth_page()
        return
    user = db.get_user(st.session_state.user_id)
    if not user:
        st.session_state.clear()
        st.rerun()
    st.markdown(theme_css(user["color"], user["theme"] or "light"), unsafe_allow_html=True)
    celebrate(st.session_state.pop("pending_celebration", []))

    if not db.get_skill_prefs(user["id"]) and not st.session_state.get("onboarding_skipped"):
        onboarding(user)
        return

    header(user)
    page = st.radio("Navigation", PAGES, horizontal=True, key="nav", label_visibility="collapsed")

    # Every few tab switches, the tutor drops a motivational quote
    if st.session_state.get("last_page") != page:
        st.session_state.last_page = page
        st.session_state.views = st.session_state.get("views", 0) + 1
        if st.session_state.views % 4 == 0:
            q, a = ai.random_quote()
            st.toast(f"🤖 Pilot says: “{q}” — {a}")

    {"🏠 Home": home, "🧠 Skills": skills, "🗺️ Roadmap": roadmap, "🛠️ Projects": projects,
     "🏅 Badges": badges_page, "🎨 Profile": profile}[page](user)
    floating_tutor(user)


main()
