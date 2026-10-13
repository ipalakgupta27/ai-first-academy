#!/usr/bin/env python3
"""Build a LinkedIn session-announcement PNG from a JSON brief.

    build.py brief.json [out_dir] [--email]

Writes post.html + creative.css + <slug>.png (2400x3000) into out_dir
(default: creatives/<slug>/ in the repo). Uses the aifirst-brand-creatives
design system and render script, so type, tokens and mark stay on-brand.
"""
import html, json, shutil, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
SKILLS = HERE.parent
BRAND = SKILLS / "aifirst-brand-creatives"
REPO = SKILLS.parent.parent

ICONS = {  # 24x24 stroke icons, currentColor
    "notes": '<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M9 8h6M9 12h6M9 16h4"/>',
    "doc": '<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5"/>',
    "chat": '<path d="M21 12a8 8 0 0 1-11.6 7.1L4 20l1.1-4.6A8 8 0 1 1 21 12z"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
    "folder": '<path d="M3 7a2 2 0 0 1 2-2h4l2 2h8a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/>',
    "link": '<path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1"/><path d="M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/>',
    "table": '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 10h18M9 4v16"/>',
    "image": '<rect x="3" y="4" width="18" height="16" rx="2"/><circle cx="9" cy="10" r="1.6"/><path d="M21 17l-5-5-9 8"/>',
    "code": '<path d="M8 8l-4 4 4 4M16 8l4 4-4 4M13.5 5l-3 14"/>',
    "calendar": '<rect x="4" y="5" width="16" height="15" rx="2"/><path d="M4 10h16M9 3v4M15 3v4"/>',
    "clock": '<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/>',
    "video": '<rect x="3" y="7" width="13" height="10" rx="2"/><path d="M16 11l5-3v8l-5-3z"/>',
}
SEARCH = '<circle cx="11" cy="11" r="6"/><path d="M20 20l-4-4"/>'
CHECK = '<path d="M5 12.5l4.5 4.5L19 7.5"/>'
MARK = ('<svg class="logo" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40" fill="none" aria-hidden="true">'
        '<g stroke="currentColor" stroke-width="2.8" stroke-linecap="round"><path d="M20 7 L8 33" /><path d="M20 7 L32 33" /><path d="M11.23 26 H28.77" /></g>'
        '<circle cx="20" cy="7" r="3.6" fill="currentColor" /><circle cx="8" cy="33" r="3.6" fill="currentColor" /><circle cx="32" cy="33" r="3.6" fill="currentColor" />'
        '<circle class="logo__node" cx="20" cy="26" r="3.6" /></svg>')

def claude_icon(cls="logo"):
    import math
    lens = [17.5, 13.5, 16.5, 12.5, 17.5, 13, 16, 12.5, 17.5, 13.5, 16.5, 12.5]
    rays = ""
    for i, L in enumerate(lens):
        a = math.radians(i * 30 + 8)
        x, y = 20 + L * math.cos(a), 20 + L * math.sin(a)
        rays += f'<path d="M20 20 L{x:.2f} {y:.2f}" />'
    return (f'<svg class="{cls}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40" fill="none" aria-hidden="true">'
            f'<g stroke="#D97757" stroke-width="3.4" stroke-linecap="round">{rays}</g></svg>')

SLIDES = ('<svg class="logo" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40" fill="none" aria-hidden="true">'
          '<rect x="10" y="4" width="24" height="16" rx="2.4" stroke="currentColor" stroke-width="1.8" opacity="0.28"/>'
          '<rect x="6.5" y="8.5" width="27" height="18" rx="2.6" stroke="currentColor" stroke-width="1.8" opacity="0.5"/>'
          '<rect x="3" y="13" width="31" height="22" rx="3" fill="#fff" stroke="currentColor" stroke-width="2.4"/>'
          '<path d="M8 19h11" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/>'
          '<g fill="#1f3df5"><rect x="9" y="26" width="4" height="5" rx="1"/><rect x="16" y="23.5" width="4" height="7.5" rx="1"/><rect x="23" y="21" width="4" height="10" rx="1"/></g>'
          '<circle cx="31" cy="19" r="1.7" fill="#d8f24b" stroke="currentColor" stroke-width="1.2"/></svg>')

def _svg(inner):
    return ('<svg class="logo" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40" fill="none" aria-hidden="true">' + inner + '</svg>')

