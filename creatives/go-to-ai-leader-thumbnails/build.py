#!/usr/bin/env python3
"""'Go-To AI Leader' YouTube thumbnails, dark mode (1280x720).

Layout follows the current YouTube thumbnails; look comes from the AI First
Academy creative system on the ink ground (electric carries, lime punctuates).
"""
import pathlib, subprocess

HERE = pathlib.Path(__file__).parent
RENDER = HERE.parent.parent / ".claude/skills/aifirst-brand-creatives/scripts/render.sh"

MARK = """<svg class="logo" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40" fill="none" aria-hidden="true">
<g stroke="currentColor" stroke-width="2.8" stroke-linecap="round"><path d="M20 7 L8 33"/><path d="M20 7 L32 33"/><path d="M11.23 26 H28.77"/></g>
<circle cx="20" cy="7" r="3.6" fill="currentColor"/><circle cx="8" cy="33" r="3.6" fill="currentColor"/><circle cx="32" cy="33" r="3.6" fill="currentColor"/><circle class="logo__node" cx="20" cy="26" r="3.6"/></svg>"""

S = 'viewBox="0 0 48 48" fill="none" stroke="#1f3df5" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"'
ICONS = {
    "credit": f"""<svg {S}><rect x="5" y="9" width="38" height="26" rx="4" fill="#fff"/><circle cx="16" cy="19" r="3.4" fill="#1f3df5" stroke="none"/><path d="M10 29c0-3.5 2.7-5 6-5s6 1.5 6 5"/><path d="M27 17h11M27 23h8"/><circle cx="35" cy="36" r="7" fill="#d8f24b"/><path d="M31.5 36l2.6 2.6 4.6-5"/><path d="M31 42l-2 5 6-3 6 3-2-5"/></svg>""",
    "lead": f"""<svg {S}><circle cx="13" cy="22" r="4.4" fill="#1f3df5" stroke="none"/><path d="M5 42c0-7 3.6-10.5 8-10.5s8 3.5 8 10.5" fill="#1f3df5" stroke="none"/><path d="M21 33l10-10"/><path d="M26 22h5v5"/><path d="M36 5l2.6 5.4 5.9.8-4.3 4.1 1 5.9L36 18.4l-5.2 2.8 1-5.9-4.3-4.1 5.9-.8z" fill="#d8f24b"/></svg>""",
    "robot": f"""<svg {S}><path d="M24 6v6"/><circle cx="24" cy="5" r="2.2" fill="#d8f24b"/><rect x="9" y="12" width="30" height="24" rx="7" fill="#fff"/><circle cx="18" cy="24" r="3" fill="#1f3df5" stroke="none"/><circle cx="30" cy="24" r="3" fill="#1f3df5" stroke="none"/><path d="M4 22v6M44 22v6M17 36v6M31 36v6"/></svg>""",
    "gear": f"""<svg {S}><circle cx="24" cy="24" r="7" fill="#d8f24b"/><path d="M24 4v7M24 37v7M4 24h7M37 24h7M9.9 9.9l5 5M33.1 33.1l5 5M38.1 9.9l-5 5M14.9 33.1l-5 5"/><circle cx="24" cy="24" r="14"/></svg>""",
    "layers": f"""<svg {S}><path d="M24 6L5 15l19 9 19-9z" fill="#fff"/><path d="M5 23l19 9 19-9" /><path d="M5 31l19 9 19-9"/><circle cx="24" cy="15" r="2.6" fill="#d8f24b"/></svg>""",
    "timer": """<svg viewBox="0 0 48 48" fill="none" stroke="#d8f24b" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><circle cx="24" cy="27" r="15"/><path d="M24 27V18M19 6h10M24 6v6M39 12l-3 3"/></svg>""",
}
BOLT = """<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M13.5 2L5 13.5h6L10 22l9-12h-6.2z"/></svg>"""

VIDEOS = [
    dict(slug="credit-for-ai-work", kind="topic", label="Go-to AI leader series",
         lines=["The professional’s", "guide to getting", "credit for", "AI work"],
         tag="Make your impact visible.", body="Get credit for work you do with AI.", icon="credit"),
    dict(slug="ai-leadership-skill", kind="topic", label="Go-to AI leader series",
         lines=["The AI", "leadership", "skill that", "changes careers"],
         tag="Lead with AI. Change careers.", body="Build the skill that makes you the go-to leader.", icon="lead"),
    dict(slug="first-ai-team-member", kind="lightning", label="Lightning session",
         lines=["Stop prompting,", "build your first", "AI team member"],
         chip="In 45 minutes",
         tiles=[("robot", "Build an<br/>AI agent"), ("gear", "Automate<br/>real work"), ("layers", "Go beyond<br/>prompts")]),
]

