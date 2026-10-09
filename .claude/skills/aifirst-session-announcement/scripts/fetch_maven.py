#!/usr/bin/env python3
"""Pull a session's details from its Maven lesson page.

    fetch_maven.py <lesson-url | keywords...>

Keywords are matched against the lesson links on Keyuri Anand's Maven profile
(e.g. `fetch_maven.py skills top 1`). Prints JSON: title, url, day/date in
Pacific time, the "What you'll learn" points (title + detail), and the
"Why this topic matters" paragraph. Use the learn titles as the post's three
bullets and the why-text for the hook/subline.
"""
import html, json, re, sys, urllib.request
from datetime import datetime
from zoneinfo import ZoneInfo

PROFILE = "https://maven.com/keyuri-anand"
UA = {"User-Agent": "Mozilla/5.0"}

def get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30).read().decode("utf-8", "ignore")

def text(fragment):
    parts = [html.unescape(p).strip() for p in re.split(r"<[^>]+>", fragment)]
    return [p for p in parts if p]

def resolve(args):
    if len(args) == 1 and args[0].startswith("http"):
        return args[0]
    words = [w.lower() for a in args for w in re.split(r"\W+", a) if w]
    links = sorted(set(re.findall(r'href="(/p/[^"]+)"', get(PROFILE))))
    hits = [l for l in links if all(w in l.lower() for w in words)]
    if len(hits) != 1:
        sys.exit(f"{len(hits)} lesson links match {words}; candidates:\n" + "\n".join(links))
    return "https://maven.com" + hits[0]

def main():
    if len(sys.argv) < 2: sys.exit(__doc__)
    url = resolve(sys.argv[1:])
    s = get(url)
    title = text(re.search(r"<h1[^>]*>(.*?)</h1>", s, re.S).group(1))[0]
    a = s.index("What you")
    b = s.index("Why this topic matters", a)
    chunk = text(s[a:b])[1:]  # drop the heading; remaining alternates title, detail
    learn = [{"title": chunk[i], "detail": chunk[i + 1] if i + 1 < len(chunk) else ""} for i in range(0, len(chunk), 2)]
    why = " ".join(text(s[b:b + 3000])[1:2])
    out = {"title": title, "url": url, "learn": learn, "why": why}
    m = re.search(r'"startDate":"([^"]+)"', s)
    if m:
        dt = datetime.fromisoformat(m.group(1).replace("Z", "+00:00")).astimezone(ZoneInfo("America/Los_Angeles"))
        out.update(day=dt.strftime("%A"), date=f"{dt.strftime('%B')} {dt.day}", time_pacific=dt.strftime("%-I:%M %p"))
    print(json.dumps(out, indent=2, ensure_ascii=False))

main()
