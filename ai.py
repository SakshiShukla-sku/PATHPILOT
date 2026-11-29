"""AI features powered by Google Gemini (free tier), with offline fallbacks.

If GEMINI_API_KEY is not set, or a request fails, every function returns
sensible built-in content so the app never breaks during a demo.
"""
import json
import os
import random
import re

import requests

from data import QUOTES, ROLES, SKILLS

MODEL = os.environ.get("GEMINI_MODEL", "gemini-2.5-flash")
URL = "https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"


def ai_enabled():
    return bool(os.environ.get("GEMINI_API_KEY"))


def _call(prompt, json_mode=False, history=None):
    """Send a prompt to Gemini. Returns the response text, or None on any failure."""
    key = os.environ.get("GEMINI_API_KEY")
    if not key:
        return None
    contents = list(history or []) + [{"role": "user", "parts": [{"text": prompt}]}]
    body = {"contents": contents, "generationConfig": {"temperature": 0.7}}
    if json_mode:
        body["generationConfig"]["responseMimeType"] = "application/json"
    try:
        r = requests.post(URL.format(model=MODEL), params={"key": key}, json=body, timeout=60)
        r.raise_for_status()
        return r.json()["candidates"][0]["content"]["parts"][0]["text"]
    except Exception as e:  # network error, bad key, quota, unexpected shape...
        print("Gemini error:", e)
        return None


def _json(prompt):
    text = _call(prompt, json_mode=True)
    if not text:
        return None
    text = re.sub(r"^```(?:json)?|```$", "", text.strip(), flags=re.M).strip()
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        return None


# ------------------------------------------------------------- scoring ---
def score_assessment(role, self_ratings, quiz_correct):
    """self_ratings: {skill: 0-5}; quiz_correct: {skill: number correct out of 2}.
    Returns {skill: 0-100}. 40% self-rating, 60% quiz performance."""
    scores = {}
    for skill in ROLES[role]:
        self_part = self_ratings.get(skill, 0) / 5 * 40
        n_q = len(SKILLS[skill]["questions"])
        quiz_part = quiz_correct.get(skill, 0) / n_q * 60
        scores[skill] = round(self_part + quiz_part)
    return scores


def skill_gaps(scores, threshold=60):
    """Skills below the threshold, weakest first."""
    return [s for s, v in sorted(scores.items(), key=lambda kv: kv[1]) if v < threshold]


# ------------------------------------------------------------- roadmap ---
def generate_roadmap(role, scores, weeks=6, hours_per_week=6):
    gaps = skill_gaps(scores) or sorted(scores, key=scores.get)[:2]
    prompt = f"""You are a career mentor for a college student who wants to become a {role}.
Their skill scores (0-100) are: {json.dumps(scores)}. Weakest skills: {gaps}.
They can study {hours_per_week} hours per week.
Create a {weeks}-week learning roadmap focused on the weakest skills first, ending with a mini project.
Each week has 3 or 4 concrete, small tasks. Each task has a free resource (a real, well-known URL).
Return ONLY JSON in this shape:
{{"weeks": [{{"week": 1, "title": "short theme", "tasks": [{{"title": "task", "resource": "https://..."}}]}}]}}"""
    data = _json(prompt)
    if data and isinstance(data.get("weeks"), list) and data["weeks"]:
        return data["weeks"]
    return _fallback_roadmap(role, scores, gaps, weeks)


def _fallback_roadmap(role, scores, gaps, weeks):
    ordered = gaps + [s for s in sorted(scores, key=scores.get) if s not in gaps]
    plan = []
    for i in range(weeks - 1):
        skill = ordered[i % len(ordered)]
        res = SKILLS[skill]["resources"]
        level = "Foundations" if i < len(ordered) else "Practice"
        plan.append({
            "week": i + 1,
            "title": f"{skill}: {level}",
            "tasks": [
                {"title": f"Work through the core lessons of {res[0][0]}", "resource": res[0][1]},
                {"title": f"Write short notes on 5 key {skill} concepts", "resource": res[-1][1]},
                {"title": f"Solve 5 practice problems on {skill}", "resource": res[-1][1]},
            ],
        })
    proj = SKILLS[ordered[0]]["projects"][0]
    plan.append({"week": weeks, "title": "Mini project", "tasks": [
        {"title": f"Build: {proj}", "resource": ""},
        {"title": "Push it to GitHub with a README", "resource": "https://learngitbranching.js.org/"},
        {"title": "Submit it to the AI Tutor for review", "resource": ""},
    ]})
    return plan


