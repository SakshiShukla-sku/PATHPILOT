"""Illustrations (inline SVG), colour helpers and profile-photo processing."""
import base64
import io
from functools import lru_cache


# ------------------------------------------------------------- colours ---
def _rgb(hex_color):
    h = hex_color.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def rgba(hex_color, alpha):
    r, g, b = _rgb(hex_color)
    return f"rgba({r},{g},{b},{alpha})"


def mix(hex_color, other="#ffffff", amount=0.5):
    """Blend two colours. amount=0 -> hex_color, 1 -> other."""
    a, b = _rgb(hex_color), _rgb(other)
    return "#" + "".join(f"{round(x + (y - x) * amount):02x}" for x, y in zip(a, b))


def data_uri(svg):
    return "data:image/svg+xml;base64," + base64.b64encode(svg.encode()).decode()


# -------------------------------------------------------- illustrations ---
def hero_svg(accent):
    light, pale, deep = mix(accent, "#ffffff", .45), mix(accent, "#ffffff", .8), mix(accent, "#000000", .35)
    return f"""<svg viewBox="0 0 360 260" xmlns="http://www.w3.org/2000/svg" width="100%">
  <defs>
    <linearGradient id="m1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{light}"/><stop offset="1" stop-color="{accent}"/></linearGradient>
    <linearGradient id="m2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{accent}"/><stop offset="1" stop-color="{deep}"/></linearGradient>
  </defs>
  <circle cx="180" cy="135" r="118" fill="{pale}" opacity=".55"/>
  <circle cx="276" cy="58" r="20" fill="#FBBF24"/>
  <path d="M40 230 L140 92 L196 160 L238 112 L330 230 Z" fill="url(#m1)"/>
  <path d="M112 230 L200 120 L290 230 Z" fill="url(#m2)" opacity=".9"/>
  <path d="M140 92 l-14 19 l9 -3 l5 8 l6 -8 l8 2 Z" fill="#fff" opacity=".85"/>
  <path d="M70 232 C 120 205, 110 180, 160 172 S 190 140, 200 122" stroke="#fff" stroke-width="4"
        stroke-dasharray="2 10" stroke-linecap="round" fill="none"/>
  <line x1="200" y1="122" x2="200" y2="84" stroke="#fff" stroke-width="3"/>
  <path d="M200 84 L228 93 L200 102 Z" fill="#FBBF24"/>
  <g transform="translate(26 54)"><rect width="78" height="52" rx="10" fill="#fff"/>
    <rect x="12" y="30" width="9" height="12" rx="2" fill="{light}"/><rect x="26" y="22" width="9" height="20" rx="2" fill="{accent}"/>
    <rect x="40" y="14" width="9" height="28" rx="2" fill="{deep}"/><rect x="54" y="8" width="9" height="34" rx="2" fill="#FBBF24"/></g>
  <g transform="translate(286 128)"><circle r="24" fill="#fff"/><circle r="17" fill="#FBBF24"/>
    <path d="M0 -9 L3 -3 L9 -2 L4.5 2 L5.5 8 L0 5 L-5.5 8 L-4.5 2 L-9 -2 L-3 -3 Z" fill="#fff"/></g>
  <g fill="#fff"><circle cx="60" cy="140" r="3"/><circle cx="318" cy="86" r="2.5"/><circle cx="240" cy="40" r="2"/></g>
</svg>"""


def bot_svg(accent):
    deep = mix(accent, "#000000", .55)
    return f"""<svg viewBox="0 0 64 64" xmlns="http://www.w3.org/2000/svg">
  <line x1="32" y1="6" x2="32" y2="15" stroke="#fff" stroke-width="3" stroke-linecap="round"/>
  <circle cx="32" cy="6" r="4" fill="#FBBF24"/>
  <rect x="7" y="27" width="6" height="14" rx="3" fill="#fff"/><rect x="51" y="27" width="6" height="14" rx="3" fill="#fff"/>
  <rect x="11" y="15" width="42" height="36" rx="13" fill="#fff"/>
  <rect x="17" y="22" width="30" height="18" rx="9" fill="{deep}"/>
  <circle cx="25.5" cy="31" r="4" fill="#5EEAD4"/><circle cx="38.5" cy="31" r="4" fill="#5EEAD4"/>
  <path d="M26 45 Q32 49 38 45" stroke="{deep}" stroke-width="2.5" fill="none" stroke-linecap="round"/>
</svg>"""


