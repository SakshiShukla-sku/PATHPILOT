# 🧭 PathPilot — AI-powered career development platform

## 🎥 Project Demo

[![Watch PathPilot Demo](PATHPILOT DEMO VIDEO)](https://youtu.be/E1nOWob6S-s)




Sign in, find your skill gaps with a survey + quiz, get an AI roadmap, track progress,
build AI-suggested projects, get them reviewed by an AI tutor, and earn badges for streaks.

## Features
- ✨ **Modern design** with top tab navigation, illustrations and a **🌙 light/dark mode** toggle
- 🔐 **Sign up / sign in** (passwords hashed with PBKDF2, stored in SQLite)
- 🧠 **Skill assessment** for **14 careers** across Tech, Design, Business and Creative & Media:
  self-rating survey + quiz → skill scores & gaps
- 🗺️ **AI roadmap**: week-by-week plan with free resources; tick tasks off to track progress
- 🛠️ **Project ideas** tailored to your gaps + **AI tutor project review** with a score and feedback
- 🤖 **Floating AI tutor chatbot** (bottom-right, with its own robot mascot), daily motivational messages, reminders and random quotes
- 🏅 **Badges**: 10/20/50/100/200/300/400/500-day streaks, first project checked, roadmap milestones…
- 🎨 **Profile customisation**: upload a photo or take a selfie (with live circle preview), **8 anime girl + 8 anime boy avatars** plus 16 fun icons, 7 theme colours + custom colour picker (whole app re-themes)
- 🚀 **First-login setup**: right after sign-in you pick your skill preferences, level and goal (or **skip and set up later** from Home / Profile)
- 🤔 **Not sure?** option in *Choose your career*: a 10-question survey that ranks the best-fit careers for you
- 🏷️ A visible **name plate** (title banner) at the top of every tab
- 🎬 **Demo tools**: add 10 past streak days to show streak badges to judges instantly

Works fully **offline with built-in content**; add a free Gemini key for real AI.

## Run it (Mac)
```bash
cd pathpilot
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```
It opens at http://localhost:8501.

## Turn on the AI (free, 2 minutes)
1. Get a key at https://aistudio.google.com/apikey
2. Either paste it in the app sidebar, **or** copy `.streamlit/secrets.toml.example`
   to `.streamlit/secrets.toml` and paste it there.

Optional: set `GEMINI_MODEL` to change the model (default `gemini-2.5-flash`).

## Deploy for judges (free)
Push to GitHub → https://share.streamlit.io → New app → pick `app.py` →
add `GEMINI_API_KEY` under *Advanced settings → Secrets*.

## Files
| File | What it does |
|---|---|
| `app.py` | All the screens (Streamlit UI) |
| `db.py` | SQLite database: users, streaks, tasks, badges, notifications |
| `ai.py` | Gemini calls + offline fallbacks (roadmap, projects, review, tutor) |
| `logic.py` | Badge rules and daily tutor check-in |
| `styles.py` | All the CSS: colours, light/dark mode, cards, floating chatbot |
| `graphics.py` | Illustrations (SVG), robot mascot, anime avatar generator, profile-photo resizing |
| `data.py` | Roles, quiz questions, career survey, resources, badges, avatars, colours, quotes |

## Customise quickly
- Add a career role: add it to `ROLES` in `data.py` (and any new skill to `SKILLS`).
- Change streak milestones: edit `STREAK_MILESTONES` in `data.py`.