HERO = {  # middle-card illustrations: flat, ink strokes, one electric accent, one lime dot
    "skills": _svg(
        '<rect x="10" y="4" width="22" height="15" rx="2.4" stroke="currentColor" stroke-width="1.8" opacity="0.28"/>'
        '<rect x="6.5" y="8" width="27" height="18" rx="2.6" stroke="currentColor" stroke-width="1.8" opacity="0.5"/>'
        '<rect x="3" y="12" width="32" height="24" rx="3" fill="#fff" stroke="currentColor" stroke-width="2.4"/>'
        '<path d="M20.5 15.5L13 25.5h6l-1.5 7 8-10.5h-6z" fill="#1f3df5"/>'
        '<circle cx="31" cy="17" r="1.8" fill="#d8f24b" stroke="currentColor" stroke-width="1.2"/>'),
    "workflow": _svg(
        '<g stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><path d="M11.5 15L17.5 25.5"/><path d="M22.5 25.5L28.5 15"/><path d="M13 11h14"/></g>'
        '<circle cx="8" cy="11" r="4.2" fill="#fff" stroke="currentColor" stroke-width="2.4"/>'
        '<circle cx="32" cy="11" r="4.2" fill="#fff" stroke="currentColor" stroke-width="2.4"/>'
        '<circle cx="20" cy="30" r="4.8" fill="#1f3df5" stroke="currentColor" stroke-width="2.4"/>'
        '<circle cx="20" cy="11" r="1.9" fill="#d8f24b" stroke="currentColor" stroke-width="1.2"/>'),
    "network": _svg(
        '<g stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M20 20L8.5 9"/><path d="M20 20L31.5 9"/><path d="M20 20L8.5 31"/><path d="M20 20L31.5 31"/></g>'
        '<circle cx="8.5" cy="9" r="3.6" fill="#fff" stroke="currentColor" stroke-width="2.2"/><circle cx="31.5" cy="9" r="3.6" fill="#fff" stroke="currentColor" stroke-width="2.2"/>'
        '<circle cx="8.5" cy="31" r="3.6" fill="#fff" stroke="currentColor" stroke-width="2.2"/><circle cx="31.5" cy="31" r="3.6" fill="#d8f24b" stroke="currentColor" stroke-width="2.2"/>'
        '<circle cx="20" cy="20" r="5.6" fill="#1f3df5" stroke="currentColor" stroke-width="2.4"/>'),
    "team": _svg(  # three teammates, the lead one yours. Back two first; the
        # front figure's white fill is what occludes them, so order matters.
        '<circle cx="9" cy="18" r="4.2" fill="#fff" stroke="currentColor" stroke-width="2.2"/>'
        '<path d="M2.5 29.5a6.5 6.5 0 0 1 13 0" fill="#fff" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/>'
        '<circle cx="31" cy="18" r="4.2" fill="#fff" stroke="currentColor" stroke-width="2.2"/>'
        '<path d="M24.5 29.5a6.5 6.5 0 0 1 13 0" fill="#fff" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/>'
        '<path d="M11.5 31a8.5 8.5 0 0 1 17 0" fill="#fff" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/>'
        '<circle cx="20" cy="16.2" r="5.2" fill="#1f3df5" stroke="currentColor" stroke-width="2.4"/>'
        '<circle cx="24.8" cy="11.5" r="1.9" fill="#d8f24b" stroke="currentColor" stroke-width="1.2"/>'),
    "badge": _svg(
        '<path d="M14 25L11.5 36l6.5-3.6M26 25l2.5 11-6.5-3.6" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>'
        '<circle cx="20" cy="16" r="11.5" fill="#fff" stroke="currentColor" stroke-width="2.4"/>'
        '<path d="M14.5 16.5l4 4 7.5-8.5" stroke="#1f3df5" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/>'
        '<circle cx="31" cy="6.5" r="2" fill="#d8f24b" stroke="currentColor" stroke-width="1.2"/>'),
}

def core_visual(b):
    """Middle-card visual: big text (default), or an icon."""
    kind = b.get("core_icon", "text")
    if kind == "text":
        big = e(b.get("core_big") or b["core_label"]).replace("\\n", "\n").replace("\n", "<br />")
        return f'<p class="core-big">{big}</p>'
    return {"claude": claude_icon(), "slides": SLIDES, **HERO}.get(kind, MARK)

def core_label(b):
    if b.get("core_icon", "text") == "text" and not b.get("core_big"):
        return ""  # label already shown as the big text
    return e(b["core_label"]).replace("\\n", "\n").replace("\n", "<br />")

def e(x): return html.escape(str(x), quote=False)
def ic(name): return f'<svg class="ic" viewBox="0 0 24 24">{ICONS[name]}</svg>'