# -------------------------------------------------------------- photos ---
def process_photo(uploaded_file):
    """Crop to a square, shrink to 256px and return a data URI (small enough for SQLite)."""
    raw = uploaded_file.getvalue()
    try:
        from PIL import Image, ImageOps
        img = ImageOps.exif_transpose(Image.open(io.BytesIO(raw))).convert("RGB")
        img = ImageOps.fit(img, (256, 256))
        buf = io.BytesIO()
        img.save(buf, "JPEG", quality=85)
        return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()
    except Exception:
        if len(raw) > 1_500_000:
            return None
        mime = uploaded_file.type or "image/png"
        return f"data:{mime};base64," + base64.b64encode(raw).decode()


# ------------------------------------------------------- anime avatars ---
# Each avatar is drawn in code (no image files needed). Spec keys:
# name, g (f/m), skin, hair, eye, bg (2 colours), outfit, style, acc
ANIME_AVATARS = {
    "anime:f1": dict(name="Hana", g="f", skin="#FFE3D0", hair="#2B2233", eye="#8B4A3A", bg=("#FBCFE8", "#F472B6"), outfit="#EC4899", style="long", acc="ribbon:#EF4444"),
    "anime:f2": dict(name="Mika", g="f", skin="#FFE8D8", hair="#14B8A6", eye="#0EA5E9", bg=("#A5F3FC", "#22D3EE"), outfit="#334155", style="twin", acc="phones:#F43F5E"),
    "anime:f3": dict(name="Rin", g="f", skin="#FFE0CC", hair="#F9A8D4", eye="#8B5CF6", bg=("#E9D5FF", "#A78BFA"), outfit="#6D28D9", style="bob", acc="star:#FBBF24"),
    "anime:f4": dict(name="Yuki", g="f", skin="#FFE6D5", hair="#F97316", eye="#16A34A", bg=("#FED7AA", "#FB923C"), outfit="#0F766E", style="pony", acc="band:#FFFFFF"),
    "anime:f5": dict(name="Aoi", g="f", skin="#FFEFE5", hair="#E5E7EB", eye="#DC2626", bg=("#C7D2FE", "#6366F1"), outfit="#1E293B", style="long", acc="cat:#E5E7EB"),
    "anime:f6": dict(name="Nami", g="f", skin="#F7D6BD", hair="#2563EB", eye="#1D4ED8", bg=("#BFDBFE", "#60A5FA"), outfit="#F8FAFC", style="long", acc="glasses"),
    "anime:f7": dict(name="Emi", g="f", skin="#E8B796", hair="#6B3F2A", eye="#7C3A1D", bg=("#FDE68A", "#F59E0B"), outfit="#B91C1C", style="bob", acc="ribbon:#FBBF24"),
    "anime:f8": dict(name="Kaede", g="f", skin="#FFE3D0", hair="#7C3AED", eye="#F59E0B", bg=("#DDD6FE", "#8B5CF6"), outfit="#0F172A", style="side", acc="pin:#F472B6"),
    "anime:m1": dict(name="Ren", g="m", skin="#FBD9C0", hair="#1F2937", eye="#1E3A8A", bg=("#BAE6FD", "#38BDF8"), outfit="#1E40AF", style="spiky", acc=""),
    "anime:m2": dict(name="Kai", g="m", skin="#F7D2B5", hair="#78350F", eye="#92400E", bg=("#BBF7D0", "#34D399"), outfit="#065F46", style="short", acc="phones:#2563EB"),
    "anime:m3": dict(name="Sora", g="m", skin="#FFE1CC", hair="#FACC15", eye="#0284C7", bg=("#FEF08A", "#FACC15"), outfit="#0369A1", style="messy", acc=""),
    "anime:m4": dict(name="Haru", g="m", skin="#FFEADB", hair="#CBD5E1", eye="#B91C1C", bg=("#DDD6FE", "#7C3AED"), outfit="#111827", style="side", acc=""),
    "anime:m5": dict(name="Riku", g="m", skin="#E9B99A", hair="#EA580C", eye="#15803D", bg=("#FECACA", "#F87171"), outfit="#7F1D1D", style="spiky", acc="band:#FDE68A"),
    "anime:m6": dict(name="Daichi", g="m", skin="#FBD9C0", hair="#0F172A", eye="#334155", bg=("#E2E8F0", "#94A3B8"), outfit="#334155", style="short", acc="glasses"),
    "anime:m7": dict(name="Yuto", g="m", skin="#F2C7A5", hair="#0D9488", eye="#D97706", bg=("#99F6E4", "#2DD4BF"), outfit="#115E59", style="messy", acc=""),
    "anime:m8": dict(name="Akira", g="m", skin="#FFE3D0", hair="#16A34A", eye="#047857", bg=("#D9F99D", "#84CC16"), outfit="#3F6212", style="side", acc="phones:#F59E0B"),
}
ANIME_FEMALE = [k for k, v in ANIME_AVATARS.items() if v["g"] == "f"]
ANIME_MALE = [k for k, v in ANIME_AVATARS.items() if v["g"] == "m"]

