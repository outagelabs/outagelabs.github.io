#!/usr/bin/env python3
"""Check that the English and Spanish pages match and their links are sound."""
import sys
from html.parser import HTMLParser
from pathlib import Path

PUBLIC_DIR = Path(__file__).resolve().parent.parent / "public"
SITE = "https://www.outagelabs.org/"
PAGES = {"index.html": SITE, "index-es.html": SITE + "index-es.html"}


class Page(HTMLParser):
    def __init__(self, name):
        super().__init__()
        self.tags, self.refs, self.meta = [], [], {}
        self.feed((PUBLIC_DIR / name).read_text(encoding="utf-8"))

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        self.tags.append((tag, self.getpos()[0]))
        self.refs += [attrs[k] for k in ("href", "src") if attrs.get(k)]
        if tag == "meta" and "property" in attrs:
            self.meta[attrs["property"]] = attrs.get("content")


errors = []
pages = {name: Page(name) for name in PAGES}

for name, url in PAGES.items():
    for prop in ("og:url", "twitter:url"):
        if pages[name].meta.get(prop) != url:
            errors.append(f"{name}: {prop} is {pages[name].meta.get(prop)!r}, want {url!r}")
    for ref in pages[name].refs:
        local = ref.split("#")[0].split("?")[0]
        if local and ":" not in local and not (PUBLIC_DIR / local).exists():
            errors.append(f"{name}: missing file {ref!r}")

en, es = (pages[n].tags for n in PAGES)
for (a, line_a), (b, line_b) in zip(en, es):
    if a != b:
        errors.append(f"structure differs: index.html:{line_a} <{a}> vs index-es.html:{line_b} <{b}>")
        break
else:
    if len(en) != len(es):
        errors.append(f"structure differs: {len(en)} tags in index.html, {len(es)} in index-es.html")

print("\n".join(f"FAIL {e}" for e in errors) or "ok   pages match and links resolve")
sys.exit(bool(errors))
