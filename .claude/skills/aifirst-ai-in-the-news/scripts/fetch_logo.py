#!/usr/bin/env python3
"""Find and download a company logo from Wikimedia Commons.

    fetch_logo.py search "<company>"            list candidate logo files
    fetch_logo.py get "File:<name>.svg" <dest>  download one to <dest>

Commons is the source because its files carry a stable URL and a licence page.
Prefer the newest wordmark (e.g. "Verizon 2024.svg" over the 2015 one), and
the full wordmark over a symbol-only file. SVGs are refused if they contain
script or event handlers.
"""
import json, re, sys, urllib.parse, urllib.request

API = "https://commons.wikimedia.org/w/api.php"
UA = {"User-Agent": "ai-first-academy-creatives/1.0 (logo lookup)"}

def call(params):
    url = API + "?" + urllib.parse.urlencode({**params, "format": "json"})
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=20) as r:
        return json.load(r)

def search(company):
    res = call({"action": "query", "list": "search", "srsearch": f'intitle:"{company}" logo filetype:drawing',
                "srnamespace": 6, "srlimit": 20})
    name = company.lower()
    hits = [h["title"] for h in res["query"]["search"]
            if h["title"].lower().endswith(".svg") and name in h["title"].lower()]
    if not hits:
        sys.exit(f"no Commons files for '{company}'; ask the user for a logo file")
    for h in hits:
        print(h)

def get(title, dest):
    if not title.startswith("File:"):
        title = "File:" + title
    res = call({"action": "query", "titles": title, "prop": "imageinfo", "iiprop": "url"})
    page = next(iter(res["query"]["pages"].values()))
    if "imageinfo" not in page:
        sys.exit(f"not found on Commons: {title}")
    url = page["imageinfo"][0]["url"]
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
        data = r.read()
    if title.lower().endswith(".svg") and re.search(rb"<script|\bon\w+\s*=|javascript:", data, re.I):
        sys.exit(f"{title} contains script; pick another file")
    with open(dest, "wb") as f:
        f.write(data)
    print(f"{dest}  ({len(data)} bytes)  from {page['imageinfo'][0]['url'].split('?')[0]}")

if __name__ == "__main__":
    if len(sys.argv) >= 3 and sys.argv[1] == "search":
        search(" ".join(sys.argv[2:]))
    elif len(sys.argv) == 4 and sys.argv[1] == "get":
        get(sys.argv[2], sys.argv[3])
    else:
        sys.exit(__doc__)
