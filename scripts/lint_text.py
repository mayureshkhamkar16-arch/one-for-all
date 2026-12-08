#!/usr/bin/env python3
"""Fail when text files contain emojis, em dashes or en dashes.

Usage:
    python3 -I scripts/lint_text.py [PATH ...]

With no paths the current directory is scanned. Exit code 1 means violations
were found, 0 means clean. Binary files and common vendor folders are skipped.
"""

import os
import sys

EM_DASH = chr(0x2014)
EN_DASH = chr(0x2013)

SKIP_DIRS = {".git", "node_modules", "vendor", "dist", "build", ".venv", "venv", "__pycache__"}
TEXT_EXTENSIONS = {
    ".md", ".txt", ".py", ".js", ".jsx", ".ts", ".tsx", ".json", ".yml", ".yaml",
    ".html", ".css", ".scss", ".php", ".sql", ".sh", ".rb", ".go", ".rs", ".java",
    ".kt", ".swift", ".c", ".h", ".cpp", ".cs", ".toml", ".ini", ".xml", ".vue",
    ".svelte",
}

EMOJI_RANGES = (
    (0x1F000, 0x1FAFF),  # pictographs, emoticons, transport, supplemental symbols
    (0x2600, 0x27BF),    # miscellaneous symbols and dingbats
    (0x2300, 0x23FF),    # miscellaneous technical (watch, hourglass, and similar)
    (0x2B00, 0x2BFF),    # arrows and shapes used as emoji (stars, squares)
    (0xFE0F, 0xFE0F),    # emoji variation selector
    (0x200D, 0x200D),    # zero width joiner used in emoji sequences
)


def is_emoji(char):
    code = ord(char)
    return any(low <= code <= high for low, high in EMOJI_RANGES)


def iter_files(paths):
    for path in paths:
        if os.path.isfile(path):
            yield path
            continue
        for root, dirs, files in os.walk(path):
            dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
            for name in files:
                if os.path.splitext(name)[1].lower() in TEXT_EXTENSIONS:
                    yield os.path.join(root, name)


def scan(path):
    problems = []
    try:
        with open(path, "r", encoding="utf-8") as handle:
            for number, line in enumerate(handle, start=1):
                for column, char in enumerate(line, start=1):
                    if char == EM_DASH:
                        problems.append((number, column, "em dash"))
                    elif char == EN_DASH:
                        problems.append((number, column, "en dash"))
                    elif is_emoji(char):
                        problems.append((number, column, "emoji U+%04X" % ord(char)))
    except (UnicodeDecodeError, OSError):
        return []
    return problems


def main(argv):
    paths = argv[1:] or ["."]
    total = 0
    for path in iter_files(paths):
        for number, column, kind in scan(path):
            print("%s:%d:%d: %s" % (path, number, column, kind))
            total += 1
    if total:
        print("%d violation(s) found" % total)
        return 1
    print("clean")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
