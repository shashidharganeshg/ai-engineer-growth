#!/usr/bin/env python3
"""Update the README progress table and progress-card.svg from the checklists."""

import re
import sys
from datetime import datetime, timezone
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "README.md"
CARD = ROOT / "progress-card.svg"

TRACKS = [
    ("Data Structures & Algorithms", "dsa", "#ffa116"),
    ("System Design", "system-design", "#58a6ff"),
    ("AI Engineering Scenarios", "ai-fde-scenarios", "#bc8cff"),
    ("Communication & Leadership", "behavioral-star", "#3fb950"),
    ("Aptitude & Problem Solving", "aptitude", "#f778ba"),
]

START = "<!-- PROGRESS:START -->"
END = "<!-- PROGRESS:END -->"
CHECKBOX = re.compile(r"^\s*[-*+] \[([ xX])\]\s", re.MULTILINE)
FONT = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"


def count_items(path):
    marks = CHECKBOX.findall(path.read_text(encoding="utf-8"))
    return sum(mark in "xX" for mark in marks), len(marks)


def percent(done, total):
    return 100 * done / total if total else 0.0


def format_percent(done, total):
    return f"{percent(done, total):.1f}".removesuffix(".0") + "%"


def text_bar(done, total, width=20):
    filled = width * done // total if total else 0
    if done and not filled:
        filled = 1
    return "█" * filled + "░" * (width - filled)


def render_table(rows, done, total):
    lines = [
        "| Track | Progress | Percentage | Done/Total |",
        "| --- | --- | ---: | ---: |",
    ]
    for name, folder, _, d, t in rows:
        lines.append(
            f"| [{name}]({folder}/checklist.md) | `{text_bar(d, t)}` "
            f"| {format_percent(d, t)} | {d}/{t} |"
        )
    lines.append(
        f"| **Overall** | `{text_bar(done, total)}` "
        f"| **{format_percent(done, total)}** | **{done}/{total}** |"
    )
    return "\n".join(lines)


def update_readme(table):
    text = README.read_text(encoding="utf-8")
    if text.count(START) != 1 or text.count(END) != 1 or text.index(START) > text.index(END):
        sys.exit(f"README.md must contain one {START} followed by one {END}")
    before, rest = text.split(START)
    after = rest.split(END)[1]
    write(README, f"{before}{START}\n{table}\n{END}{after}")


def render_card(rows, done, total, updated):
    width, pad, top, row_height = 495, 25, 88, 40
    inner = width - 2 * pad
    right = width - pad
    height = top + row_height * len(rows) + 26
    summary = f"{done}/{total} completed, {format_percent(done, total)} overall"
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">',
        '<title id="title">AI Engineer Growth</title>',
        f'<desc id="desc">{escape(summary)}</desc>',
        f'<rect x="0.5" y="0.5" width="{width - 1}" height="{height - 1}" rx="8" '
        'fill="#0d1117" stroke="#30363d"/>',
        f'<g font-family="{FONT}">',
        f'<text x="{pad}" y="36" font-size="18" font-weight="600" fill="#e6edf3">'
        "AI Engineer Growth</text>",
        f'<text x="{pad}" y="57" font-size="12" fill="#8b949e">'
        "Becoming a better AI Engineer, one topic at a time</text>",
        f'<text x="{right}" y="36" font-size="18" font-weight="600" fill="#e6edf3" '
        f'text-anchor="end">{format_percent(done, total)}</text>',
        f'<text x="{right}" y="57" font-size="12" fill="#8b949e" text-anchor="end">'
        f"{done}/{total} done</text>",
    ]
    for index, (name, _, color, d, t) in enumerate(rows):
        y = top + index * row_height
        parts += [
            f'<text x="{pad}" y="{y}" font-size="13" fill="#e6edf3">{escape(name)}</text>',
            f'<text x="{right}" y="{y}" font-size="12" fill="#8b949e" text-anchor="end">'
            f'{d}/{t} · <tspan fill="{color}" font-weight="600">{format_percent(d, t)}</tspan></text>',
            f'<rect x="{pad}" y="{y + 9}" width="{inner}" height="8" rx="4" fill="#21262d"/>',
        ]
        if d:
            bar = max(8, inner * d / t)
            parts.append(
                f'<rect x="{pad}" y="{y + 9}" width="{bar:.1f}" height="8" rx="4" fill="{color}"/>'
            )
    parts += [
        f'<text x="{pad}" y="{height - 16}" font-size="11" fill="#8b949e">'
        f"Last updated: {updated}</text>",
        "</g>",
        "</svg>",
    ]
    return "\n".join(parts) + "\n"


def write(path, text):
    with path.open("w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


def main():
    rows = [
        (name, folder, color, *count_items(ROOT / folder / "checklist.md"))
        for name, folder, color in TRACKS
    ]
    done = sum(row[3] for row in rows)
    total = sum(row[4] for row in rows)
    updated = datetime.now(timezone.utc).strftime("%Y-%m-%d")

    update_readme(render_table(rows, done, total))
    write(CARD, render_card(rows, done, total, updated))

    for name, _, _, d, t in rows:
        print(f"{name}: {d}/{t} ({format_percent(d, t)})")
    print(f"Overall: {done}/{total} ({format_percent(done, total)})")


if __name__ == "__main__":
    main()