def flow(b):
    items = "".join(f'<div class="flow__item">{ic(m["icon"])}{e(m["label"])}</div>' for m in b["material"])
    core = core_label(b)
    return f'''<div class="flow" style="margin-top:2.6em;">
      <div class="flow__card">
        <p class="kicker kicker--plain flow__label" style="font-size:1.1em;">{e(b["material_label"])}</p>
        {items}
      </div>
      <div class="flow__arrow">&rarr;</div>
      <div class="flow__card flow__core">
        {core_visual(b)}
        {f'<p class="kicker kicker--plain" style="font-size:1.15em;">{core}</p>' if core else ''}
      </div>
      <div class="flow__arrow">&rarr;</div>
      <div class="flow__card">
        <p class="kicker kicker--plain kicker--electric flow__label" style="font-size:1.1em;">{e(b["ask_label"])}</p>
        <div class="flow__search"><svg class="ic" viewBox="0 0 24 24">{SEARCH}</svg><i></i></div>
        <div class="flow__answer"><i style="width:100%"></i><i style="width:72%"></i><div class="flow__tags"><i></i><i></i></div></div>
        <div class="flow__proof"><svg class="ic" viewBox="0 0 24 24">{CHECK}</svg>{e(b["proof"])}</div>
      </div>
    </div>'''

def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    fmt = "email" if "--email" in sys.argv else "linkedin"
    if not args: sys.exit(__doc__)
    b = json.loads(Path(args[0]).read_text())
    assert len(b["material"]) == 3 and len(b["arrows"]) == 3, "brand stops at three: 3 material items, 3 arrows"
    for k, v in {"time": "9:00 AM PST", "timezone": "Pacific Time", "duration": "45 minutes", "venue": "Free on Zoom"}.items():
        b.setdefault(k, v)  # standing session format; override per brief when different
    slug = b["slug"]
    out = Path(args[1]) if len(args) > 1 else REPO / "creatives" / slug
    out.mkdir(parents=True, exist_ok=True)
    shutil.copy(BRAND / "assets" / "creative.css", out / "creative.css")

    top = b.get("top_tag", ["Hands-on with", "Claude"])
    fields = {
        "title": e(b["title"]),
        "top_tag_html": f'{claude_icon("top-icon")}<span>{e(top[0])} <b>{e(top[1])}</b></span>',
        "pill": e(b["pill"]),
        "headline_plain": e(b["headline_plain"]),
        "headline_serif": e(b["headline_serif"]),
        "hook": e(b["hook"]), "subline": e(b["subline"]),
        "flow_html": flow(b),
        "arrows_html": "\n".join(f'      <li style="font-size:2em;">{e(a)}</li>' for a in b["arrows"]),
        "day": e(b["day"]), "date": e(b["date"]), "time": e(b["time"]),
        "timezone": e(b["timezone"]), "duration": e(b["duration"]), "venue": e(b["venue"]),
        "host_name": e(b.get("host_name", "Keyuri Anand")),
        "host_bio": e(b.get("host_bio", "Founder, AI First Academy & Practiko.ai · Ex-Clio, Guidewire, SAP · 2,000+ professionals trained")),
        "cta_title": e(b.get("cta_title", "Save your seat")),
        "cta_sub": e(b.get("cta_sub", "Registration link in the post")),
        "cta_note_html": e(b.get("cta_note", "Can't make it live?\nRegister to get the recording.")).replace("\n", "<br />"),
    }
    core_icon = core_visual(b)
    mon, dnum = b["date"].split()[0][:3], " ".join(b["date"].split()[1:])
    fields.update({
        "when_date": e(f'{b["day"][:3]}, {mon} {dnum}'),
        "when_len": e(f'{b["duration"].replace("minutes", "min")}, {b["venue"][:1].lower() + b["venue"][1:]}'),
        "email_cta_sub": e(b.get("email_cta_sub", "Register free")),
        "host_role": e(b.get("host_role", "Founder, AI First Academy")),
        "material_label": e(b["material_label"]), "ask_label": e(b["ask_label"]), "proof": e(b["proof"]),
        "material_items_html": "".join(f'<div class="item-e">{ic(m["icon"])}{e(m["label"])}</div>' for m in b["material"]),
        "core_icon_html": core_icon,
        "core_label_html_p": (f'<p class="kicker kicker--plain">{core_label(b)}</p>' if core_label(b) else ""),
    })
    t = (HERE / "assets" / ("template-email.html" if fmt == "email" else "template.html")).read_text()
    for k, v in fields.items(): t = t.replace("{{" + k + "}}", v)
    left = [x for x in __import__("re").findall(r"\{\{\w+\}\}", t)]
    assert not left, f"unfilled placeholders: {left}"
    # when-row icons are fixed (calendar, clock, video)
    stem, size = ("email", "1200x630") if fmt == "email" else ("post", "1200x1500")
    (out / f"{stem}.html").write_text(t)
    png = out / (f"{slug}-email.png" if fmt == "email" else f"{slug}.png")
    subprocess.run([str(BRAND / "scripts" / "render.sh"), str(out / f"{stem}.html"), str(png), size], check=True)
    print(png)

main()
