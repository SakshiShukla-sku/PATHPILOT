"""All the CSS for PathPilot. Colours come from the user's theme colour and light/dark mode."""
from graphics import bot_svg, data_uri, mix, rgba

PALETTES = {
    "light": {"bg": "#F5F6FB", "surface": "#FFFFFF", "surface2": "#F1F3F9", "text": "#0F172A",
              "muted": "#64748B", "border": "#E3E7EF", "shadow": "rgba(15,23,42,.06)"},
    "dark": {"bg": "#0B1020", "surface": "#141A2E", "surface2": "#1B2340", "text": "#E7EAF3",
             "muted": "#94A3B8", "border": "#27304D", "shadow": "rgba(0,0,0,.35)"},
}

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

:root { --accent:__ACCENT__; --accent2:__ACCENT2__; --soft:__SOFT__; --bg:__BG__; --surface:__SURFACE__;
        --surface2:__SURFACE2__; --text:__TEXT__; --muted:__MUTED__; --border:__BORDER__; --shadow:__SHADOW__; }

/* ---------- base ---------- */
html, body, .stApp, .stApp * { font-family: 'Plus Jakarta Sans', system-ui, sans-serif; }
/* Icons (popover chevron, password eye, expander arrow...) are drawn with an icon font whose name is typed as text.
   The rule above would swap that font and show words like "expand_more", so put the icon font back. */
.stApp [data-testid="stIconMaterial"], .stApp [data-testid="stIconMaterial"] *, .stApp .material-icons,
.stApp [class*="material-symbols"], .stApp [class*="material-icons"] {
    font-family: 'Material Symbols Rounded', 'Material Symbols Outlined', 'Material Icons' !important;
    font-feature-settings: 'liga' !important; -webkit-font-feature-settings: 'liga' !important;
    letter-spacing: normal !important; text-transform: none !important; font-style: normal !important; }
.stApp { background: var(--bg); color: var(--text); }
[data-testid="stHeader"] { background: transparent; }
[data-testid="stDecoration"], footer { display: none; }
[data-testid="stSidebar"], [data-testid="stSidebarCollapsedControl"], [data-testid="collapsedControl"] { display: none; }
.block-container { padding-top: 1.4rem; padding-bottom: 6rem; max-width: 1180px; }
.stApp p, .stApp li, .stApp label, .stApp h1, .stApp h2, .stApp h3, .stApp h4,
[data-testid="stMarkdownContainer"], [data-testid="stWidgetLabel"] p, [data-testid="stCaptionContainer"] { color: var(--text); }
[data-testid="stCaptionContainer"], .stApp small { color: var(--muted) !important; }
.stApp h1, .stApp h2, .stApp h3 { font-weight: 800; letter-spacing: -.02em; }
.stApp a { color: var(--accent); }
hr { border-color: var(--border) !important; }

/* ---------- inputs ---------- */
[data-baseweb="input"], [data-baseweb="textarea"], [data-baseweb="select"] > div, [data-baseweb="base-input"] {
    background: var(--surface) !important; border-color: var(--border) !important; border-radius: 12px !important; }
.stApp input, .stApp textarea { background: var(--surface) !important; color: var(--text) !important;
    -webkit-text-fill-color: var(--text) !important; }
[data-baseweb="select"] * { color: var(--text) !important; }
[data-baseweb="popover"] ul, [data-baseweb="menu"] { background: var(--surface) !important; }
[data-baseweb="popover"] li { color: var(--text) !important; }
[data-testid="stFileUploaderDropzone"] { background: var(--surface2); border: 2px dashed var(--border); border-radius: 14px; }
[data-testid="stFileUploaderDropzone"] * { color: var(--muted) !important; }
[role="slider"] { background: var(--accent) !important; box-shadow: 0 0 0 4px var(--soft) !important; }

/* ---------- buttons ---------- */
.stButton > button, [data-testid="stFormSubmitButton"] button, .stLinkButton a, [data-testid="stPopover"] button {
    border-radius: 12px; font-weight: 600; transition: all .15s ease; }
.stButton > button, [data-testid="stFormSubmitButton"] button {
    background: linear-gradient(135deg, var(--accent), var(--accent2)); color: #fff !important; border: none;
    box-shadow: 0 6px 16px __SHADOW_ACCENT__; }