CSS = """
.stage--yt { width: 1280px; }
.stage--yt .canvas { aspect-ratio: 16 / 9; }
.yt-dots { position: absolute; top: 0; right: 0; width: 16em; height: 13em; color: #fff; opacity: .22; }
.yt-circle { position: absolute; right: 2.2em; top: 3.2em; width: 44em; height: 44em; border-radius: 50%; background: var(--electric); overflow: hidden; }
.yt-circle img { position: absolute; left: 4em; top: -2.2em; width: 36em; height: auto; }
.yt-node { position: absolute; left: 58em; top: 7.4em; width: 3.2em; height: 3.2em; border-radius: 50%; background: var(--lime); }
.yt-left { position: absolute; left: 4em; top: 3.6em; bottom: 4.6em; width: 58em; display: flex; flex-direction: column; }
.yt-lockup { font-size: 1.32em; color: var(--paper); }
.yt-label { align-self: flex-start; display: inline-flex; align-items: center; gap: .5em; margin: 1.5em 0 0; padding: .3em .85em; border-radius: .9rem; background: var(--electric); color: #fff;
  font-family: var(--font-display); font-weight: 600; font-size: 2.3em; letter-spacing: .04em; text-transform: uppercase; line-height: 1.2; }
.yt-label svg { width: .9em; height: .9em; color: var(--lime); }
.yt-head { font-size: 1em; margin: .35em 0 0; font-family: var(--font-display); font-weight: 700; text-transform: uppercase; line-height: 1.04; letter-spacing: -.02em; white-space: nowrap; color: var(--paper); }
.yt-head span { display: block; }
.yt-head span:nth-child(even) { color: var(--lime); }
.yt-head--topic { font-size: 1em; }
.yt-head--topic span { font-size: 4.85em; }
.yt-head--lightning span { font-size: 5.1em; }
.yt-pill { margin-top: auto; display: flex; align-items: center; gap: 1.8em; padding: 1.2em 2.4em 1.2em 1.2em; border-radius: 99em; background: var(--electric); color: var(--paper); width: 56em; }
.yt-icon { flex: none; width: 7.2em; height: 7.2em; border-radius: 50%; background: var(--paper); display: grid; place-items: center; }
.yt-icon svg { width: 5.6em; height: 5.6em; }
.yt-pill h2 { margin: 0; font-family: var(--font-display); font-weight: 600; font-size: 2.3em; letter-spacing: .02em; text-transform: uppercase; color: var(--lime); line-height: 1.2; }
.yt-pill p { margin: .35em 0 0; font-size: 1.95em; line-height: 1.35; color: rgba(255,255,255,.9); text-wrap: balance; }
.yt-chip { align-self: flex-start; display: inline-flex; align-items: center; gap: .9em; margin-top: .6em; padding: .4em 1.2em .4em 1em; border-radius: 99em; border: 1px solid var(--on-ink-3); background: rgba(255,255,255,.06); }
.yt-chip span { font-family: var(--font-display); font-weight: 700; font-size: 3.8em; text-transform: uppercase; letter-spacing: -.01em; color: var(--paper); line-height: 1; }
.yt-chip svg { width: 4em; height: 4em; }
.yt-tiles { margin-top: auto; display: grid; grid-template-columns: repeat(3, 1fr); gap: 1.3em; width: 55em; }
.yt-tile { display: flex; flex-direction: column; align-items: center; gap: .6em; padding: 1em .8em .9em; border-radius: 1.6em; border: 1px solid var(--on-ink-3); background: rgba(255,255,255,.05); text-align: center; }
.yt-tile .yt-icon { width: 5.2em; height: 5.2em; }
.yt-tile .yt-icon svg { width: 3.8em; height: 3.8em; }
.yt-tile p { margin: 0; font-family: var(--font-display); font-weight: 600; font-size: 1.85em; text-transform: uppercase; letter-spacing: .03em; line-height: 1.2; color: var(--paper); }
.yt-tagwrap { position: absolute; left: 41em; top: 2.6em; width: 15em; }
.yt-tag { margin: 0; font-family: var(--font-serif); font-style: italic; font-size: 3.1em; line-height: 1.1; color: var(--paper); }
.yt-tag::after { content: ""; display: block; margin-top: .22em; height: .1em; width: 100%; background-image: linear-gradient(to right, var(--electric) 0 66%, var(--lime) 66% 100%); }
.yt-badge { position: absolute; right: 2.2em; bottom: 4.6em; padding: 1.1em 1.6em; border-radius: 1.4em; background: var(--lime); color: var(--ink); }
.yt-badge b { display: block; font-family: var(--font-display); font-size: 2.6em; font-weight: 700; text-transform: uppercase; letter-spacing: -.01em; line-height: 1.1; }
.yt-badge small { display: block; margin-top: .3em; font-family: var(--font-display); font-weight: 600; font-size: 1.35em; text-transform: uppercase; letter-spacing: .02em; line-height: 1.35; }
"""


