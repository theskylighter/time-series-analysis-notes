"""Figures for Chapter 5 (sample ACF, PACF).

Run:  python3 tools/visuals/build_ch5.py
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


def sample_acf(y, K):
    d = y - y.mean()
    c0 = (d * d).sum()
    return [float((d[:-k] * d[k:]).sum() / c0) for k in range(1, K + 1)]


def sample_vs_theory():
    rng = np.random.default_rng(8)
    n, K = 100, 20
    wn = rng.standard_normal(n)
    e = rng.standard_normal(n + 200)
    ar = np.zeros(n + 200)
    for t in range(1, n + 200):
        ar[t] = 0.7 * ar[t - 1] + e[t]
    ar = ar[200:]
    band = 1.96 / math.sqrt(n)
    s = Svg(W, 400, "Sample correlograms with the significance band",
            "Sample ACF for lags 1 to 20 from 100 values. Top: white noise, all bars but about one inside the band of plus or minus 0.196. "
            "Bottom: an AR(1) with phi = 0.7; the sample bars follow the theoretical 0.7 to the k (dots) for the first lags, "
            "then wander inside the band.")
    for i, (title, y, theo) in enumerate((("White noise, n = 100", wn, [0] * K),
                                          ("AR(1), φ = 0.7, n = 100", ar, [0.7 ** k for k in range(1, K + 1)]))):
        top = 44 + i * 170
        r = sample_acf(y, K)
        out = sum(abs(v) > band for v in r)
        print(title, "outside band:", out, [round(v, 2) for v in r[:5]])
        s.text(16, top - 14, f"{title}: {out} of 20 bars outside ±{band:.3f}", size=13, weight="700")
        ax = Axes(52, top, 376, 110, (0.3, 20.7), (-0.6, 1))
        frame(s, ax, yticks=(-0.5, 0, 0.5, 1), xticks=(1, 5, 10, 15, 20))
        for b in (band, -band):
            s.line(ax.x0, ax.Y(b), ax.x0 + ax.w, ax.Y(b), stroke=FG, w=1.1, dash="5 4")
        bars(s, ax, range(1, K + 1), r, color=[ORANGE if abs(v) > band else BLUE for v in r], width=0.55)
        if i == 1:
            for k, v in enumerate(theo, 1):
                s.circle(ax.X(k), ax.Y(v), 2.6, FG)
    caption(s, 16, 372, ["Dashed: ±1.96/√n. Orange bars are outside it. Black dots: the true ρ_{k} = 0.7^{k}.",
                         "Sample bars wobble around the truth by about ±0.2 at this n."], size=12)
    save(s, "sample_vs_theory")


if __name__ == "__main__":
    sample_vs_theory()
