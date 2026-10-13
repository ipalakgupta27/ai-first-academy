#!/usr/bin/env python3
"""Build an "AI in the news" LinkedIn creative (1080x1350, 4:5) from a JSON brief.

    build.py brief.json [out_dir]

Writes creative.html, the company logo and <slug>.png (2160x2700) into out_dir
(default: creatives/<slug>/ in the repo). Rendering goes through the
aifirst-brand-creatives render script, so fonts and output size match every
other academy creative.
"""
import html, json, re, shutil, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
SKILLS = HERE.parent
BRAND = SKILLS / "aifirst-brand-creatives"
REPO = SKILLS.parent.parent

# 48x48 line icons for the "everywhere" tiles: ink strokes, at most one electric accent.
_A = 'fill="none" stroke="#14151a" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round"'
ICONS = {
    "jobs": '<rect x="9" y="11" width="30" height="20" rx="2.5"/><path d="M4 37h40l-3-6H7z"/><path d="M19 22l3 3 6-6" stroke="#1f3df5"/>',
    "education": '<path d="M4 18l20-9 20 9-20 9z"/><path d="M12 22v9c0 3 5 6 12 6s12-3 12-6v-9"/><path d="M44 18v11"/>',
    "government": '<path d="M6 41h36M9 41V24M17 41V24M31 41V24M39 41V24M6 24h36"/><path d="M12 24a12 9 0 0 1 24 0"/><path d="M24 15V7l6 2-6 2"/>',
    "home": '<path d="M6 22L24 8l18 14"/><path d="M11 18v22h26V18"/><path d="M20 40V29h8v11"/>',
    "business": '<rect x="8" y="8" width="18" height="33" rx="1.5"/><path d="M26 18h14v23H26"/><path d="M13 15h3M19 15h2M13 22h3M19 22h2M13 29h3M19 29h2M31 25h4M31 32h4M4 41h40"/>',
    "health": '<path d="M24 40S7 30 7 18a8.5 8.5 0 0 1 17-3 8.5 8.5 0 0 1 17 3c0 12-17 22-17 22z"/><path d="M13 23h6l3-5 4 9 3-4h6" stroke="#1f3df5"/>',
    "finance": '<path d="M6 40h36"/><rect x="9" y="26" width="6" height="10" rx="1"/><rect x="21" y="19" width="6" height="17" rx="1"/><rect x="33" y="11" width="6" height="25" rx="1"/><path d="M8 18l10-7 8 4 12-8" stroke="#1f3df5"/>',
    "security": '<path d="M24 5l15 6v11c0 10-6.5 17-15 21-8.5-4-15-11-15-21V11z"/><path d="M17 24l5 5 9-10" stroke="#1f3df5"/>',
    "media": '<rect x="5" y="9" width="38" height="26" rx="3"/><path d="M20 17v10l9-5z" stroke="#1f3df5"/><path d="M16 41h16"/>',
    "chat": '<path d="M7 11a3 3 0 0 1 3-3h28a3 3 0 0 1 3 3v17a3 3 0 0 1-3 3H20l-9 8v-8h-1a3 3 0 0 1-3-3z"/><path d="M15 18h18M15 24h11" stroke="#1f3df5"/>',
    "code": '<rect x="5" y="8" width="38" height="32" rx="3"/><path d="M5 16h38"/><path d="M18 24l-5 5 5 5M30 24l5 5-5 5" stroke="#1f3df5"/>',
    "factory": '<path d="M5 41V22l11 7v-7l11 7v-7l11 7V8h5v33z"/><path d="M12 35h4M22 35h4M32 35h4"/>',
    "retail": '<path d="M7 17h34l-3 22H10z"/><path d="M17 17a7 7 0 0 1 14 0"/><path d="M19 27h10" stroke="#1f3df5"/>',
    "people": '<circle cx="17" cy="16" r="6"/><circle cx="33" cy="18" r="5"/><path d="M5 40c0-7 5-12 12-12s12 5 12 12M29 40c0-5 1-10 7-10 5 0 8 4 8 10"/>',
    "globe": '<circle cx="24" cy="24" r="18"/><path d="M6 24h36M24 6c6 6 6 30 0 36M24 6c-6 6-6 30 0 36"/>',
}

def e(x): return html.escape(str(x), quote=False)

def need(b, *keys):
    missing = [k for k in keys if not b.get(k)]
    assert not missing, f"brief is missing: {', '.join(missing)}"

def company_html(b, out):
    """The company logo inline in the headline, or its name in bold if there is none."""
    c = b["company"]
    logo = c.get("logo")
    if not logo:
        return f'<b>{e(c["name"])}</b>'
    src = Path(logo)
    if not src.is_absolute():
        src = (Path(b["_brief_dir"]) / src).resolve()
    assert src.exists(), f"logo not found: {src} (run fetch_logo.py first, or drop company.logo)"
    text = src.read_text(errors="ignore") if src.suffix == ".svg" else ""
    assert not re.search(r"<script|\bon\w+\s*=|javascript:", text, re.I), f"{src.name} contains script; use another file"
    dest = out / f"logo{src.suffix}"
    if src.resolve() != dest.resolve():
        shutil.copy(src, dest)
    return f'<img class="co-logo" src="{dest.name}" alt="{e(c["name"])}" />'

