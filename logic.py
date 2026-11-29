"""Game logic: badge checks and daily tutor reminders."""
from datetime import date

import ai
import db
from data import BADGES, CAREER_SURVEY, ROLE_TRAITS, STREAK_MILESTONES, TRAITS


def check_badges(user_id):
    """Award every badge the user now qualifies for. Returns the list of newly earned badge ids."""
    new = []

    def give(badge_id):
        if db.award_badge(user_id, badge_id):
            new.append(badge_id)
            b = BADGES[badge_id]
            db.add_notification(user_id, f"{b['icon']} New badge unlocked: **{b['name']}**! {b['desc']}.",
                                kind="badge")

    give("welcome")
    _, longest = db.get_streaks(user_id)
    for days in STREAK_MILESTONES:
        if longest >= days:
            give(f"streak_{days}")
    if db.get_latest_assessment(user_id):
        give("first_quiz")
    done, total = db.roadmap_progress(user_id)
    if total:
        give("first_roadmap")
        if done >= 1:
            give("first_task")
        if done / total >= 0.25:
            give("roadmap_25")
        if done == total:
            give("roadmap_100")
    n_projects = len(db.get_submissions(user_id))
    if n_projects >= 1:
        give("first_project")
    if n_projects >= 5:
        give("five_projects")
    return new


def daily_checkin(user_id):
    """Run once per login: log activity, send the tutor's daily reminder and quote."""
    user = db.get_user(user_id)
    missed_yesterday = not db.was_active_yesterday(user_id) and db.active_days(user_id)
    db.log_activity(user_id)
    today = date.today().isoformat()
    if db.last_notification_day(user_id, "daily") != today:
        streak, _ = db.get_streaks(user_id)
        done, total = db.roadmap_progress(user_id)
        msg = ai.motivation(user["display_name"], streak, total - done)
        if missed_yesterday and streak == 1:
            msg = "💙 Welcome back! Streaks break, legends restart. " + msg
        db.add_notification(user_id, msg, kind="daily")
        if total and done < total:
            db.add_notification(user_id, f"📌 Reminder: {total - done} roadmap tasks left. "
                                         f"Finish one today to keep your streak going!", kind="reminder")
        if not db.get_latest_assessment(user_id):
            db.add_notification(user_id, "🧠 Take the Skill Assessment so I can build your personal roadmap!",
                                kind="reminder")
    return check_badges(user_id)


def rank_careers(answers):
    """answers = {question_index: chosen option text}. Returns [(role, match_percent), ...] best first,
    plus the user's trait totals, using cosine similarity between the user's traits and each role's profile."""
    totals = {t: 0 for t in TRAITS}
    for i, choice in answers.items():
        for trait, pts in CAREER_SURVEY[i]["options"].get(choice, {}).items():
            totals[trait] += pts
    norm_u = sum(v * v for v in totals.values()) ** .5
    ranked = []
    for role, prof in ROLE_TRAITS.items():
        norm_r = sum(v * v for v in prof.values()) ** .5
        dot = sum(totals[t] * v for t, v in prof.items())
        ranked.append((role, round(100 * dot / (norm_u * norm_r)) if norm_u else 0))
    ranked.sort(key=lambda x: -x[1])
    return ranked, totals
