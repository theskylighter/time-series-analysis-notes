"""Figures for Chapter 3 (decomposition).

Run:  python3 tools/visuals/build_ch3.py
"""
import math, os
import numpy as np
from svglib import Svg, Axes, BLUE, ORANGE, GREEN, RED, FG, MUTED, GRID, LIGHTBLUE, LIGHTORANGE, num
from procplot import frame, series, band, scatter, bars, caption, PURPLE

OUT = os.path.join(os.path.dirname(__file__), "..", "..", "content", "diagrams")
W, L, R = 440, 52, 428
SALES = [30, 45, 60, 35, 34, 50, 66, 40, 38, 56, 72, 44]


def save(svg, name):
    svg.save(os.path.join(OUT, name + ".svg"))
    print("wrote", name)


def components_stack():
    """A synthetic monthly series and its pieces: trend, season, irregular (additive)."""
    rng = np.random.default_rng(17)
    t = np.arange(72)
    T = 50 + 0.4 * t
    S = 8 * np.sin(2 * np.pi * t / 12)
    I = rng.normal(0, 2, 72)
    Y = T + S + I
    s = Svg(W, 486, "A series and its three components",
            "Six years of a monthly series (top) split into a rising trend, a seasonal wave that repeats every 12 months, and "
            "irregular noise. Adding the three bottom panels gives the top panel.")
    panels = [("Y_{t} = T_{t} + S_{t} + I_{t}  (what you observe)", Y, FG, (40, 90)),
              ("Trend T_{t}: slow rise", T, BLUE, (40, 90)),
              ("Season S_{t}: same 12-month shape every year", S, ORANGE, (-12, 12)),
              ("Irregular I_{t}: leftover noise", I, MUTED, (-6, 6))]
    for i, (title, y, col, lim) in enumerate(panels):
        top = 44 + i * 108
        s.text(16, top - 14, title, size=13, weight="700")
        ax = Axes(L, top, R - L, 66, (0, 71), lim)
        ticks = (lim[0], (lim[0] + lim[1]) / 2, lim[1])
        frame(s, ax, yticks=ticks, xticks=(0, 12, 24, 36, 48, 60, 71) if i == 3 else (),
              xlabels=("0", "12", "24", "36", "48", "60", "72") if i == 3 else None)
        series(s, ax, t, y, color=col, w=1.5)
    caption(s, 16, 478, ["Horizontal: month. Read the top line as the sum of the three below it."], size=12)
    save(s, "components_stack")


def additive_vs_mult():
    t = np.arange(48)
    lvl = 100 + 6.25 * t                       # level 100 -> ~400
    idx = np.array([0.8, 1.0, 1.3, 0.9])
    eff = np.array([-20, 0, 30, -10])
    mult = lvl * idx[t % 4]
    add = lvl + eff[t % 4]
    s = Svg(W, 380, "Additive versus multiplicative seasonality",
            "Two quarterly series with the same trend from 100 to about 400. In the additive one the seasonal swing stays 50 units "
            "wide. In the multiplicative one the swing is a fixed percentage of the level, so it grows four-fold.")
    for i, (title, y, col, note) in enumerate((("Additive: Y = T + S", add, BLUE, "swing stays 50 units"),
                                               ("Multiplicative: Y = T × S", mult, ORANGE, "swing grows with the level"))):
        top = 40 + i * 165
        s.text(16, top - 12, title + f"  ({note})", size=13, weight="700", fill=col)
        ax = Axes(L, top, R - L, 115, (0, 47), (40, 560))
        frame(s, ax, yticks=(100, 300, 500), xticks=(0, 12, 24, 36, 47) if i == 1 else (),
              xlabels=("0", "12", "24", "36", "48") if i == 1 else None, zero=False)
        series(s, ax, t, lvl, color=MUTED, w=1.2, dash="5 4")
        series(s, ax, t, y, color=col, w=1.6, dots=2)
    caption(s, 16, 368, ["Dashed: the trend. Horizontal: quarter. Same seasonal shape in both."], size=12)
    save(s, "additive_vs_mult")


def sales_trend_deseason():
    y = np.array(SALES, float)
    ma4 = [(y[i:i + 4].sum()) / 4 for i in range(9)]            # at t = 2.5 .. 10.5
    cma = [(ma4[i] + ma4[i + 1]) / 2 for i in range(8)]          # at t = 3 .. 10
    S = {1: 0.747, 2: 1.070, 3: 1.382, 4: 0.801}
    des = [v / S[(i % 4) + 1] for i, v in enumerate(y)]
    print("ma4", ma4); print("cma", cma); print("deseason", [round(d, 1) for d in des])
    s = Svg(W, 318, "Quarterly sales, the centred moving average and the deseasonalised series",
            "The slides' 12 quarters of sales zig-zag between about 30 and 72. The centred 4-quarter moving average (trend, quarters "
            "3 to 10) rises smoothly from 43 to 52. Dividing each value by its seasonal index gives the deseasonalised series, which "
            "follows the trend without the zig-zag.")
    s.text(16, 22, "Slide sales data: three views", size=15, weight="700")
    ax = Axes(L, 40, R - L, 200, (0.5, 12.5), (25, 75))
    frame(s, ax, yticks=(30, 40, 50, 60, 70), xticks=range(1, 13), zero=False)
    series(s, ax, range(1, 13), y, color=MUTED, w=1.3, dots=3)
    series(s, ax, range(1, 13), des, color=ORANGE, w=1.8, dots=2.5)
    series(s, ax, range(3, 11), cma, color=BLUE, w=2.6)
    s.text(16, 284, "Grey: data. Blue: centred MA trend (quarters 3 to 10 only).", size=12, fill=MUTED)
    s.text(16, 302, "Orange: data ÷ seasonal index. Horizontal: quarter number.", size=12, fill=MUTED)
    save(s, "sales_trend_deseason")


if __name__ == "__main__":
    components_stack()
    additive_vs_mult()
    sales_trend_deseason()