# ------------------------------------------------------------ projects ---
def suggest_projects(role, scores, n=4):
    gaps = skill_gaps(scores) or list(scores)[:2]
    prompt = f"""Suggest {n} practical, portfolio-worthy project ideas for a college student aiming to be a {role}.
Skill scores (0-100): {json.dumps(scores)}. Focus on improving: {gaps}.
Mix difficulties (Beginner, Intermediate, Advanced). Make them fun and specific, relevant to India where it helps.
Return ONLY JSON: {{"projects": [{{"title": "...", "description": "2-3 sentences incl. key features",
"skills": ["..."], "difficulty": "Beginner"}}]}}"""
    data = _json(prompt)
    if data and isinstance(data.get("projects"), list) and data["projects"]:
        return data["projects"][:n]
    ideas = []
    for i, skill in enumerate((gaps + list(scores))[:n]):
        ideas.append({"title": SKILLS[skill]["projects"][i % 2],
                      "description": f"A hands-on project to strengthen your {skill} skills for a {role} career.",
                      "skills": [skill],
                      "difficulty": ["Beginner", "Intermediate", "Intermediate", "Advanced"][i % 4]})
    return ideas


def review_project(title, description, link="", code=""):
    """Returns {"score": 0-100, "verdict": str, "strengths": [..], "improvements": [..], "next_step": str}"""
    prompt = f"""You are a friendly but honest AI tutor reviewing a student's project.
Title: {title}
Description: {description}
Link: {link or "not provided"}
Code (may be empty): {code[:6000]}
Review it like a senior engineer mentoring a beginner. Be encouraging and specific.
Return ONLY JSON: {{"score": 0-100, "verdict": "one sentence", "strengths": ["..."],
"improvements": ["..."], "next_step": "one concrete suggestion"}}"""
    data = _json(prompt)
    if data and "score" in data:
        data["score"] = max(0, min(100, int(data.get("score", 0))))
        return data
    # offline heuristic review
    score = 40
    strengths, improvements = [], []
    if len(description) > 150:
        score += 15; strengths.append("Clear, detailed description of what the project does.")
    else:
        improvements.append("Describe the features, tech stack and what you learned in more detail.")
    if "github.com" in link:
        score += 15; strengths.append("Code is on GitHub, which recruiters love.")
    else:
        improvements.append("Push the code to GitHub and share the link.")
    if code.strip():
        score += 15; strengths.append("You shared code for review.")
        if "def " in code or "function" in code or "class " in code:
            score += 10; strengths.append("Code is organised into functions/classes.")
        else:
            improvements.append("Split your code into small reusable functions.")
    else:
        improvements.append("Paste a key part of your code so the tutor can check it.")
    improvements.append("Add a README with screenshots and setup steps.")
    return {"score": min(score, 95), "verdict": "Nice work getting a project built! (offline review)",
            "strengths": strengths or ["You finished and submitted a project. That's the hardest part!"],
            "improvements": improvements, "next_step": "Add one new feature and resubmit."}


# --------------------------------------------------------------- tutor ---
def tutor_reply(history, user_context):
    """history: [{"role": "user"/"assistant", "content": str}]"""
    system = (f"You are PathPilot, a warm, motivating AI career tutor for a college student. "
              f"Context about the student: {user_context}. Keep answers short, practical and encouraging. "
              f"Use simple language and bullet points when useful.")
    gem_history = [{"role": "user", "parts": [{"text": system}]},
                   {"role": "model", "parts": [{"text": "Got it! I'm ready to help."}]}]
    for m in history[:-1]:
        gem_history.append({"role": "user" if m["role"] == "user" else "model",
                            "parts": [{"text": m["content"]}]})
    reply = _call(history[-1]["content"], history=gem_history)
    if reply:
        return reply
    q, a = random.choice(QUOTES)
    return ("I'm in offline mode right now (no AI key set), so I can't answer in detail. "
            "Try the Roadmap and Projects pages, and keep your streak alive!\n\n"
            f"> *\"{q}\"* — {a}")


def motivation(name, streak, pending_tasks):
    """A short personalised nudge from the tutor."""
    q, a = random.choice(QUOTES)
    text = _call(f"Write a 2-sentence upbeat motivational message for {name}, a student on a "
                 f"{streak}-day learning streak with {pending_tasks} roadmap tasks left. "
                 f"Be playful, use one emoji, no hashtags.")
    if text:
        return text.strip()
    if streak >= 2:
        lead = f"🔥 {streak} days in a row, {name}! Don't break the chain."
    else:
        lead = f"👋 Hey {name}, today is a great day to start a streak."
    if pending_tasks:
        lead += f" You have {pending_tasks} roadmap tasks waiting."
    return f"{lead}\n\n*\"{q}\"* — {a}"


def random_quote():
    return random.choice(QUOTES)
