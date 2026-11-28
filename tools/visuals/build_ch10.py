"""Path diagrams for Chapter 10 (multivariate series).

Run:  python3 tools/visuals/build_ch10.py
"""
import math, os
import numpy as np
from svglib import Svg, Axes, BLUE, ORANGE, GREEN, RED, FG, MUTED, GRID, num
from procplot import frame, series, bars, caption, PURPLE

OUT = os.path.join(os.path.dirname(__file__), "..", "..", "content", "diagrams")
W = 440


def save(svg, name):
    svg.save(os.path.join(OUT, name + ".svg"))
    print("wrote", name)


def lead_lag():
    rng = np.random.default_rng(12)
    T, burn = 120, 50
    e = rng.standard_normal(T + burn)
    x = np.zeros(T + burn)
    for t in range(1, T + burn):
        x[t] = 0.7 * x[t - 1] + e[t]
    y = np.roll(x, 3) + rng.normal(0, 0.5, T + burn)
    x, y = x[burn:], y[burn:]
    xs, ys = (x - x.mean()) / x.std(), (y - y.mean()) / y.std()
    K = 8
    def ccf(k):  # Corr(y_{t+k}, x_t)
        if k >= 0:
            return float(np.mean(ys[k:] * xs[:len(xs) - k]))
        return float(np.mean(ys[:k] * xs[-k:]))
    ks = list(range(-K, K + 1))
    r = [ccf(k) for k in ks]
    print("ccf peak at k =", ks[int(np.argmax(r))], round(max(r), 2))
    s = Svg(W, 400, "x leads y by 3 steps: paths and cross-correlations",
            "Top: x_t, an AR(1), and y_t, which copies x three steps later plus noise. Every bump in x reappears in y three steps on. "
            "Bottom: the sample cross-correlation Corr(y_(t+k), x_t) for k from -8 to 8 peaks at k = 3.")
    s.text(16, 22, "x_{t} (blue) and y_{t} = x_{t−3} + noise (orange)", size=13, weight="700")
    ax = Axes(52, 36, 376, 150, (0, 59), (-3, 3))
    frame(s, ax, yticks=(-3, 0, 3), xticks=(0, 20, 40, 59), xlabels=("1", "21", "41", "60"))
    series(s, ax, range(60), xs[:60], color=BLUE, w=1.6)
    series(s, ax, range(60), ys[:60], color=ORANGE, w=1.6)
    s.text(16, 232, "Cross-correlation Corr(y_{t+k}, x_{t}): peak at k = 3", size=13, weight="700")
    ax2 = Axes(52, 246, 376, 100, (-K - 0.7, K + 0.7), (-0.4, 1))
    frame(s, ax2, yticks=(0, 0.5, 1), xticks=(-8, -4, 0, 3, 8))
    bars(s, ax2, ks, r, color=[ORANGE if k == 3 else BLUE for k in ks], width=0.6)
    caption(s, 16, 378, ["A peak at a positive k means x moves first: x leads y by k steps."], size=12)
    save(s, "lead_lag")


def var1_paths():
    rng = np.random.default_rng(16)
    T = 80
    Phi = np.array([[0.6, 0.0], [0.2, 0.5]])
    delta = np.array([2.0, 1.0])
    Y = np.zeros((T, 2))
    Y[0] = [5, 4]
    for t in range(1, T):
        Y[t] = delta + Phi @ Y[t - 1] + rng.standard_normal(2)
    s = Svg(W, 318, "A VAR(1): two series that feed each other",
            "Eighty values of y1 and y2 from the VAR(1) with delta = (2, 1), Phi = [[0.6, 0], [0.2, 0.5]] and identity noise covariance. "
            "y1 hovers around its mean 5 and y2 around 4; because y2 depends on y1's past, y2 tends to follow y1's swings one step later.")
    s.text(16, 22, "y_{1t} (blue, mean 5) and y_{2t} (orange, mean 4)", size=13, weight="700")
    ax = Axes(52, 40, 376, 200, (0, T - 1), (0, 9))
    frame(s, ax, yticks=(0, 2, 4, 6, 8), xticks=(0, 20, 40, 60, 79), xlabels=("1", "21", "41", "61", "80"), zero=False)
    for m, col in ((5, BLUE), (4, ORANGE)):
        s.line(ax.x0, ax.Y(m), ax.x0 + ax.w, ax.Y(m), stroke=col, w=1, dash="4 4")
    series(s, ax, range(T), Y[:, 0], color=BLUE, w=1.6)
    series(s, ax, range(T), Y[:, 1], color=ORANGE, w=1.6)
    caption(s, 16, 284, ["y₂ = 1 + 0.2y₁(t−1) + 0.5y₂(t−1) + e₂: a high y₁ pushes y₂ up next period.",
                         "y₁ ignores y₂ (the 0 in Φ), so the influence runs one way."], size=12)
    save(s, "var1_paths")


if __name__ == "__main__":
    lead_lag()
    var1_paths()
