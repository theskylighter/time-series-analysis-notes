"""Figures for Chapter 7 (identify, estimate, check).

Run:  python3 tools/visuals/build_ch7.py
"""
import math, os
import numpy as np
from svglib import Svg, Axes, BLUE, ORANGE, GREEN, RED, FG, MUTED, GRID, LIGHTBLUE, LIGHTORANGE, num
from procplot import frame, series, bars, scatter, caption, PURPLE

OUT = os.path.join(os.path.dirname(__file__), "..", "..", "content", "diagrams")
W = 440


def save(svg, name):
    svg.save(os.path.join(OUT, name + ".svg"))
    print("wrote", name)


def fit_ar_ols(y, p, pmax):
    """Conditional least squares AR(p) on a common sample (start at pmax) so criteria compare the same data."""
    n = len(y)
    Y = y[pmax:]
    if p == 0:
        res = Y - Y.mean()
    else:
        X = np.column_stack([y[pmax - k:n - k] for k in range(1, p + 1)] + [np.ones(n - pmax)])
        beta, *_ = np.linalg.lstsq(X, Y, rcond=None)
        res = Y - X @ beta
    return float((res ** 2).mean()), len(Y)


def ic_tradeoff():
    rng = np.random.default_rng(77)
    n0, pmax = 200, 8
    e = rng.standard_normal(n0 + 300)
    y = np.zeros(n0 + 300)
    for t in range(2, n0 + 300):
        y[t] = 0.6 * y[t - 1] - 0.3 * y[t - 2] + e[t]
    y = y[300:]
    rows = []
    for p in range(pmax + 1):
        s2, n = fit_ar_ols(y, p, pmax)
        fit = n * math.log(s2)
        rows.append((p, s2, fit, fit + 2 * p, fit + p * math.log(n)))
    for r in rows:
        print("p=%d s2=%.3f fit=%.2f aic=%.2f bic=%.2f" % r)
    pa = min(rows, key=lambda r: r[3])[0]
    pb = min(rows, key=lambda r: r[4])[0]
    lo = min(r[2] for r in rows) - 5
    hi = max(r[4] for r in rows[1:]) + 8
    s = Svg(W, 336, "Fit improves, the fee grows: AIC and BIC",
            f"Data: 192 values from an AR(2). For AR(p) fits with p = 0 to 8, the fit term n ln sigma-hat squared keeps falling, "
            f"but slowly after p = 2. Adding the fee per parameter gives AIC (2 per parameter) and BIC (ln n per parameter), "
            f"both lowest at p = {pa} and p = {pb}.")
    s.text(16, 22, "AR(p) fits to data from an AR(2), n = 192", size=14, weight="700")
    ax = Axes(52, 40, 376, 220, (0.6, 8.4), (0, 50))
    frame(s, ax, yticks=(0, 10, 20, 30, 40, 50), xticks=range(1, 9), zero=False)
    for idx, col, lab in ((2, MUTED, "fit: n ln σ̂²"), (3, BLUE, "AIC"), (4, ORANGE, "BIC")):
        pts = [(r[0], r[idx]) for r in rows[1:]]
        series(s, ax, [p for p, _ in pts], [v for _, v in pts], color=col, w=2, dots=3)
    for p, col in ((pa, BLUE), (pb, ORANGE)):
        s.circle(ax.X(p), ax.Y(rows[p][3] if col == BLUE else rows[p][4]), 7, "none", stroke=col, sw=2.2)
    s.text(ax.X(8.3), ax.Y(rows[8][2]) + 16, "fit", size=12, anchor="end", fill=MUTED, weight="600")
    s.text(ax.X(8.3), ax.Y(rows[8][3]) - 6, "AIC", size=12, anchor="end", fill=BLUE, weight="600")
    s.text(ax.X(8.3), ax.Y(rows[8][4]) - 6, "BIC", size=12, anchor="end", fill=ORANGE, weight="600")
    s.text(240, 292, "p = number of AR parameters (p = 0 is off the scale, at 84.8)", size=12, anchor="middle", fill=MUTED)
    caption(s, 16, 314, [f"Circles mark the minimum: AIC picks p = {pa}, BIC picks p = {pb}. Past p = 2 the fit",
                         "barely improves, so each extra parameter's fee outweighs its gain."], size=12)
    save(s, "ic_tradeoff")