_FRONT = {   # fringe / front hair shapes
    "long":  "M32 68 C24 22, 104 22, 96 68 C94 56, 90 48, 82 44 C74 52, 66 46, 62 40 C58 48, 48 54, 42 46 C38 52, 34 60, 32 68 Z",
    "bob":   "M32 70 C24 22, 104 22, 96 70 C94 56, 88 46, 80 44 L68 52 L60 42 L52 52 L42 46 C36 52, 33 60, 32 70 Z",
    "twin":  "M32 66 C26 22, 102 22, 96 66 C94 54, 88 46, 78 46 C70 50, 62 42, 58 38 C54 48, 46 54, 40 48 C36 52, 33 58, 32 66 Z",
    "pony":  "M32 66 C26 24, 102 24, 96 66 C95 56, 90 46, 82 42 C70 54, 54 52, 44 44 C38 50, 34 58, 32 66 Z",
    "side":  "M31 70 C22 22, 104 18, 97 70 C97 54, 90 42, 76 38 C66 50, 48 54, 38 62 C35 65, 33 68, 31 70 Z",
    "spiky": "M32 68 C28 44, 34 36, 38 26 L46 38 L52 20 L60 36 L70 18 L76 36 L88 24 L88 40 L98 36 C100 48, 97 58, 96 68 C92 56, 88 50, 80 50 C72 54, 56 54, 48 50 C42 54, 35 60, 32 68 Z",
    "short": "M32 68 C26 26, 102 26, 96 68 C94 56, 90 48, 84 46 L76 52 L68 44 L60 52 L52 44 L44 50 C38 52, 34 58, 32 68 Z",
    "messy": "M31 70 C24 40, 28 30, 36 24 L42 34 L48 18 L56 32 L66 16 L72 32 L84 20 L86 36 L98 30 C102 46, 98 60, 97 70 C92 58, 88 50, 80 52 L72 46 L64 54 L56 46 C46 52, 36 60, 31 70 Z",
}
_BACK = {    # hair behind the head
    "long": "M26 60 C16 100, 22 126, 44 128 L84 128 C106 126, 112 100, 102 60 Z",
    "bob":  "M27 62 C20 92, 26 108, 40 108 L88 108 C102 108, 108 92, 101 62 Z",
    "twin": "",   # drawn separately
    "pony": "",
    "side": "M30 60 C26 80, 30 88, 34 90 L94 90 C98 88, 102 80, 98 60 Z",
    "spiky": "M30 58 C28 70, 30 76, 32 78 L96 78 C98 76, 100 70, 98 58 Z",
    "short": "M30 58 C28 70, 30 76, 32 78 L96 78 C98 76, 100 70, 98 58 Z",
    "messy": "M30 58 C28 72, 30 78, 32 80 L96 80 C98 78, 100 72, 98 58 Z",
}


def _shade(c, amt):
    return mix(c, "#000000", amt) if amt > 0 else mix(c, "#ffffff", -amt)


