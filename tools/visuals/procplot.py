"""Reusable plotting helpers for process diagrams (sample paths, ensembles, scatters, bar charts).

Built on svglib (440-wide viewBox, white card, system-ui). Every generator that uses this module
fixes its numpy seed so the figures are reproducible.
"""
import numpy as np
from svglib import Svg, Axes, BLUE, ORANGE, GREEN, RED, FG, MUTED, GRID, LIGHTBLUE, LIGHTORANGE, num

PURPLE = "#7c3aed"
LIGHTGREEN = "#dcfce7"


def frame(svg, ax, yticks=(), xticks=(), tick=12, zero=True, ylabels=None, xlabels=None, box=False):
    """Grid lines at yticks, labels at xticks, a darker zero line."""
    for i, v in enumerate(yticks):
        y = ax.Y(v)
        svg.line(ax.x0, y, ax.x0 + ax.w, y, stroke=GRID, w=1)
        lab = ylabels[i] if ylabels else num(v, 2)
        svg.text(ax.x0 - 5, y + 4, lab, size=tick, anchor="end", fill=MUTED)
    for i, t in enumerate(xticks):
        lab = xlabels[i] if xlabels else num(t, 2)
        svg.text(ax.X(t), ax.y0 + ax.h + tick + 3, lab, size=tick, anchor="middle", fill=MUTED)
    if zero and ax.ylim[0] < 0 < ax.ylim[1]:
        svg.line(ax.x0, ax.Y(0), ax.x0 + ax.w, ax.Y(0), stroke=MUTED, w=1.1)
    if box:
        svg.rect(ax.x0, ax.y0, ax.w, ax.h, "none", stroke=GRID, sw=1)


def series(svg, ax, ts, ys, color=BLUE, w=1.6, opacity=None, dash=None, dots=0):
    pts = [(ax.X(t), ax.Y(v)) for t, v in zip(ts, ys)]
    svg.polyline(pts, stroke=color, w=w, opacity=opacity, dash=dash)
    if dots:
        for x, y in pts:
            svg.circle(x, y, dots, color)


def band(svg, ax, ts, lo, hi, fill=LIGHTBLUE, opacity=0.6):
    up = [(ax.X(t), ax.Y(v)) for t, v in zip(ts, hi)]
    dn = [(ax.X(t), ax.Y(v)) for t, v in zip(ts, lo)][::-1]
    d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in up + dn) + " Z"
    svg.add(f'<path d="{d}" fill="{fill}" stroke="none" opacity="{opacity}"/>')


def scatter(svg, ax, xs, ys, color=BLUE, r=2.4, opacity=0.75):
    for x, y in zip(xs, ys):
        svg.add(f'<circle cx="{ax.X(x):.1f}" cy="{ax.Y(y):.1f}" r="{r}" fill="{color}" fill-opacity="{opacity}"/>')


def bars(svg, ax, xs, hs, color=BLUE, width=0.6, labels=None, size=12):
    for i, (x, h) in enumerate(zip(xs, hs)):
        x0 = ax.X(x - width / 2); x1 = ax.X(x + width / 2)
        y0, y1 = ax.Y(0), ax.Y(h)
        c = color if isinstance(color, str) else color[i]
        svg.rect(x0, min(y0, y1), x1 - x0, abs(y1 - y0), c)
        if labels:
            svg.text((x0 + x1) / 2, (y1 - 4) if h >= 0 else (y1 + size + 2), labels[i], size=size, anchor="middle")


def hist_side(svg, ax, x_at, values, bins, scale, color=ORANGE, opacity=0.55):
    """Horizontal histogram drawn to the right of x = x_at (data coordinates on the y axis)."""
    counts, edges = np.histogram(values, bins=bins)
    base = ax.X(x_at)
    for c, a, b in zip(counts, edges[:-1], edges[1:]):
        if c == 0:
            continue
        y0, y1 = ax.Y(b), ax.Y(a)
        svg.add(f'<rect x="{base:.1f}" y="{y0:.1f}" width="{c * scale:.1f}" height="{y1 - y0 - 0.6:.1f}" '
                f'fill="{color}" fill-opacity="{opacity}"/>')


def caption(svg, x, y, lines, size=13, fill=MUTED, lh=17):
    for i, s in enumerate(lines):
        svg.text(x, y + i * lh, s, size=size, fill=fill)
