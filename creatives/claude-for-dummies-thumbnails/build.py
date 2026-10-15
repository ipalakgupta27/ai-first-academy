#!/usr/bin/env python3
"""Generate the three 'Claude for Dummies' YouTube thumbnails (1280x720).

Layout follows the current YouTube thumbnails (logo + part pill + four-line
headline + benefit pill on the left, portrait in a circle on the right);
everything else comes from the AI First Academy creative system.
"""
import pathlib, subprocess

HERE = pathlib.Path(__file__).parent
RENDER = HERE.parent.parent / ".claude/skills/aifirst-brand-creatives/scripts/render.sh"

MARK = """<svg class="logo" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40" fill="none" aria-hidden="true">
<g stroke="currentColor" stroke-width="2.8" stroke-linecap="round"><path d="M20 7 L8 33"/><path d="M20 7 L32 33"/><path d="M11.23 26 H28.77"/></g>
<circle cx="20" cy="7" r="3.6" fill="currentColor"/><circle cx="8" cy="33" r="3.6" fill="currentColor"/><circle cx="32" cy="33" r="3.6" fill="currentColor"/><circle class="logo__node" cx="20" cy="26" r="3.6"/></svg>"""

# Icons sit in a paper circle, drawn in the node language of the mark.
ICONS = {
    "think": """<svg viewBox="0 0 48 48" fill="none" stroke="#1f3df5" stroke-width="2.6" stroke-linecap="round"><circle cx="24" cy="24" r="4" fill="#d8f24b"/><path d="M24 20V9M24 28v11M20 24H9M28 24h11M21.2 21.2 13 13M26.8 26.8 35 35M26.8 21.2 35 13M21.2 26.8 13 35"/><circle cx="24" cy="8" r="2.6" fill="#1f3df5"/><circle cx="24" cy="40" r="2.6" fill="#1f3df5"/><circle cx="8" cy="24" r="2.6" fill="#1f3df5"/><circle cx="40" cy="24" r="2.6" fill="#1f3df5"/></svg>""",
    "team": """<svg viewBox="0 0 48 48" fill="none" stroke="#1f3df5" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M24 30V25M24 25 10 20M24 25l14-5M24 25V20" stroke-dasharray="0"/><rect x="18" y="8" width="12" height="11" rx="3.5" fill="#fff"/><circle cx="22" cy="13.5" r="1.3" fill="#1f3df5" stroke="none"/><circle cx="26" cy="13.5" r="1.3" fill="#1f3df5" stroke="none"/><rect x="4" y="14" width="11" height="10" rx="3.2" fill="#fff"/><circle cx="7.8" cy="19" r="1.2" fill="#1f3df5" stroke="none"/><circle cx="11.2" cy="19" r="1.2" fill="#1f3df5" stroke="none"/><rect x="33" y="14" width="11" height="10" rx="3.2" fill="#fff"/><circle cx="36.8" cy="19" r="1.2" fill="#1f3df5" stroke="none"/><circle cx="40.2" cy="19" r="1.2" fill="#1f3df5" stroke="none"/><circle cx="24" cy="33" r="3.6" fill="#d8f24b"/><path d="M16 44c0-5 3.6-7.4 8-7.4s8 2.4 8 7.4" fill="#d8f24b"/></svg>""",
    "career": """<svg viewBox="0 0 48 48" fill="none" stroke="#1f3df5" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><rect x="5" y="30" width="10" height="12" rx="2" fill="#1f3df5" stroke="none"/><rect x="19" y="22" width="10" height="20" rx="2" fill="#1f3df5" stroke="none"/><rect x="33" y="14" width="10" height="28" rx="2" fill="#1f3df5" stroke="none"/><path d="M8 22l11-9 8 4 12-11"/><path d="M31 6h8v8"/><circle cx="10" cy="20.5" r="3.6" fill="#d8f24b"/></svg>""",
}

VIDEOS = [
    dict(slug="part-1-thinking-execution", part="Part 1 of 3", icon="think",
         l3="Becoming 10X at", l4="Thinking &amp; Execution",
         tag="Think better. Execute faster.",
         body="Use Claude to think deeper, decide smarter and get more done."),
    dict(slug="part-2-ai-team", part="Part 2 of 3", icon="team",
         l3="Build your AI team", l4="without coding",
         tag="Build. Delegate. Scale.",
         body="Create your own AI team. No coding required."),
    dict(slug="part-3-career-advantage", part="Part 3 of 3", icon="career",
         l3="The new career", l4="advantage in the AI era",
         tag="Learn smarter. Stand out. Lead.",
         body="Claude is your edge. Build a career that holds up in the AI era."),
]

PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"/><title>Claude for Dummies — {part}</title>
<link rel="preconnect" href="https://fonts.googleapis.com"/><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin/>
<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;600;700&family=Inter:wght@400;500;600&family=Instrument+Serif:ital@0;1&display=swap" rel="stylesheet"/>
<link rel="stylesheet" href="creative.css"/>
<style>
/* 16:9 YouTube stage. Everything inside is em: 1em = 1% of width (12.8px). */
.stage--yt {{ width: 1280px; }}
.stage--yt .canvas {{ aspect-ratio: 16 / 9; }}
.yt-dots {{ position: absolute; top: 0; right: 0; width: 16em; height: 13em; color: var(--electric); opacity: .35; }}
.yt-circle {{ position: absolute; right: 2.2em; top: 3.2em; width: 44em; height: 44em; border-radius: 50%; background: var(--electric); }}
.yt-circle-node {{ position: absolute; left: 58em; top: 7.4em; width: 3.2em; height: 3.2em; border-radius: 50%; background: var(--lime); }}
.yt-person {{ position: absolute; right: 2.2em; bottom: -9.8em; width: 44em; height: auto; }}
.yt-left {{ position: absolute; left: 4em; top: 3.6em; bottom: 4.6em; width: 58em; display: flex; flex-direction: column; }}
.yt-lockup {{ font-size: 1.32em; }}
.yt-part {{ align-self: flex-start; margin: 1.7em 0 0; padding: .3em .85em; border-radius: .9rem; background: var(--electric); color: #fff;
  font-family: var(--font-display); font-weight: 600; font-size: 2.3em; letter-spacing: .04em; text-transform: uppercase; line-height: 1.2; }}
.yt-head {{ font-size: 1em; margin: .25em 0 0; font-family: var(--font-display); font-weight: 700; text-transform: uppercase; line-height: 1.02; letter-spacing: -.02em; white-space: nowrap; }}
.yt-head .l1, .yt-head .l2 {{ display: block; font-size: 6.9em; }}
.yt-head .l3, .yt-head .l4 {{ display: block; font-size: 4.25em; margin-top: .05em; }}
.yt-head .l2, .yt-head .l4 {{ color: var(--electric); }}
.yt-pill {{ margin-top: auto; display: flex; align-items: center; gap: 1.8em; padding: 1.2em 2.4em 1.2em 1.2em; border-radius: 99em; background: var(--ink); color: var(--paper); width: 54em; }}
.yt-icon {{ flex: none; width: 7.2em; height: 7.2em; border-radius: 50%; background: var(--paper); display: grid; place-items: center; }}
.yt-icon svg {{ width: 5.6em; height: 5.6em; }}
.yt-pill h2 {{ margin: 0; font-family: var(--font-display); font-weight: 600; font-size: 2.3em; letter-spacing: .02em; text-transform: uppercase; color: var(--lime); line-height: 1.2; }}
.yt-pill p {{ margin: .35em 0 0; font-size: 1.95em; line-height: 1.35; color: var(--on-ink-1); text-wrap: balance; }}
.yt-tagwrap {{ position: absolute; left: 41em; top: 3.4em; width: 17em; }}
.yt-tag {{ margin: 0; font-family: var(--font-serif); font-style: italic; font-size: 3.5em; line-height: 1.12; color: var(--ink); }}
.yt-tag::after {{ content: ""; display: block; margin-top: .22em; height: .1em; width: 100%;
  background-image: linear-gradient(to right, var(--electric) 0 66%, var(--lime) 66% 100%); }}
</style></head>
<body class="bare">
<div class="stage stage--yt">
<article class="canvas canvas--paper-2">
  <div class="canvas__grid canvas__grid--fade" aria-hidden="true"></div>
  <svg class="yt-dots" aria-hidden="true" viewBox="0 0 160 130"><defs><pattern id="d" width="10" height="10" patternUnits="userSpaceOnUse"><circle cx="5" cy="5" r="2.1" fill="currentColor"/></pattern></defs><rect width="160" height="130" fill="url(#d)"/></svg>
  <div class="yt-circle" aria-hidden="true"></div>
  <div class="yt-circle-node" aria-hidden="true"></div>
  <img class="yt-person" src="headshot-cutout.png" alt=""/>

  <div class="yt-left">
    <span class="lockup yt-lockup">{mark}<span class="lockup__text">AI First <span>Academy</span></span></span>
    <p class="yt-part">{part}</p>
    <h1 class="yt-head"><span class="l1">Claude</span><span class="l2">for dummies:</span><span class="l3">{l3}</span><span class="l4">{l4}</span></h1>
    <div class="yt-pill"><div class="yt-icon">{icon}</div><div><h2>{tag}</h2><p>{body}</p></div></div>
  </div>
  <div class="yt-tagwrap"><p class="yt-tag">Learn it.<br/>Try it.<br/>Build with it.</p></div>
  <div class="canvas__accent" style="position:absolute;left:0;right:0;bottom:0" aria-hidden="true"></div>
</article></div></body></html>
"""

for v in VIDEOS:
    html = HERE / f"{v['slug']}.html"
    html.write_text(PAGE.format(**{**v, "icon": ICONS[v["icon"]]}, mark=MARK))
    subprocess.run([str(RENDER), str(html), str(HERE / f"{v['slug']}.png"), "1280x720", "1"], check=True)