@lru_cache(maxsize=None)
def anime_svg(avatar_id):
    s = ANIME_AVATARS[avatar_id]
    f = s["g"] == "f"
    skin, hair, eye, style = s["skin"], s["hair"], s["eye"], s["style"]
    hair_dark, hair_light = _shade(hair, .28), _shade(hair, -.35)
    skin_dark, outfit = _shade(skin, .12), s["outfit"]
    iris_dark = _shade(eye, .35)
    acc, _, acc_col = s["acc"].partition(":")
    acc_col = acc_col or "#F43F5E"
    p = []
    p.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 128 128">'
             f'<defs><linearGradient id="bg{avatar_id[-2:]}" x1="0" y1="0" x2="1" y2="1">'
             f'<stop offset="0" stop-color="{s["bg"][0]}"/><stop offset="1" stop-color="{s["bg"][1]}"/></linearGradient>'
             f'<linearGradient id="ir{avatar_id[-2:]}" x1="0" y1="0" x2="0" y2="1">'
             f'<stop offset="0" stop-color="{iris_dark}"/><stop offset=".6" stop-color="{eye}"/>'
             f'<stop offset="1" stop-color="{_shade(eye, -.3)}"/></linearGradient>'
             f'<clipPath id="cl{avatar_id[-2:]}"><circle cx="64" cy="64" r="64"/></clipPath></defs>'
             f'<g clip-path="url(#cl{avatar_id[-2:]})"><rect width="128" height="128" fill="url(#bg{avatar_id[-2:]})"/>'
             f'<circle cx="100" cy="24" r="22" fill="#fff" opacity=".18"/><circle cx="18" cy="104" r="16" fill="#fff" opacity=".14"/>')
    # hair behind head
    if style == "twin":
        for cx, sx in ((22, -1), (106, 1)):
            p.append(f'<path d="M{cx} 54 C{cx + sx * 14} 74, {cx + sx * 12} 108, {cx + sx * 2} 124 C{cx - sx * 8} 108, '
                     f'{cx - sx * 10} 74, {cx} 54 Z" fill="{hair}"/>')
    elif style == "pony":
        p.append(f'<path d="M92 36 C122 34, 130 84, 104 120 C110 90, 104 66, 88 54 Z" fill="{hair}"/>'
                 f'<path d="M92 36 C122 34, 130 84, 104 120" fill="none" stroke="{hair_light}" stroke-width="2" opacity=".5"/>')
    elif _BACK[style]:
        p.append(f'<path d="{_BACK[style]}" fill="{hair_dark}"/>')
    # body
    p.append(f'<path d="M14 130 C16 106, 42 98, 64 98 C86 98, 112 106, 114 130 Z" fill="{outfit}"/>')
    p.append(f'<path d="M50 99 L64 118 L78 99 Z" fill="#fff"/>')
    if f:
        p.append(f'<path d="M58 104 L64 114 L70 104 L64 108 Z" fill="{acc_col if acc.startswith("ribbon") else "#F43F5E"}"/>')
    else:
        p.append(f'<path d="M61 104 L67 104 L69 122 L64 126 L59 122 Z" fill="{_shade(outfit, .25)}"/>')
    p.append(f'<rect x="55" y="84" width="18" height="18" rx="7" fill="{skin_dark}"/>')
    # ears + face
    p.append(f'<circle cx="35" cy="68" r="5.5" fill="{skin}"/><circle cx="93" cy="68" r="5.5" fill="{skin}"/>')
    p.append(f'<path d="M35 62 C35 36, 93 36, 93 62 C93 82, 81 97, 64 97 C47 97, 35 82, 35 62 Z" fill="{skin}"/>')
    # eyes
    for cx, flip in ((51, -1), (77, 1)):
        p.append(f'<ellipse cx="{cx}" cy="68" rx="9" ry="10.5" fill="#fff"/>'
                 f'<ellipse cx="{cx}" cy="69" rx="6.8" ry="9" fill="url(#ir{avatar_id[-2:]})"/>'
                 f'<ellipse cx="{cx}" cy="69.5" rx="3.2" ry="5" fill="#1B1020"/>'
                 f'<circle cx="{cx + 2.4}" cy="64.5" r="2.7" fill="#fff"/><circle cx="{cx - 2.4}" cy="73.5" r="1.3" fill="#fff" opacity=".9"/>'
                 f'<path d="M{cx - 10} 66 Q{cx} 54 {cx + 10} 66" fill="none" stroke="#1B1020" stroke-width="{3 if f else 2.6}" stroke-linecap="round"/>')
        if f:  # lash flick
            p.append(f'<path d="M{cx + flip * 9} 65 L{cx + flip * 13} 62" stroke="#1B1020" stroke-width="2" stroke-linecap="round"/>')
        brow_y = 54 if f else 52
        tilt = -1.5 if not f else 0
        p.append(f'<path d="M{cx - 7} {brow_y + 1} Q{cx} {brow_y - 2 + tilt} {cx + 7} {brow_y + 1}" fill="none" '
                 f'stroke="{hair_dark}" stroke-width="{2.2 if f else 2.8}" stroke-linecap="round"/>')
    # nose, mouth, blush
    p.append(f'<path d="M63 79 Q64.5 81 66 79" fill="none" stroke="{skin_dark}" stroke-width="1.6" stroke-linecap="round"/>')
    if f:
        p.append('<path d="M57 85 Q64 93 71 85 Q64 88 57 85 Z" fill="#E11D48" opacity=".85"/>')
    else:
        p.append('<path d="M58 86 Q64 91 70 86" fill="none" stroke="#B4445A" stroke-width="2.2" stroke-linecap="round"/>')
    p.append('<ellipse cx="44" cy="80" rx="5.5" ry="3.2" fill="#FB7185" opacity=".38"/>'
             '<ellipse cx="84" cy="80" rx="5.5" ry="3.2" fill="#FB7185" opacity=".38"/>')
    # front hair + side locks + shine
    p.append(f'<path d="{_FRONT[style]}" fill="{hair}"/>')
    if style in ("long", "bob", "twin"):
        for sx, x0 in ((1, 33), (-1, 95)):
            p.append(f'<path d="M{x0} 60 C{x0 + sx * -1} 78, {x0 + sx * 1} 92, {x0 + sx * -2} 104 L{x0 + sx * 6} 104 '
                     f'C{x0 + sx * 9} 92, {x0 + sx * 7} 74, {x0 + sx * 6} 58 Z" fill="{hair}"/>')
    p.append(f'<path d="M46 34 Q64 28 82 36" fill="none" stroke="{hair_light}" stroke-width="3.5" stroke-linecap="round" opacity=".55"/>')
    # accessories
    if acc == "ribbon":
        p.append(f'<g transform="translate(88 32)"><path d="M0 0 L-14 -9 L-14 9 Z M0 0 L14 -9 L14 9 Z" fill="{acc_col}"/>'
                 f'<circle r="4" fill="{_shade(acc_col, .2)}"/></g>')
    elif acc == "phones":
        p.append(f'<path d="M30 66 C26 14, 102 14, 98 66" fill="none" stroke="{acc_col}" stroke-width="5" stroke-linecap="round"/>'
                 f'<rect x="24" y="60" width="11" height="20" rx="5" fill="{acc_col}"/><rect x="93" y="60" width="11" height="20" rx="5" fill="{acc_col}"/>')
    elif acc == "star":
        p.append(f'<path d="M86 36 l3 6 l7 1 l-5 5 l1 7 l-6 -3 l-6 3 l1 -7 l-5 -5 l7 -1 Z" fill="{acc_col}" stroke="#fff" stroke-width="1"/>')
    elif acc == "band":
        p.append(f'<path d="M33 50 C40 26, 88 26, 95 50" fill="none" stroke="{acc_col}" stroke-width="5.5" stroke-linecap="round"/>')
    elif acc == "cat":
        p.append(f'<path d="M34 40 L38 14 L56 30 Z" fill="{hair}"/><path d="M94 40 L90 14 L72 30 Z" fill="{hair}"/>'
                 f'<path d="M38 32 L40 22 L48 29 Z" fill="#F9A8D4"/><path d="M90 32 L88 22 L80 29 Z" fill="#F9A8D4"/>')
    elif acc == "pin":
        p.append(f'<rect x="76" y="40" width="14" height="4.5" rx="2" fill="{acc_col}" transform="rotate(-20 83 42)"/>'
                 f'<rect x="73" y="46" width="14" height="4.5" rx="2" fill="#fff" transform="rotate(-20 80 48)"/>')
    elif acc == "glasses":
        p.append('<g fill="rgba(255,255,255,.18)" stroke="#334155" stroke-width="2.4"><circle cx="51" cy="68" r="12.5"/>'
                 '<circle cx="77" cy="68" r="12.5"/></g><path d="M63.5 67 L64.5 67" stroke="#334155" stroke-width="2.4"/>'
                 '<path d="M38.5 66 L34 64 M89.5 66 L94 64" stroke="#334155" stroke-width="2.2" stroke-linecap="round"/>')
    p.append("</g></svg>")
    return "".join(p)


def avatar_src(avatar):
    """Image source for an avatar id, or None for an emoji avatar."""
    return data_uri(anime_svg(avatar)) if avatar in ANIME_AVATARS else None


def chat_avatar(user):
    """Streamlit chat bubbles only take emoji/images, so anime avatars fall back to an emoji there."""
    a = user.get("avatar") or "🙂"
    return "🧑‍🎓" if a in ANIME_AVATARS else a


def avatar_html(user, size=44):
    """Circle with the user's photo, their anime avatar, or their emoji avatar on a gradient."""
    color = user["color"]
    base = (f"width:{size}px;height:{size}px;border-radius:50%;display:inline-flex;align-items:center;"
            f"justify-content:center;flex-shrink:0;box-shadow:0 0 0 3px {rgba(color, .35)};")
    if user.get("photo"):
        return f"<img src='{user['photo']}' style='{base}object-fit:cover'/>"
    src = avatar_src(user.get("avatar"))
    if src:
        return f"<img src='{src}' style='{base}object-fit:cover'/>"
    return (f"<div style='{base}font-size:{int(size * .55)}px;"
            f"background:linear-gradient(135deg,{mix(color, '#ffffff', .6)},{color})'>{user['avatar']}</div>")
