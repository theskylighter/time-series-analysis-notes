"""Figures for Chapter 2 (the derivation toolkit).

Run:  python3 tools/visuals/build_ch2.py
"""
import math, os
import numpy as np
from svglib import Svg, Axes, BLUE, ORANGE, GREEN, RED, FG, MUTED, GRID, LIGHTBLUE, LIGHTORANGE, num
from procplot import frame, series, band, scatter, bars, caption, PURPLE

OUT = os.path.join(os.path.dirname(__file__), "..", "..", "content", "diagrams")
W, L, R = 440, 52, 428


def save(svg, name):
    svg.save(os.path.join(OUT, name + ".svg"))
    print("wrote", name)


def shock_grid(s, top, rows, cols, highlight=None, cw=56, x0=96, rh=44, notes=None):
    """rows: [(label, {col_index: weight})]; cols: shock labels. Cell shading ~ |weight|."""
    for j, c in enumerate(cols):
        s.text(x0 + j * cw + cw / 2, top - 8, c, size=13, anchor="middle", fill=FG, weight="600")
    if highlight is not None:
        s.rect(x0 + highlight * cw + 1, top - 26, cw - 2, rh * len(rows) + 30, "none", stroke=ORANGE, sw=2.2, rx=6)
    for i, (lab, ws) in enumerate(rows):
        y = top + i * rh
        s.text(x0 - 10, y + rh / 2 + 5, lab, size=14, anchor="end", weight="700")
        for j in range(len(cols)):
            w = ws.get(j)
            if w is None:
                s.rect(x0 + j * cw + 4, y + 5, cw - 8, rh - 10, "#fafafa", stroke=GRID, rx=5)
                s.text(x0 + j * cw + cw / 2, y + rh / 2 + 5, "0", size=13, anchor="middle", fill=MUTED)
            else:
                op = 0.18 + 0.72 * min(1, abs(w))
                col = BLUE if w >= 0 else ORANGE
                s.add(f'<rect x="{x0 + j * cw + 4:.1f}" y="{y + 5:.1f}" width="{cw - 8}" height="{rh - 10}" rx="5" '
                      f'fill="{col}" fill-opacity="{op:.2f}"/>')
                s.text(x0 + j * cw + cw / 2, y + rh / 2 + 5, num(w, 3), size=13, anchor="middle",
                       fill="#fff" if op > 0.55 else FG, weight="600")
        if notes:
            s.text(x0 + len(cols) * cw + 8, y + rh / 2 + 5, notes[i], size=13, fill=ORANGE, weight="600")


def future_news_timeline():
    phi = 0.6
    cols = ["e_{t−4}", "e_{t−3}", "e_{t−2}", "e_{t−1}", "e_{t}", "e_{t+1}"]
    # weights of e_{t-k} in Y_{t-1} and Y_t for AR(1): psi_j = phi^j
    ym1 = {3 - j: phi ** j for j in range(4)}        # Y_{t-1}: e_{t-1} (col 3) weight 1, e_{t-2} 0.6, ...
    y0 = {4 - j: phi ** j for j in range(5)}         # Y_t: e_t (col 4) weight 1, ...
    s = Svg(W, 250, "Which shocks are inside each value",
            "For the AR(1) Y_t = 0.6 Y_(t-1) + e_t, a grid of shock weights. Y_(t-1) contains e_(t-1) with weight 1, e_(t-2) with 0.6, "
            "e_(t-3) with 0.36 and so on, but not e_t. Y_t contains e_t with weight 1, e_(t-1) with 0.6, and so on. The column for e_t is "
            "highlighted: weight 0 in Y_(t-1), so E(e_t Y_(t-1)) = 0; weight 1 in Y_t, so E(e_t Y_t) = sigma squared.")
    s.text(16, 22, "AR(1) Y_{t} = 0.6Y_{t−1} + e_{t}: weight of each shock", size=15, weight="700")
    shock_grid(s, 70, [("Y_{t−1}", ym1), ("Y_{t}", y0)], cols, highlight=4, cw=50, x0=70)
    caption(s, 16, 196, ["Orange column: today's shock e_{t}. It is not in Y_{t−1} (weight 0),",
                         "so E(e_{t}Y_{t−1}) = 0. It is in Y_{t} with weight 1, so E(e_{t}Y_{t}) = σ².",
                         "In general E(e_{t−j}Y_{t}) = σ² × (weight of e_{t−j} in Y_{t})."], size=12)
    save(s, "future_news_timeline")