def ls_curve():
    x = np.array([2, 3, 1, -1, -3, -2, 1, -1], float)
    phis = np.linspace(-0.4, 1.2, 161)
    S = [float(((x[1:] - f * x[:-1]) ** 2).sum()) for f in phis]
    best = 14 / 29
    Smin = float(((x[1:] - best * x[:-1]) ** 2).sum())
    sv = Svg(W, 290, "Least squares: the sum of squares as a function of phi",
             "For the 8-point example x = 2, 3, 1, -1, -3, -2, 1, -1, the conditional sum of squares S(phi) = sum of (x_t - phi x_(t-1)) "
             "squared is a parabola in phi with its lowest point at phi = 14/29 = 0.483, where S = 19.24.")
    sv.text(16, 22, "S(φ) = Σ (x_{t} − φx_{t−1})² for the 8-point example", size=14, weight="700")
    ax = Axes(52, 40, 376, 190, (-0.4, 1.2), (15, 60))
    frame(sv, ax, yticks=(20, 30, 40, 50, 60), xticks=(-0.4, 0, 0.4, 0.8, 1.2), zero=False)
    series(sv, ax, phis, S, color=BLUE, w=2.2)
    sv.line(ax.X(best), ax.Y(15), ax.X(best), ax.Y(Smin), stroke=ORANGE, w=1.4, dash="4 4")
    sv.circle(ax.X(best), ax.Y(Smin), 5, ORANGE)
    sv.text(ax.X(best), ax.Y(Smin) - 14, f"minimum: φ = 14/29 = 0.483, S = {Smin:.2f}", size=12, anchor="middle", fill=ORANGE, weight="600")
    sv.text(240, 262, "φ", size=13, anchor="middle", fill=MUTED)
    caption(sv, 16, 282, ["Setting dS/dφ = 0 finds the bottom of this parabola."], size=12)
    save(sv, "ls_curve")


def arch_residuals():
    rng = np.random.default_rng(1987)
    T, burn = 400, 200
    z = rng.standard_normal(T + burn)
    e = np.zeros(T + burn)
    for t in range(1, T + burn):
        e[t] = math.sqrt(0.2 + 0.6 * e[t - 1] ** 2) * z[t]
    e = e[burn:]
    def acf(v, K=10):
        d = v - v.mean(); c0 = (d * d).sum()
        return [float((d[:-k] * d[k:]).sum() / c0) for k in range(1, K + 1)]
    r1, r2 = acf(e), acf(e ** 2)
    band = 1.96 / math.sqrt(T)
    print("arch acf e", [round(v, 2) for v in r1[:4]], "acf e^2", [round(v, 2) for v in r2[:4]])
    sv = Svg(W, 410, "ARCH(1): clean residuals, correlated squares",
             "Top: 400 values of an ARCH(1) series with alpha0 = 0.2 and alpha1 = 0.6: calm stretches and bursts of big moves. "
             "Bottom left: the ACF of the values, all inside the band. Bottom right: the ACF of the squared values, clearly positive.")
    sv.text(16, 22, "e_{t} = σ_{t}z_{t}, σ²_{t} = 0.2 + 0.6e²_{t−1}: big moves cluster", size=13, weight="700")
    lim = math.ceil(np.abs(e).max())
    ax = Axes(52, 36, 376, 130, (0, T - 1), (-lim, lim))
    frame(sv, ax, yticks=(-lim, 0, lim), xticks=(0, 200, 399), xlabels=("1", "200", "400"), tick=11)
    series(sv, ax, range(T), e, color=BLUE, w=0.9)
    for i, (title, r, col) in enumerate((("ACF of e_{t}: nothing", r1, BLUE), ("ACF of e²_{t}: clearly positive", r2, ORANGE))):
        x0 = 40 + i * 205
        sv.text(x0, 222, title, size=13, weight="700", fill=col)
        a2 = Axes(x0 + 12, 236, 170, 110, (0.3, 10.7), (-0.3, 0.6))
        frame(sv, a2, yticks=(-0.2, 0, 0.2, 0.4, 0.6), xticks=(1, 5, 10), tick=11)
        for b in (band, -band):
            sv.line(a2.x0, a2.Y(b), a2.x0 + a2.w, a2.Y(b), stroke=FG, w=1, dash="4 4")
        bars(sv, a2, range(1, 11), r, color=col, width=0.55)
    caption(sv, 16, 392, ["Values unpredictable, sizes predictable: also check the ACF of squares."], size=12)
    save(sv, "arch_residuals")


if __name__ == "__main__":
    ic_tradeoff()
    ls_curve()
    arch_residuals()
