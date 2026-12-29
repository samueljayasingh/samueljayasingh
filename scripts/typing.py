"""Add a looping typing line to the top of the neofetch card."""
import re
import sys
from html import escape

LINES = [
    "AI Engineer · Agentic Systems · LLMs in Production",
    "Building systems that think.",
    "Multi-agent | RAG | MCP Protocol | GenAI",
]
SLOT = 4  # seconds per line
CHAR = 9.6  # widest expected monospace character, so the clip never cuts text

svg = open(sys.argv[1], encoding="utf-8").read()
total = SLOT * len(LINES)
parts = []
for i, line in enumerate(LINES):
    length = len(line) * CHAR
    width = length + 24
    x = (985 - width) / 2
    start = i / len(LINES)
    step = 1 / len(LINES)
    # hidden -> typed out -> held -> cleared, then hidden until the loop restarts
    frames = [(0, 0), (start, 0), (start + 0.4 * step, width),
              (start + 0.95 * step, width), (start + step, 0), (1, 0)]
    if i == 0:
        frames = frames[1:]
    if i == len(LINES) - 1:
        frames = frames[:-1]
    parts.append(
        f'<clipPath id="type{i}"><rect x="{x:.0f}" y="14" height="28" width="0">'
        f'<animate attributeName="width" dur="{total}s" repeatCount="indefinite" '
        f'values="{";".join(f"{v:.0f}" for _, v in frames)}" '
        f'keyTimes="{";".join(f"{k:.4f}" for k, _ in frames)}"/></rect></clipPath>'
        f'<text x="492" y="34" text-anchor="middle" fill="#7F77DD" '
        f'clip-path="url(#type{i})">{escape(line)}</text>'
    )
# the service always draws 530px; crop the unused space to keep the page short
svg = svg.replace('height="530px"', 'height="544px" viewBox="0 0 985 544"', 1)
svg = svg.replace('height="530px" fill', 'height="544px" fill', 1)
# move the card body down to make room for the typing line
svg = re.sub(r'(<rect [^>]*rx="15"/>)', r'\1\n<g transform="translate(0,52)">', svg, count=1)
svg = re.sub(r"</svg>\s*$", lambda _: "</g>\n" + "\n".join(parts) + "\n</svg>\n", svg)
open(sys.argv[2], "w", encoding="utf-8").write(svg)
