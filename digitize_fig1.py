"""Read the plotted points of Fig. 1 ("Graphical representation showing the correlation between
calculated activity and observed activity") from the article PDF and write fig1_points.csv.

Needs the PMC Open Access PDF at sources/PMC7476855.1.pdf
(https://pmc-oa-opendata.s3.amazonaws.com/PMC7476855.1/PMC7476855.1.pdf) and poppler's
pdftocairo. The figure is vector graphics on page 5: 11 blue diamond markers and an axis frame
with ticks at 0, 1, ..., 6 on both axes. Marker centres are converted to axis units from the
tick positions. The series order is the order of the markers in the PDF's drawing stream.
"""
import csv
import re
import subprocess
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
PDF = HERE / "sources" / "PMC7476855.1.pdf"
MARKER = "rgb(29.019165%, 49.411011%, 73.332214%)"   # diamond fill colour
AXIS = "rgb(52.49939%, 52.49939%, 52.49939%)"        # axis lines and ticks

with tempfile.TemporaryDirectory() as tmp:
    svg = Path(tmp) / "p5.svg"
    subprocess.run(["pdftocairo", "-f", "5", "-l", "5", "-svg", str(PDF), str(svg)], check=True)
    s = svg.read_text()


def boxes(colour):
    out = []
    for m in re.finditer(r'<path[^>]*fill="%s"[^>]*d="([^"]*)"' % re.escape(colour), s):
        out.append(m.group(1))
    return out


def coords(d):
    v = [float(x) for x in re.findall(r"-?\d+\.?\d*", d)]
    return v[0::2], v[1::2]


axis = boxes(AXIS)
# y ticks: small horizontal bars left of the y axis; x ticks: small vertical bars below the x axis
ytick, xs_t = [], []
for p in axis:
    for blk in re.findall(r"M [^Z]*Z", p):
        x, y = coords(blk)
        if len(x) != 4:
            continue
        if max(x) < 97.6 and max(x) - min(x) > 2:          # y tick: horizontal bar
            ytick.append((min(y) + max(y)) / 2)
        elif min(y) > 177 and max(y) - min(y) > 2:         # x tick: vertical bar
            xs_t.append((min(x) + max(x)) / 2)
y_ticks = sorted(ytick, reverse=True)       # SVG y grows downward: value 0 at the bottom
x_ticks = sorted(xs_t)
assert len(x_ticks) == 7 and len(y_ticks) == 7, (x_ticks, y_ticks)
x0, x6, y0, y6 = x_ticks[0], x_ticks[-1], y_ticks[0], y_ticks[-1]

TRAINING = ["A2", "A3", "A5", "A6", "A7", "A8", "A9", "A10", "A11", "A14", "A15"]
pts = []
for d in boxes(MARKER):
    x, y = coords(d)
    cx, cy = (min(x) + max(x)) / 2, (min(y) + max(y)) / 2
    pts.append((6 * (cx - x0) / (x6 - x0), 6 * (y0 - cy) / (y0 - y6)))
assert len(pts) == 11, len(pts)

with open(HERE / "fig1_points.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["series_order", "compound_training_order", "x_observed_activity_axis", "y_calculated_activity_axis"])
    for i, (x, y) in enumerate(pts):
        w.writerow([i + 1, TRAINING[i], f"{x:.4f}", f"{y:.4f}"])
print(f"{len(pts)} markers written to fig1_points.csv (x ticks {x0:.2f}..{x6:.2f} pt, y ticks {y0:.2f}..{y6:.2f} pt)")