def ma2_shock_lists():
    th = [1, 0.7, -0.2]
    cols = ["e_{t−2}", "e_{t−1}", "e_{t}", "e_{t+1}", "e_{t+2}", "e_{t+3}"]
    rows = []
    for k in range(4):
        rows.append((f"X_{{t+{k}}}" if k else "X_{t}", {2 + k - j: th[j] for j in range(3) if 0 <= 2 + k - j < 6}))
    notes = ["γ(0)/σ² = 1.53", "γ(1)/σ² = 0.56", "γ(2)/σ² = −0.2", "γ(3) = 0"]
    s = Svg(W, 300, "Shock lists of an MA(2) at four times",
            "X_t = Z_t + 0.7 Z_(t-1) - 0.2 Z_(t-2). Each row shows the weights of the shocks inside X_t, X_(t+1), X_(t+2), X_(t+3). "
            "The covariance with X_t comes only from columns where both rows have a weight: lag 1 shares two shocks, lag 2 one, lag 3 none.")
    s.text(16, 22, "X_{t} = e_{t} + 0.7e_{t−1} − 0.2e_{t−2}", size=15, weight="700")
    shock_grid(s, 64, rows, cols, cw=44, x0=70, rh=42)
    for k, n in enumerate(notes):
        s.text(70 + 6 * 44 + 8, 64 + k * 42 + 26, n, size=12, fill=ORANGE if k else FG, weight="600")
    caption(s, 16, 250, ["Covariance of X_{t} with X_{t+k}: multiply the two weights in every shared column",
                         "and add, times σ². From lag 3 on, X_{t} and X_{t+k} share no column, so the",
                         "ACF cuts off."], size=12)
    save(s, "ma2_shock_lists")




def ar_paths_acf():
    """Two AR models: a sample path (left) and the theoretical ACF from the recursion (right)."""
    rng = np.random.default_rng(42)
    T = 120
    e = rng.standard_normal(T + 200)
    models = [("AR(1): Y_{t} = 0.6Y_{t−1} + e_{t}", (0.6, 0.0), "ρ_{h} = 0.6^{h}"),
              ("AR(2): Y_{t} = 1.2Y_{t−1} − 0.5Y_{t−2} + e_{t}", (1.2, -0.5), "damped wave")]
    s = Svg(W, 432, "AR(1) and AR(2): a path and the ACF from the recursion",
            "Left: 120 simulated values of each model. Right: its theoretical autocorrelations for lags 1 to 10, from the recursion "
            "rho_h = phi1 rho_(h-1) + phi2 rho_(h-2). The AR(1) ACF decays geometrically (0.6, 0.36, 0.216, ...). "
            "The AR(2) ACF starts at 0.8, 0.46, 0.152, turns negative at lag 4 and swings back: a damped wave.")
    for i, (title, (p1, p2), note) in enumerate(models):
        top = 40 + i * 196
        y = np.zeros(T + 200)
        for t in range(2, T + 200):
            y[t] = p1 * y[t - 1] + p2 * y[t - 2] + e[t]
        y = y[200:]
        rho = [1.0, p1 / (1 - p2)]
        for h in range(2, 11):
            rho.append(p1 * rho[-1] + p2 * rho[-2])
        print(title, [round(r, 3) for r in rho[1:7]])
        s.text(16, top - 14, title, size=14, weight="700")
        lim = math.ceil(np.abs(y).max())
        ax = Axes(40, top, 220, 120, (0, T - 1), (-lim, lim))
        frame(s, ax, yticks=(-lim, 0, lim), xticks=(0, 60, 119), xlabels=("1", "60", "120"))
        series(s, ax, range(T), y, color=BLUE, w=1.1)
        ax2 = Axes(292, top, 136, 120, (0.3, 10.7), (-1, 1))
        frame(s, ax2, yticks=(-1, 0, 1), xticks=(1, 5, 10))
        bars(s, ax2, range(1, 11), rho[1:], color=[BLUE if v >= 0 else ORANGE for v in rho[1:]], width=0.6)
        s.text(292 + 68, top + 157, f"ACF: {note}", size=12, anchor="middle", fill=MUTED)
        s.text(150, top + 157, "a sample path", size=12, anchor="middle", fill=MUTED)
    caption(s, 16, 424, ["The ACF bars are exact values from multiply-and-take-expectations."], size=12)
    save(s, "ar_paths_acf")