LIGHT = """
.yt-dots { color: var(--electric); opacity: .35; }
.yt-lockup { color: var(--ink); }
.yt-head { color: var(--ink); }
.yt-head span:nth-child(even) { color: var(--electric); }
.yt-pill { background: var(--ink); }
.yt-pill p { color: var(--on-ink-1); }
.yt-chip { background: var(--paper); border-color: var(--rule); }
.yt-chip span { color: var(--ink); }
.yt-tile { background: var(--paper); border-color: var(--rule); }
.yt-tile .yt-icon { background: var(--electric-tint); }
.yt-tile p { color: var(--ink); }
.yt-tag { color: var(--ink); }
"""

def body(v, light=False):
    label_icon = BOLT if v["kind"] == "lightning" else ""
    head = "".join(f"<span>{l}</span>" for l in v["lines"])
    left = (f'<span class="lockup yt-lockup">{MARK}<span class="lockup__text">AI First <span>Academy</span></span></span>'
            f'<p class="yt-label">{v["label"]}{label_icon}</p>'
            f'<h1 class="yt-head yt-head--{ "lightning" if v["kind"]=="lightning" else "topic"}">{head}</h1>')
    if v["kind"] == "topic":
        left += (f'<div class="yt-pill"><div class="yt-icon">{ICONS[v["icon"]]}</div>'
                 f'<div><h2>{v["tag"]}</h2><p>{v["body"]}</p></div></div>')
        extra = ""
    else:
        tiles = "".join(f'<div class="yt-tile"><div class="yt-icon">{ICONS[i]}</div><p>{t}</p></div>' for i, t in v["tiles"])
        timer = ICONS["timer"].replace("#d8f24b", "#1f3df5") if light else ICONS["timer"]
        left += f'<div class="yt-chip">{timer}<span>{v["chip"]}</span></div><div class="yt-tiles">{tiles}</div>'
        extra = ('<div class="yt-badge"><b>Keyuri Anand</b><small>Founder &amp; CEO, AI First Academy<br/>'
                 'AI educator | strategist | builder</small></div>')
    return left, extra

PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"/><title>Go-To AI Leader — {slug}</title>
<link rel="preconnect" href="https://fonts.googleapis.com"/><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin/>
<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;600;700&family=Inter:wght@400;500;600&family=Instrument+Serif:ital@0;1&display=swap" rel="stylesheet"/>
<link rel="stylesheet" href="creative.css"/><style>{css}</style></head>
<body class="bare"><div class="stage stage--yt">
<article class="canvas {ground}">
  <div class="canvas__grid canvas__grid--fade" aria-hidden="true"></div>
  <svg class="yt-dots" aria-hidden="true" viewBox="0 0 160 130"><defs><pattern id="d" width="10" height="10" patternUnits="userSpaceOnUse"><circle cx="5" cy="5" r="2.1" fill="currentColor"/></pattern></defs><rect width="160" height="130" fill="url(#d)"/></svg>
  <div class="yt-circle" aria-hidden="true"><img src="headshot-cutout.png" alt=""/></div>
  <div class="yt-node" aria-hidden="true"></div>
  <div class="yt-left">{left}</div>
  <div class="yt-tagwrap"><p class="yt-tag">Learn it.<br/>Try it.<br/>Build with it.</p></div>
  {extra}
  <div class="canvas__accent" style="position:absolute;left:0;right:0;bottom:0" aria-hidden="true"></div>
</article></div></body></html>
"""

for mode in ("dark", "light"):
    light = mode == "light"
    for v in VIDEOS:
        left, extra = body(v, light)
        name = f"{v['slug']}-light" if light else v["slug"]
        html = HERE / f"{name}.html"
        html.write_text(PAGE.format(slug=name, css=CSS + (LIGHT if light else ""), left=left, extra=extra,
                                    ground="canvas--paper-2" if light else "canvas--ink"))
        subprocess.run([str(RENDER), str(html), str(HERE / f"{name}.png"), "1280x720", "1"], check=True)
