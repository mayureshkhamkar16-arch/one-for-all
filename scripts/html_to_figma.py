#!/usr/bin/env python3
"""HTML + Tailwind to a Figma-friendly JSON payload for designer handoff.

Usage: python3 scripts/html_to_figma.py <html-file> --out <file.fig.json>

Produces a JSON tree a small Figma plugin can read to build nodes. Motion is flattened to annotations.
Stdlib only (html.parser).
"""
import argparse
import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

TW_COLOR = re.compile(r"\b(bg|text|border)-([a-z]+)-?(\d{2,3})?\b")
TW_SPACING = re.compile(r"\b(p|m|px|py|mx|my|pt|pb|pl|pr|mt|mb|ml|mr)-(\d+|px)\b")
TW_SIZE = re.compile(r"\b(w|h|min-w|min-h|max-w|max-h)-(\d+|px|auto|full)\b")
TW_FLEX = re.compile(r"\b(flex|grid|items-|justify-|gap-\d+)\b")
TW_TEXT = re.compile(r"\btext-(xs|sm|base|lg|xl|\dxl)\b")


class HtmlToFigma(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = {"type": "root", "children": []}
        self.stack = [self.root]
        self.annotations = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        classes = (a.get("class") or "").split()
        node = {
            "type": tag,
            "id": a.get("id"),
            "classes": classes,
            "attrs": {k: v for k, v in a.items() if k not in ("class",)},
            "tokens": self._token_summary(classes),
            "children": [],
            "text": "",
        }
        if any(c.startswith("animate-") or c.startswith("transition") or c.startswith("hover:") for c in classes):
            self.annotations.append({
                "selector": f"{tag}#{a.get('id') or ''}.{'.'.join(classes[:3])}",
                "note": "has motion / hover state that Figma cannot render; designer to add by hand"
            })
        self.stack[-1]["children"].append(node)
        self.stack.append(node)

    def handle_endtag(self, tag):
        if len(self.stack) > 1:
            self.stack.pop()

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        self.handle_endtag(tag)

    def handle_data(self, data):
        text = data.strip()
        if not text:
            return
        if self.stack[-1] is self.root:
            return
        self.stack[-1]["text"] += (" " + text if self.stack[-1]["text"] else text)

    def _token_summary(self, classes):
        text = " ".join(classes)
        tokens = {
            "colors": [f"{m.group(0)}" for m in TW_COLOR.finditer(text)],
            "spacing": [f"{m.group(0)}" for m in TW_SPACING.finditer(text)],
            "size": [f"{m.group(0)}" for m in TW_SIZE.finditer(text)],
            "layout": [f"{m.group(0)}" for m in TW_FLEX.finditer(text)],
            "typescale": [f"{m.group(0)}" for m in TW_TEXT.finditer(text)],
        }
        return {k: v for k, v in tokens.items() if v}


def main():
    parser = argparse.ArgumentParser(description="HTML + Tailwind to Figma-JSON.")
    parser.add_argument("html", help="path to an .html file")
    parser.add_argument("--out", default="figma-export.json")
    args = parser.parse_args()

    src = Path(args.html).read_text(encoding="utf-8")
    p = HtmlToFigma()
    p.feed(src)

    payload = {
        "format": "ofa-figma-v1",
        "tree": p.root,
        "annotations": p.annotations,
        "note": "Motion, hover state, JS interactivity are flattened to annotations. Fonts and licensed images stub out.",
    }
    Path(args.out).write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print(f"wrote {args.out}")
    print(f"annotations: {len(p.annotations)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
