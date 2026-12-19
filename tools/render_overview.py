"""Build the README figure from the linked numerical results with Python 3.10+."""
import csv
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
with (ROOT / 'results/annual-indicators.csv').open(encoding='utf-8-sig', newline='') as stream:
    rows = list(csv.DictReader(stream))

bars = [(r["year"], float(r["transfers_per_100_dec_dwellings"])) for r in rows]
metric = f"{bars[-1][1]:.2f}"
caption = "Transfers per 100 dwellings in 2023"

# Keep the common zero visible, including when contributions have both signs.
values = [x for _, x in bars]
low, high = min(0, min(values)), max(0, max(values))
if high == low:
    raise ValueError("Cannot scale a series with zero range")


def scale(value):
    return 705 + 318 * (value - low) / (high - low)


ink, muted, accent, warm = '#f6f9fb', '#c0d0dc', '#6edbc6', '#ffbb83'
svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="1160" height="304" '
       'viewBox="0 0 1160 304" role="img" aria-labelledby="label">',
       '<title id="label">Annual housing turnover</title>',
       '<rect width="1160" height="304" fill="#102638"/>',
       '<path d="M456 32V272" stroke="#446077"/>']


def text(x, y, label, size, color=ink, weight=400, anchor="start"):
    svg.append(f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" '
               f'font-family="Arial, sans-serif" font-weight="{weight}" '
               f'text-anchor="{anchor}">{escape(str(label))}</text>')


svg.append(f'<rect x="38" y="40" width="24" height="5" fill="{accent}"/>')
text(75, 49, "HOUSING ECONOMICS", 18, accent, 700)
text(36, 137, metric, 64, ink, 700)
text(39, 175, caption, 21)
text(39, 231, "Australia  /  Closing stock", 19, muted)
text(39, 259, "2018–2023", 19, muted)
text(493, 49, "Annual housing turnover", 23, ink, 700)
text(493, 79, "Transfers per 100 dwellings", 18, muted)
zero = scale(0)
svg.append(f'<path d="M{zero} 99V278" stroke="#8196a8"/>')
for i, (name, value) in enumerate(bars):
    y = 99 + (i + .5) * 179 / len(bars)
    color = accent if value >= 0 else warm
    text(493, y + 6, name, 19)
    svg.append(f'<rect x="{min(zero, scale(value)):.2f}" y="{y-6:.2f}" '
               f'width="{abs(scale(value)-zero):.2f}" height="12" fill="{color}"/>')
    text(1118, y + 6, f"{value:.2f}", 19, color, 700, "end")
svg.append('</svg>')
(ROOT / "overview.svg").write_text("\n".join(svg) + "\n", encoding="utf8", newline="\n")
