#!/usr/bin/env python3
"""Scaffold from a layout spec JSON (vision pass happens in the agent; this script is the builder).

Usage: python3 scripts/scaffold.py <layout.json> --target html|react --out <path>

Layout JSON shape:
{
  "palette": {"brand": "#0f172a", "bg": "#ffffff", "text": "#0f172a", "accent": "#06b6d4"},
  "type": {"display": "Instrument Serif", "body": "Inter", "mono": "JetBrains Mono"},
  "sections": [
    {"kind": "nav", "items": ["Home", "Pricing", "Docs"]},
    {"kind": "hero", "eyebrow": "...", "title": "...", "sub": "...", "cta": "..."},
    {"kind": "grid-3", "items": [{"title": "...", "body": "..."}, ...]},
    {"kind": "cta", "title": "...", "button": "..."},
    {"kind": "footer", "cols": [["About", "Careers"], ["Docs", "API"]]}
  ]
}

Stdlib only.
"""
import argparse
import json
import sys
from pathlib import Path

SECTION_RENDERERS = {}


def register(kind):
    def deco(fn):
        SECTION_RENDERERS[kind] = fn
        return fn
    return deco


def esc(s):
    return (s or "").replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


@register("nav")
def nav_html(s, p):
    items = "".join(f'<a href="#" class="hover:text-[{p["accent"]}]">{esc(i)}</a>' for i in s.get("items", []))
    return f'<nav class="flex items-center justify-between px-6 py-4 border-b border-black/5 sticky top-0 bg-white/80 backdrop-blur"><div class="font-semibold">Brand</div><div class="flex gap-6 text-sm text-black/70">{items}</div></nav>'


@register("hero")
def hero_html(s, p):
    return (
        f'<section class="px-6 py-24 md:py-32 max-w-5xl mx-auto">'
        f'<div class="text-xs uppercase tracking-widest text-black/50 mb-4">{esc(s.get("eyebrow", "Introducing"))}</div>'
        f'<h1 class="text-5xl md:text-7xl font-serif leading-[0.95] tracking-tight text-[{p["text"]}]">{esc(s.get("title", "Title"))}</h1>'
        f'<p class="mt-6 text-lg md:text-xl text-black/60 max-w-2xl">{esc(s.get("sub", ""))}</p>'
        f'<a href="#" class="inline-block mt-10 px-6 py-3 rounded-full text-sm font-medium bg-[{p["brand"]}] text-white hover:opacity-90 transition">{esc(s.get("cta", "Get started"))}</a>'
        f'</section>'
    )


@register("grid-3")
def grid_html(s, p):
    cards = "".join(
        f'<div class="p-6 border border-black/10 rounded-2xl hover:border-black/30 transition">'
        f'<h3 class="font-semibold text-lg mb-2">{esc(item.get("title", ""))}</h3>'
        f'<p class="text-sm text-black/60">{esc(item.get("body", ""))}</p></div>'
        for item in s.get("items", [])[:3]
    )
    return f'<section class="px-6 py-16 max-w-5xl mx-auto grid md:grid-cols-3 gap-5">{cards}</section>'


@register("cta")
def cta_html(s, p):
    return (
        f'<section class="px-6 py-24 text-center border-t border-black/5">'
        f'<h2 class="text-4xl md:text-5xl font-serif tracking-tight">{esc(s.get("title", "Ready?"))}</h2>'
        f'<a href="#" class="inline-block mt-8 px-6 py-3 rounded-full bg-[{p["brand"]}] text-white text-sm font-medium">{esc(s.get("button", "Start"))}</a>'
        f'</section>'
    )


@register("footer")
def footer_html(s, p):
    cols = "".join(
        f'<div><ul class="space-y-2 text-sm text-black/60">' +
        "".join(f'<li>{esc(item)}</li>' for item in col) +
        '</ul></div>'
        for col in s.get("cols", [])
    )
    return f'<footer class="px-6 py-16 border-t border-black/5 grid md:grid-cols-4 gap-6 max-w-5xl mx-auto">{cols}</footer>'


def build_html(spec):
    p = spec.get("palette", {"brand": "#0f172a", "bg": "#ffffff", "text": "#0f172a", "accent": "#06b6d4"})
    t = spec.get("type", {"display": "Instrument Serif", "body": "Inter", "mono": "JetBrains Mono"})
    body = "".join(SECTION_RENDERERS.get(s["kind"], lambda s, p: "")(s, p) for s in spec.get("sections", []))
    font_url = "https://fonts.googleapis.com/css2?" + "&".join(
        f"family={name.replace(' ', '+')}" for name in [t["display"], t["body"], t["mono"]]
    ) + "&display=swap"
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(spec.get('title', 'Scaffold'))}</title>
<script src="https://cdn.tailwindcss.com"></script>
<link rel="stylesheet" href="{font_url}">
<style>
  :root {{ --brand: {p["brand"]}; --bg: {p["bg"]}; --text: {p["text"]}; --accent: {p["accent"]}; }}
  html, body {{ background: var(--bg); color: var(--text); font-family: '{t["body"]}', system-ui, sans-serif; }}
  .font-serif {{ font-family: '{t["display"]}', Georgia, serif; }}
  code, kbd, pre {{ font-family: '{t["mono"]}', ui-monospace, monospace; }}
</style>
</head>
<body>
{body}
</body>
</html>
"""


def main():
    parser = argparse.ArgumentParser(description="Scaffold HTML/React from a JSON layout spec.")
    parser.add_argument("spec", help="path to a layout.json")
    parser.add_argument("--target", choices=["html", "react"], default="html")
    parser.add_argument("--out", default="scaffold.html")
    args = parser.parse_args()

    spec = json.loads(Path(args.spec).read_text(encoding="utf-8"))
    if args.target == "html":
        out = build_html(spec)
    else:
        print("react target is spec-only in v2.8; use --target html for now and adapt by hand.", file=sys.stderr)
        return 2
    Path(args.out).write_text(out, encoding="utf-8")
    print(f"wrote {args.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
