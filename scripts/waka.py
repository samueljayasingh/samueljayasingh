"""Draw the WakaTime block in waka.md as a waka-readme style card the same size as the joke card."""
import re
import sys
from html import escape

ROW = re.compile(r"^(.+?)\s{2,}(.+?)\s{2,}[░▒▓█]+\s+([\d.]+)\s*%", re.M)

rows = ROW.findall(open(sys.argv[1], encoding="utf-8").read())[:5]
if not rows:
    sys.exit("no WakaTime rows found; keeping the old card")

BAR = 15  # shorter than waka-readme's 25 so the text stays readable at half width


def bar(percent):
    """Same block style as waka-readme: full blocks, one partial, then empty."""
    filled = BAR * min(percent, 100) / 100
    full = int(filled)
    part = ["", "▒", "▓"][int((filled - full) * 3)]
    return ("█" * full + part).ljust(BAR, "░")


lines = [f"{n:<11}{t:<16}{bar(float(p))} {float(p):05.2f} %" for n, t, p in rows]
widest = max(map(len, lines))

out = [
    '<svg xmlns="http://www.w3.org/2000/svg" width="390" height="195" viewBox="0 0 390 195" '
    'font-family="Consolas,Monaco,monospace" font-size="12">',
    '<rect width="390" height="195" rx="10" fill="#161b22"/>',
]
for i, line in enumerate(lines):
    out.append(
        f'<text x="12" y="{42 + i * 30}" fill="#c9d1d9" xml:space="preserve" '
        f'style="white-space:pre" textLength="{366 * len(line) / widest:.0f}" '
        f'lengthAdjust="spacingAndGlyphs">{escape(line)}</text>'
    )
open(sys.argv[2], "w", encoding="utf-8").write("\n".join(out + ["</svg>"]) + "\n")