def quote_html(b):
    hi = b.get("quote_highlight", 1)
    lines = []
    for i, line in enumerate(b["quote"]):
        inner = f'<span class="hi">{e(line)}</span>' if i == hi else e(line)
        lines.append(f"        <p>{inner}</p>")
    return "\n".join(lines)

def tiles_html(b):
    out = []
    for i, t in enumerate(b["tiles"]):
        assert t["icon"] in ICONS, f'unknown tile icon "{t["icon"]}"; use one of: {", ".join(ICONS)}'
        out.append(f'      <div class="place t{i % 5}"><svg viewBox="0 0 48 48" {_A}>{ICONS[t["icon"]]}</svg><span>{e(t["label"])}</span></div>')
    return "\n".join(out)

def steps_html(b):
    steps, n = b["steps"], len(b["steps"])
    out = []
    for i, s in enumerate(steps):
        h = 42 + (100 - 42) * i / (n - 1)  # first step 42%, last 100%
        cls = "step" + (" step--start" if i == 0 else "") + (" step--top" if i == n - 1 else "")
        stop = f'<span class="stop">{e(b["stop_note"])}</span>' if i == 0 and b.get("stop_note") else ""
        out.append(f'        <div class="{cls}" style="height:{h:.0f}%">{stop}<b>{i + 1:02d}</b>'
                   f'<strong>{e(s["title"])}</strong><span>{e(s["desc"])}</span></div>')
    return "\n".join(out)

def main():
    args = sys.argv[1:]
    if not args: sys.exit(__doc__)
    brief = Path(args[0]).resolve()
    b = json.loads(brief.read_text())
    b["_brief_dir"] = str(brief.parent)
    need(b, "slug", "company", "kicker", "figure", "after_plain", "after_serif", "quote",
         "tiles", "ladder_title_plain", "ladder_title_serif", "ladder_body", "steps", "cta_date", "source")
    assert 3 <= len(b["tiles"]) <= 5, "tiles: 3 to 5"
    assert 3 <= len(b["steps"]) <= 5, "steps: 3 to 5"
    assert 2 <= len(b["quote"]) <= 3, "quote: 2 or 3 short lines"

    slug = b["slug"]
    out = Path(args[1]).resolve() if len(args) > 1 else REPO / "creatives" / slug
    out.mkdir(parents=True, exist_ok=True)

    fields = {
        "title": e(b.get("title", slug)),
        "tag": e(b.get("tag", "AI in the news")),
        "company_html": company_html(b, out),
        "logo_height": str(b["company"].get("logo_height", 50)),
        "kicker": e(b["kicker"]),
        "figure": e(b["figure"]),
        "figure_unit": e(b.get("figure_unit", "")),
        "figure_size": str(b.get("figure_size", 116)),
        "after_plain": e(b["after_plain"]),
        "after_serif": e(b["after_serif"]),
        "quote_html": quote_html(b),
        "tiles_label": e(b.get("tiles_label", "Where it's heading")),
        "tiles_title_plain": e(b.get("tiles_title_plain", "AI will be")),
        "tiles_title_serif": e(b.get("tiles_title_serif", "everywhere")),
        "tile_count": str(len(b["tiles"])),
        "tile_font": str({3: 24, 4: 21, 5: 19}[len(b["tiles"])]),
        "tiles_html": tiles_html(b),
        "ladder_label": e(b.get("ladder_label", "The part most people miss")),
        "ladder_title_plain": e(b["ladder_title_plain"]),
        "ladder_title_serif": e(b["ladder_title_serif"]),
        "ladder_body": e(b["ladder_body"]),
        "ladder_question_lead": e(b.get("ladder_question_lead", "The question now:")),
        "ladder_question": e(b.get("ladder_question", "how well can you use AI in the work you already do?")),
        "step_count": str(len(b["steps"])),
        "steps_html": steps_html(b),
        "cta_title_plain": e(b.get("cta_title_plain", "That's what we build in")),
        "cta_title_serif": e(b.get("cta_title_serif", "AI SuperPractitioner.")),
        "cta_body": e(b.get("cta_body", "No templates and goodbye. We build live, right in front of you, so you see how AI actually fits into real work.")),
        "cta_date": e(b["cta_date"]),
        "comment_word": e(b.get("comment_word", "AI")),
        "source": e(b["source"]),
        "byline": e(b.get("byline", "Keyuri Anand")),
    }

    t = (HERE / "assets" / "template.html").read_text()
    for k, v in fields.items():
        t = t.replace("{{" + k + "}}", v)
    left = re.findall(r"\{\{\w+\}\}", t)
    assert not left, f"unfilled placeholders: {left}"

    page = out / "creative.html"
    page.write_text(t)
    png = out / f"{slug}.png"
    subprocess.run([str(BRAND / "scripts" / "render.sh"), str(page), str(png), "1080x1350"], check=True)
    print(png)

main()