.stButton > button p, [data-testid="stFormSubmitButton"] button p { color: #fff !important; }
.stButton > button:hover, [data-testid="stFormSubmitButton"] button:hover { transform: translateY(-1px);
    filter: brightness(1.06); color: #fff !important; border: none; }
.stLinkButton a, [data-testid="stPopover"] button { background: var(--surface) !important; color: var(--text) !important;
    border: 1px solid var(--border) !important; }
.stLinkButton a p, [data-testid="stPopover"] button p { color: var(--text) !important; }

/* ---------- surfaces ---------- */
[data-testid="stExpander"] details { background: var(--surface); border: 1px solid var(--border) !important;
    border-radius: 16px; box-shadow: 0 4px 14px var(--shadow); }
[data-testid="stExpander"] summary, [data-testid="stExpander"] summary * { color: var(--text) !important; font-weight: 600; }
[data-testid="stPopoverBody"] { background: var(--surface) !important; border: 1px solid var(--border);
    border-radius: 16px !important; }
[data-testid="stChatMessage"] { background: var(--surface2); border-radius: 14px; }
[data-testid="stToast"] { background: var(--surface) !important; color: var(--text) !important; border: 1px solid var(--border); }
[data-testid="stAlert"] { border-radius: 14px; }
[data-baseweb="tab-list"] { gap: 6px; }
[data-baseweb="tab"] { color: var(--muted) !important; font-weight: 600; }
[data-baseweb="tab"][aria-selected="true"] { color: var(--accent) !important; }
[data-baseweb="tab-highlight"] { background: var(--accent) !important; }
[data-baseweb="tab-border"] { background: var(--border) !important; }
[data-testid="stForm"] { background: var(--surface); border: 1px solid var(--border); border-radius: 18px; }

/* ---------- pill navigation (radio styled as tabs) ---------- */
.st-key-nav div[role="radiogroup"], .st-key-field_filter div[role="radiogroup"] {
    gap: 6px; flex-wrap: wrap; background: var(--surface); padding: 6px; border-radius: 16px;
    border: 1px solid var(--border); box-shadow: 0 4px 14px var(--shadow); }
.st-key-field_filter div[role="radiogroup"] { box-shadow: none; display: inline-flex; }
.st-key-nav div[role="radiogroup"] label, .st-key-field_filter div[role="radiogroup"] label {
    margin: 0 !important; padding: 9px 18px; border-radius: 11px; cursor: pointer; transition: all .15s; }
.st-key-nav div[role="radiogroup"] label > div:not([data-testid="stMarkdownContainer"]):not(:has([data-testid="stMarkdownContainer"])),
.st-key-field_filter div[role="radiogroup"] label > div:not([data-testid="stMarkdownContainer"]):not(:has([data-testid="stMarkdownContainer"])) { display: none !important; }
.st-key-nav div[role="radiogroup"] label [data-testid="stMarkdownContainer"],
.st-key-field_filter div[role="radiogroup"] label [data-testid="stMarkdownContainer"] { display: block !important; }
.st-key-nav div[role="radiogroup"] label p, .st-key-field_filter div[role="radiogroup"] label p { white-space: nowrap; margin: 0; }
.st-key-nav div[role="radiogroup"] label:hover, .st-key-field_filter div[role="radiogroup"] label:hover { background: var(--surface2); }
.st-key-nav div[role="radiogroup"] label p, .st-key-field_filter div[role="radiogroup"] label p { font-weight: 700; color: var(--text) !important; opacity: .82; }
.st-key-nav div[role="radiogroup"] label:has(input:checked),
.st-key-field_filter div[role="radiogroup"] label:has(input:checked) {
    background: linear-gradient(135deg, var(--accent), var(--accent2)); box-shadow: 0 6px 16px __SHADOW_ACCENT__; }
.st-key-nav div[role="radiogroup"] label:has(input:checked) p,
.st-key-field_filter div[role="radiogroup"] label:has(input:checked) p { color: #fff !important; opacity: 1; }

/* ---------- custom components ---------- */
.pp-brand { display: flex; align-items: center; gap: 10px; font-weight: 800; font-size: 1.45rem; color: var(--text); }
.pp-brand .logo { width: 38px; height: 38px; border-radius: 12px; display: flex; align-items: center; justify-content: center;
    background: linear-gradient(135deg, var(--accent), var(--accent2)); color: #fff; font-size: 20px; }
.pp-brand small { display: block; font-weight: 500; font-size: .75rem; color: var(--muted); }
.pp-hero { position: relative; overflow: hidden; border-radius: 24px; padding: 30px 34px; margin: 6px 0 20px;
    background: linear-gradient(135deg, var(--accent), var(--accent2)); color: #fff; display: flex; align-items: center; gap: 24px; }
.pp-hero h1 { color: #fff !important; margin: 0 0 6px; font-size: 2rem; }
.pp-hero p { color: rgba(255,255,255,.9) !important; margin: 0; font-size: 1.02rem; }
.pp-hero .art { width: 300px; flex-shrink: 0; margin: -10px -10px -24px 0; }
.pp-hero .chip { display: inline-block; background: rgba(255,255,255,.2); padding: 5px 12px; border-radius: 999px;
    font-size: .82rem; font-weight: 600; margin: 12px 6px 0 0; }
.pp-stats { display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 14px; margin-bottom: 18px; }
.pp-stat { background: var(--surface); border: 1px solid var(--border); border-radius: 18px; padding: 16px 18px;
    display: flex; gap: 14px; align-items: center; box-shadow: 0 4px 14px var(--shadow); }
.pp-stat .ic { width: 46px; height: 46px; border-radius: 14px; background: var(--soft); display: flex; align-items: center;
    justify-content: center; font-size: 22px; }
.pp-stat .v { font-size: 1.45rem; font-weight: 800; color: var(--text); line-height: 1.1; }
.pp-stat .l { font-size: .82rem; color: var(--muted); }
.pp-card { background: var(--surface); border: 1px solid var(--border); border-radius: 18px; padding: 18px 20px;
    margin-bottom: 14px; box-shadow: 0 4px 14px var(--shadow); color: var(--text); }
.pp-card h4 { margin: 0 0 8px; color: var(--text) !important; }
.pp-card.accent { border-left: 6px solid var(--accent); }
.pp-section { font-weight: 800; font-size: 1.15rem; margin: 6px 0 10px; color: var(--text); }
.pp-bar { height: 10px; border-radius: 999px; background: var(--surface2); overflow: hidden; margin: 6px 0 4px; }
.pp-bar > div { height: 100%; border-radius: 999px; background: linear-gradient(90deg, var(--accent), var(--accent2)); }
.pp-role { background: var(--surface); border: 1px solid var(--border); border-radius: 20px; padding: 18px;
    min-height: 196px; box-shadow: 0 4px 14px var(--shadow); transition: all .2s; margin-bottom: 8px; }
.pp-role:hover { transform: translateY(-3px); border-color: var(--accent); }
.pp-role .ic { width: 50px; height: 50px; border-radius: 15px; font-size: 26px; display: flex; align-items: center;
    justify-content: center; background: var(--soft); margin-bottom: 10px; }
.pp-role .t { font-weight: 800; font-size: 1.05rem; color: var(--text); }
.pp-role .d { font-size: .86rem; color: var(--muted); margin: 4px 0 10px; }
.pp-tag { display: inline-block; font-size: .72rem; font-weight: 600; padding: 3px 9px; border-radius: 999px;
    background: var(--surface2); color: var(--muted); margin: 0 4px 4px 0; }
.pp-tag.gap { background: rgba(245,158,11,.15); color: #D97706; }
.pp-badges { display: grid; grid-template-columns: repeat(auto-fill, minmax(165px, 1fr)); gap: 14px; }
.pp-badge { text-align: center; padding: 18px 10px; border-radius: 20px; background: var(--surface);
    border: 1px solid var(--border); box-shadow: 0 4px 14px var(--shadow); }
.pp-badge.got { border: 2px solid var(--accent); background: linear-gradient(180deg, var(--soft), var(--surface)); }
.pp-badge.locked { opacity: .5; } .pp-badge.locked .icon { filter: grayscale(1); }
.pp-badge .icon { font-size: 40px; } .pp-badge b { color: var(--text); display: block; margin-top: 6px; }
.pp-badge small { display: block; margin-top: 3px; }
.pp-profile-card { border-radius: 24px; padding: 28px; text-align: center; color: #fff;
    background: linear-gradient(135deg, var(--accent), var(--accent2)); }
.pp-profile-card h3 { color: #fff !important; margin: 12px 0 4px; }
.pp-msg { padding: 10px 2px; border-bottom: 1px solid var(--border); font-size: .9rem; color: var(--text); }
.pp-msg small { color: var(--muted); }

/* ---------- floating AI tutor ---------- */
.st-key-fab { position: fixed !important; right: 28px; bottom: 28px; z-index: 999990; width: auto !important; }
.st-key-fab button:not(.st-key-chatpanel *) {
    width: 70px !important; height: 70px !important; min-height: 70px; padding: 0 !important; border-radius: 50% !important;
    border: 3px solid #fff !important; color: transparent !important;
    background: url("__BOT__") center / 64% no-repeat, linear-gradient(135deg, var(--accent), var(--accent2)) !important;
    box-shadow: 0 12px 30px __SHADOW_ACCENT__ !important; animation: pp-float 3s ease-in-out infinite; }
.st-key-fab button:not(.st-key-chatpanel *) p, .st-key-fab button:not(.st-key-chatpanel *) svg,
.st-key-fab button:not(.st-key-chatpanel *) [data-testid="stIconMaterial"] { display: none !important; }
.st-key-fab::before { content: "Need help? 💬"; position: absolute; right: 82px; bottom: 22px; white-space: nowrap;
    background: var(--surface); color: var(--text); border: 1px solid var(--border); padding: 7px 13px;
    border-radius: 14px 14px 4px 14px; font-size: 13px; font-weight: 600; box-shadow: 0 6px 18px var(--shadow); }
@keyframes pp-float { 0%, 100% { transform: translateY(0); } 50% { transform: translateY(-6px); } }
.st-key-chatpanel { width: 360px; max-width: 86vw; }
.pp-chat-head { display: flex; align-items: center; gap: 12px; padding: 12px; border-radius: 16px; margin-bottom: 6px;
    background: linear-gradient(135deg, var(--accent), var(--accent2)); color: #fff; }
.pp-chat-head img { width: 44px; height: 44px; }
.pp-chat-head b { display: block; font-size: 1rem; } .pp-chat-head span { font-size: .78rem; opacity: .9; }
.st-key-chatpanel .stButton > button { background: var(--surface2) !important; color: var(--text) !important;
    box-shadow: none; border: 1px solid var(--border) !important; font-size: .8rem; }
.st-key-chatpanel .stButton > button p { color: var(--text) !important; }

/* ---------- name plates (a visible title banner on every tab) ---------- */
.pp-plate { display: flex; align-items: center; gap: 14px; padding: 14px 20px; border-radius: 18px; margin: 14px 0 18px;
    background: var(--surface); border: 1px solid var(--border); border-left: 8px solid var(--accent); box-shadow: 0 4px 14px var(--shadow); }
.pp-plate .ic { width: 48px; height: 48px; border-radius: 15px; display: flex; align-items: center; justify-content: center;
    font-size: 24px; background: linear-gradient(135deg, var(--accent), var(--accent2)); flex-shrink: 0; }
.pp-plate .nm { font-weight: 800; font-size: 1.5rem; line-height: 1.15; color: var(--text); letter-spacing: -.02em; }
.pp-plate .sub { color: var(--muted); font-size: .92rem; margin-top: 2px; }
.pp-plate.small { padding: 9px 16px; margin: 6px 0 14px; border-radius: 14px; border-left-width: 6px; }
.pp-plate.small .ic { width: 34px; height: 34px; font-size: 17px; border-radius: 11px; }
.pp-plate.small .nm { font-size: 1.08rem; }

/* ---------- avatars & photo upload ---------- */
.pp-av { text-align: center; margin-bottom: 4px; }
.pp-av img { width: 100%; max-width: 86px; aspect-ratio: 1; border-radius: 50%; border: 3px solid transparent; transition: all .15s; }
.pp-av:hover img { transform: scale(1.06); }
.pp-av.sel img { border-color: var(--accent); box-shadow: 0 0 0 5px var(--soft); }
.pp-av .emo { width: 72px; height: 72px; margin: 0 auto; border-radius: 50%; display: flex; align-items: center; justify-content: center;
    font-size: 36px; background: var(--surface2); border: 3px solid transparent; }
.pp-av.sel .emo { border-color: var(--accent); box-shadow: 0 0 0 5px var(--soft); }
.pp-av small { display: block; font-weight: 700; margin-top: 4px; color: var(--text) !important; }
.pp-av .tick { font-size: .72rem; color: var(--accent); font-weight: 800; height: 14px; }
.pp-photo-card { display: flex; gap: 20px; align-items: center; background: var(--surface2); border: 1px solid var(--border);
    border-radius: 20px; padding: 18px 20px; margin-bottom: 12px; }
.pp-photo-card .now { font-weight: 800; font-size: 1.05rem; color: var(--text); } .pp-photo-card ul { margin: 6px 0 0 18px; padding: 0; color: var(--muted); font-size: .85rem; }
.pp-photo-card li { color: var(--muted) !important; }
[data-testid="stFileUploaderDropzone"] { padding: 22px !important; transition: all .15s; }
[data-testid="stFileUploaderDropzone"]:hover { border-color: var(--accent); background: var(--soft); }

/* ---------- career picker, survey and onboarding ---------- */
.pp-notsure { display: flex; gap: 16px; align-items: center; margin: 4px 0 16px; padding: 16px 20px; border-radius: 18px;
    background: linear-gradient(135deg, var(--soft), var(--surface)); border: 1px dashed var(--accent); color: var(--text); }
.pp-notsure .big { font-size: 34px; } .pp-notsure b { color: var(--text); }
.pp-match { display: flex; align-items: center; gap: 14px; background: var(--surface); border: 1px solid var(--border);
    border-radius: 18px; padding: 14px 18px; margin-bottom: 8px; box-shadow: 0 4px 14px var(--shadow); }
.pp-match .medal { font-size: 28px; width: 40px; text-align: center; } .pp-match .body { flex: 1; color: var(--text); }
.pp-match .pct { font-weight: 800; font-size: 1.3rem; color: var(--accent); }
.pp-steps { display: flex; gap: 8px; margin: 4px 0 14px; flex-wrap: wrap; }
.pp-steps span { padding: 5px 14px; border-radius: 999px; font-size: .8rem; font-weight: 700; background: var(--surface2); color: var(--muted); }
.pp-steps span.on { background: linear-gradient(135deg, var(--accent), var(--accent2)); color: #fff; }
.pp-banner { display: flex; align-items: center; gap: 14px; flex-wrap: wrap; padding: 14px 18px; border-radius: 16px; margin: 4px 0 14px;
    background: rgba(245,158,11,.13); border: 1px solid rgba(245,158,11,.45); color: var(--text); }
[data-testid="stPills"] button, [data-testid="stButtonGroup"] button {
    border-radius: 999px !important; background: var(--surface) !important;
    border: 1px solid var(--border) !important; }
[data-testid="stPills"] button p, [data-testid="stButtonGroup"] button p { color: var(--text) !important; font-weight: 600; }
[data-testid="stPills"] button:hover, [data-testid="stButtonGroup"] button:hover { border-color: var(--accent) !important; }
[data-testid="stBaseButton-pillsActive"], button[kind="pillsActive"],
[data-testid="stBaseButton-segmented_controlActive"], button[kind="segmented_controlActive"] {
    background: linear-gradient(135deg, var(--accent), var(--accent2)) !important; border-color: transparent !important; }
[data-testid="stBaseButton-pillsActive"] p, button[kind="pillsActive"] p,
[data-testid="stBaseButton-segmented_controlActive"] p, button[kind="segmented_controlActive"] p { color: #fff !important; }

@media (max-width: 760px) { .pp-hero { flex-direction: column; text-align: center; } .pp-hero .art { width: 220px; margin: 0; }
    .st-key-fab::before { display: none; } }
</style>
"""


def theme_css(accent, mode="light"):
    p = PALETTES.get(mode, PALETTES["light"])
    accent2 = mix(accent, "#8B5CF6", .45) if mode == "light" else mix(accent, "#A78BFA", .4)
    values = {
        "__ACCENT__": accent, "__ACCENT2__": accent2, "__SOFT__": rgba(accent, .14 if mode == "light" else .22),
        "__SHADOW_ACCENT__": rgba(accent, .35), "__BG__": p["bg"], "__SURFACE__": p["surface"],
        "__SURFACE2__": p["surface2"], "__TEXT__": p["text"], "__MUTED__": p["muted"], "__BORDER__": p["border"],
        "__SHADOW__": p["shadow"], "__BOT__": data_uri(bot_svg(accent)),
    }
    css = CSS
    for k, v in values.items():
        css = css.replace(k, v)
    return css