def unroll_weights():
    s = Svg(W, 330, "Unrolled weights for three values of phi",
            "Weights phi to the power j on the shock from j steps ago, for j = 0 to 12. With phi = 0.6 they shrink fast (0.6, 0.36, 0.216, ...). "
            "With phi = 1 every weight stays 1. With phi = 1.1 they grow (1.1, 1.21, ... 3.14 at j = 12).")
    cases = [(0.6, BLUE, "φ = 0.6: old shocks fade (stationary)"),
             (1.0, MUTED, "φ = 1: nothing fades (random walk)"),
             (1.1, ORANGE, "φ = 1.1: old shocks grow (explosive)")]
    for i, (phi, col, title) in enumerate(cases):
        top = 36 + i * 96
        s.text(16, top - 8, title, size=13, weight="700", fill=FG)
        ax = Axes(52, top, 376, 58, (-0.6, 12.6), (0, 3.3))
        frame(s, ax, yticks=(0, 1, 3), xticks=(0, 4, 8, 12) if i == 2 else ())
        bars(s, ax, range(13), [phi ** j for j in range(13)], color=col, width=0.6)
    s.text(240, 326, "j = how many steps ago the shock happened", size=12, anchor="middle", fill=MUTED)
    save(s, "unroll_weights")


def mean_wobble():
    """Sample means of n = 100: i.i.d. noise vs AR(1) phi = 2/3, both with variance 1."""
    rng = np.random.default_rng(99)
    M, n, phi = 3000, 100, 2 / 3
    iid = rng.standard_normal((M, n)).mean(axis=1)
    sd_e = math.sqrt(1 - phi ** 2)                     # so that gamma_0 = 1
    y = np.zeros((M, n + 100))
    e = rng.standard_normal((M, n + 100)) * sd_e
    for t in range(1, n + 100):
        y[:, t] = phi * y[:, t - 1] + e[:, t]
    ar = y[:, 100:].mean(axis=1)
    rho = phi ** np.arange(1, n)
    exact = (1 + 2 * np.sum((1 - np.arange(1, n) / n) * rho)) / n
    print("mean_wobble: sd iid %.3f (theory 0.1), sd AR %.3f (theory %.3f), n_eff %.1f" % (iid.std(), ar.std(), math.sqrt(exact), 1 / exact))
    s = Svg(W, 300, "How much the sample mean wobbles",
            "Histograms of 3000 sample means, each from n = 100 values with variance 1. Independent values give sample means with "
            f"standard deviation about 0.1. AR(1) values with phi = 2/3 give standard deviation about {ar.std():.2f}: "
            f"the 100 dependent values are worth only about {1 / exact:.0f} independent ones.")
    bins = np.linspace(-0.8, 0.8, 41)
    ymax = np.histogram(iid, bins=bins)[0].max() * 1.05
    for i, (data, col, title) in enumerate(((iid, BLUE, "independent values: sd(ȳ) ≈ " + num(iid.std(), 2)),
                                            (ar, ORANGE, "AR(1), φ = 2/3: sd(ȳ) ≈ " + num(ar.std(), 2)))):
        top = 40 + i * 118
        counts, edges = np.histogram(data, bins=bins)
        ax = Axes(L, top, R - L, 80, (-0.8, 0.8), (0, ymax))
        s.text(16, top - 10, title, size=13, weight="700", fill=col)
        for c, a, b in zip(counts, edges[:-1], edges[1:]):
            if c:
                s.rect(ax.X(a) + 0.5, ax.Y(c), ax.X(b) - ax.X(a) - 1, ax.Y(0) - ax.Y(c), col)
        frame(s, ax, yticks=(), xticks=(-0.6, -0.3, 0, 0.3, 0.6) if i == 1 else (), zero=False)
        s.line(ax.X(0), top, ax.X(0), top + 80, stroke=FG, w=1, dash="4 4")
    caption(s, 16, 280, ["Each bar counts sample means. Same n = 100, same variance 1, but the",
                         f"dependent series' mean is {ar.std() / iid.std():.1f} times as variable: n_eff ≈ {1 / exact:.0f}."], size=12)
    save(s, "mean_wobble")


if __name__ == "__main__":
    future_news_timeline()
    ma2_shock_lists()
    ar_paths_acf()
    unroll_weights()
    mean_wobble()
