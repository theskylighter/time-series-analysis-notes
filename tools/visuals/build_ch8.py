"""Figures for Chapter 8 (forecasting): exponential smoothing and Holt.

Run:  python3 tools/visuals/build_ch8.py
"""
import math, os
import numpy as np
from svglib import Svg, Axes, BLUE, ORANGE, GREEN, RED, FG, MUTED, GRID, LIGHTBLUE, LIGHTORANGE, num
from procplot import frame, series, bars, caption, PURPLE

OUT = os.path.join(os.path.dirname(__file__), "..", "..", "content", "diagrams")
W = 440


def save(svg, name):
    svg.save(os.path.join(OUT, name + ".svg"))
    print("wrote", name)


def ses(y, a, s0):
    out, s = [], s0
    for v in y:
        s = a * v + (1 - a) * s
        out.append(s)
    return np.array(out)


def ses_smoothing():
    rng = np.random.default_rng(6)
    T = 60
    level = 20 + np.cumsum(rng.normal(0, 0.35, T))
    y = level + rng.normal(0, 1.5, T)
    s_lo, s_hi = ses(y, 0.2, y[0]), ses(y, 0.8, y[0])
    sv = Svg(W, 310, "Exponential smoothing with a small and a large alpha",
             "Sixty noisy values around a slowly wandering level. With alpha = 0.2 the smoothed line is calm and follows the level "
             "with a delay. With alpha = 0.8 it copies almost every wiggle of the data.")
    sv.text(16, 22, "Data (grey) and two smoothers S_{t} = αy_{t} + (1 − α)S_{t−1}", size=13, weight="700")
    lo, hi = math.floor(y.min()) - 1, math.ceil(y.max()) + 1
    ax = Axes(52, 40, 376, 200, (0, T - 1), (lo, hi))
    frame(sv, ax, yticks=(lo, (lo + hi) // 2, hi), xticks=(0, 20, 40, 59), xlabels=("1", "21", "41", "60"), zero=False)
    series(sv, ax, range(T), y, color=MUTED, w=1, dots=1.8)
    series(sv, ax, range(T), s_hi, color=ORANGE, w=1.6)
    series(sv, ax, range(T), s_lo, color=BLUE, w=2.4)
    caption(sv, 16, 278, ["Blue: α = 0.2, smooth but slow to react. Orange: α = 0.8, quick but jumpy.",
                          "The forecast for every future period is the last smoothed value."], size=12)
    save(sv, "ses_smoothing")


def holt_vs_ses():
    rng = np.random.default_rng(9)
    T, H = 40, 8
    t = np.arange(T)
    y = 50 + 2.0 * t + rng.normal(0, 3, T)
    a, b = 0.4, 0.3
    s_ses = ses(y, a, y[0])
    lv, sl = y[0], y[1] - y[0]
    for v in y[1:]:
        prev = lv
        lv = a * v + (1 - a) * (lv + sl)
        sl = b * (lv - prev) + (1 - b) * sl
    tf = np.arange(T - 1, T + H)
    holt_f = lv + sl * (tf - (T - 1))
    ses_f = np.full(len(tf), s_ses[-1])
    print("holt level %.2f slope %.2f; ses last %.2f" % (lv, sl, s_ses[-1]))
    sv = Svg(W, 310, "On trending data, SES lags while Holt follows the trend",
             "Forty values rising by about 2 per period. Simple exponential smoothing with alpha = 0.4 runs below the data and its forecast "
             "is a flat line. Holt's method, with a slope term, keeps up with the data and its forecast continues the trend.")
    sv.text(16, 22, "Trending data: SES (flat forecast) vs Holt (sloped forecast)", size=13, weight="700")
    ax = Axes(52, 40, 376, 200, (0, T + H - 1), (40, 150))
    frame(sv, ax, yticks=(50, 75, 100, 125, 150), xticks=(0, 20, 39, 47), xlabels=("1", "21", "40", "48"), zero=False)
    sv.line(ax.X(T - 1), ax.y0, ax.X(T - 1), ax.y0 + ax.h, stroke=GRID, w=1.2, dash="4 4")
    series(sv, ax, t, y, color=MUTED, w=1, dots=2)
    series(sv, ax, t, s_ses, color=ORANGE, w=1.8)
    series(sv, ax, tf, ses_f, color=ORANGE, w=2, dash="6 4")
    series(sv, ax, tf, holt_f, color=BLUE, w=2.2, dash="6 4")
    sv.text(ax.X(T - 1) + 4, ax.y0 + ax.h - 8, "forecast →", size=12, fill=MUTED)
    caption(sv, 16, 278, ["Grey: data. Orange: SES and its flat forecast. Blue dashed: Holt's forecast,",
                          "level + h × slope, which continues the trend."], size=12)
    save(sv, "holt_vs_ses")


if __name__ == "__main__":
    ses_smoothing()
    holt_vs_ses()
