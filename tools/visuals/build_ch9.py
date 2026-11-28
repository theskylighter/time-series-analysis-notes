"""Path diagrams for Chapter 9 (long memory).

Run:  python3 tools/visuals/build_ch9.py
"""
import math, os
import numpy as np
from svglib import Svg, Axes, BLUE, ORANGE, GREEN, RED, FG, MUTED, GRID, num
from procplot import frame, series, caption, PURPLE

OUT = os.path.join(os.path.dirname(__file__), "..", "..", "content", "diagrams")
W = 440


def save(svg, name):
    svg.save(os.path.join(OUT, name + ".svg"))
    print("wrote", name)


def frac_psi(d, J):
    psi = np.empty(J)
    psi[0] = 1.0
    for j in range(1, J):
        psi[j] = psi[j - 1] * (j - 1 + d) / j
    return psi


def arfima_paths():
    rng = np.random.default_rng(2024)
    T, J = 300, 3000
    e = rng.standard_normal(T + J)
    rows = [(-0.3, ORANGE, "d = −0.3: anti-persistent, choppier than noise"),
            (0.0, MUTED, "d = 0: white noise"),
            (0.3, BLUE, "d = 0.3: long memory, long slow swings"),
            (0.45, PURPLE, "d = 0.45: very long memory, wanders for ages")]
    H = 40 + len(rows) * 100 + 30
    s = Svg(W, H, "ARFIMA(0, d, 0) paths for four values of d",
            "Three hundred values of fractionally differenced noise built from the same shocks. With d = -0.3 the path is choppier than white noise; "
            "d = 0 is white noise; d = 0.3 shows long slow swings; d = 0.45 wanders far from zero for long stretches although it is still stationary.")
    for i, (d, col, label) in enumerate(rows):
        psi = frac_psi(d, J)
        y = np.array([np.dot(psi, e[t + J - np.arange(J)]) for t in range(T)])
        y = (y - y.mean()) / y.std()
        top = 40 + i * 100
        s.text(16, top - 12, label, size=13, weight="700", fill=col if col != MUTED else FG)
        ax = Axes(52, top, 376, 62, (0, T - 1), (-3.5, 3.5))
        frame(s, ax, yticks=(-3, 0, 3), xticks=(0, 150, 299) if i == len(rows) - 1 else (),
              xlabels=("1", "150", "300") if i == len(rows) - 1 else None, tick=11)
        series(s, ax, range(T), y, color=col, w=1)
    caption(s, 16, H - 12, ["Same shocks in every row, each rescaled to variance 1."], size=12)
    save(s, "arfima_paths")


if __name__ == "__main__":
    arfima_paths()
