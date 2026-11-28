"""Path + ACF diagrams for every Chapter 4 process (MA, AR, random walk, AR(2) root types, ARMA).

Run:  python3 tools/visuals/build_ch4.py
Each panel: a simulated path (fixed seed) and the exact theoretical ACF for lags 1..10.
"""
import math, os
import numpy as np
from svglib import Svg, Axes, BLUE, ORANGE, GREEN, RED, FG, MUTED, GRID, LIGHTBLUE, LIGHTORANGE, num
from procplot import frame, series, band, scatter, bars, caption, PURPLE

OUT = os.path.join(os.path.dirname(__file__), "..", "..", "content", "diagrams")
W = 440


def save(svg, name):
    svg.save(os.path.join(OUT, name + ".svg"))
    print("wrote", name)


def simulate_arma(phi, theta, T, rng, burn=300):
    p, q = len(phi), len(theta)
    e = rng.standard_normal(T + burn)
    y = np.zeros(T + burn)
    for t in range(T + burn):
        ar = sum(phi[i] * y[t - 1 - i] for i in range(p) if t - 1 - i >= 0)
        ma = sum(theta[j] * e[t - 1 - j] for j in range(q) if t - 1 - j >= 0)
        y[t] = ar + e[t] + ma
    return y[burn:]


def acf_arma(phi, theta, lags=10, n=4000):
    """Exact ACF via psi-weights (truncated at n terms, ample for |roots| > 1)."""
    psi = np.zeros(n)
    psi[0] = 1.0
    for j in range(1, n):
        v = theta[j - 1] if j - 1 < len(theta) else 0.0
        v += sum(phi[i] * psi[j - 1 - i] for i in range(len(phi)) if j - 1 - i >= 0)
        psi[j] = v
    g = [np.dot(psi[: n - k], psi[k:]) for k in range(lags + 1)]
    return [x / g[0] for x in g[1:]]


def paths_acf(name, title, desc, models, seed=42, T=120, foot=None):
    """models: list of (label, phi, theta, note). Rows of: path (left) + ACF bars (right)."""
    rng = np.random.default_rng(seed)
    rows = len(models)
    H = 44 + rows * 192 + (24 if foot else 0)
    s = Svg(W, H, title, desc)
    for i, (label, phi, theta, note) in enumerate(models):
        top = 44 + i * 192
        y = simulate_arma(phi, theta, T, rng)
        rho = acf_arma(phi, theta)
        print(name, label, [round(r, 3) for r in rho[:5]])
        s.text(16, top - 16, label, size=14, weight="700")
        lim = max(2, math.ceil(np.abs(y).max()))
        ax = Axes(40, top, 220, 110, (0, T - 1), (-lim, lim))
        frame(s, ax, yticks=(-lim, 0, lim), xticks=(0, T // 2, T - 1), xlabels=("1", str(T // 2), str(T)))
        series(s, ax, range(T), y, color=BLUE, w=1.1)
        ax2 = Axes(292, top, 136, 110, (0.3, 10.7), (-1, 1))
        frame(s, ax2, yticks=(-1, 0, 1), xticks=(1, 5, 10))
        bars(s, ax2, range(1, 11), rho, color=[BLUE if v >= 0 else ORANGE for v in rho], width=0.6)
        s.text(150, top + 142, "a sample path", size=12, anchor="middle", fill=MUTED)
        s.text(360, top + 142, "ACF: " + note, size=12, anchor="middle", fill=MUTED)
    if foot:
        caption(s, 16, H - 12, [foot], size=12)
    save(s, name)


def inversion_weights():
    s = Svg(W, 260, "Recovering the shock: weights for theta = 0.5 and theta = 2",
            "Writing e_t = Y_t - theta Y_(t-1) + theta squared Y_(t-2) - ..., the weights on past data are (-theta) to the power j. "
            "For theta = 0.5 they shrink: 1, -0.5, 0.25, -0.125. For theta = 2 they explode: 1, -2, 4, -8, 16.")
    for i, (th, col, title, lim) in enumerate(((0.5, BLUE, "θ = 0.5: weights shrink (invertible)", 1.2),
                                               (2.0, ORANGE, "θ = 2: weights explode (not invertible)", 70))):
        top = 40 + i * 110
        s.text(16, top - 10, title, size=13, weight="700", fill=col)
        ax = Axes(52, top, 376, 64, (-0.6, 6.6), (-lim, lim))
        w = [(-th) ** j for j in range(7)]
        frame(s, ax, yticks=(-lim, 0, lim), xticks=range(7) if i == 1 else ())
        bars(s, ax, range(7), w, color=[col] * 7, width=0.55, labels=[num(v, 3) for v in w], size=11)
    s.text(240, 252, "j: weight on Y_{t−j} when recovering e_{t}", size=12, anchor="middle", fill=MUTED)
    save(s, "inversion_weights")


def unit_root_path():
    rng = np.random.default_rng(23)
    T = 150
    e = rng.standard_normal(T + 2)
    y = np.zeros(T + 2)
    for t in range(2, T + 2):
        y[t] = 1.9 * y[t - 1] - 0.9 * y[t - 2] + e[t]
    y = y[2:]
    d = np.diff(y)
    s = Svg(W, 366, "A unit root: the series wanders, its difference does not",
            "Top: 150 values of Y_t = 1.9 Y_(t-1) - 0.9 Y_(t-2) + e_t, whose AR polynomial factors as (1 - B)(1 - 0.9B). "
            "It drifts far from zero with no level to return to. Bottom: its first difference, a stationary AR(1) with phi = 0.9, "
            "which keeps returning to zero.")
    for i, (title, data, col) in enumerate((("Y_{t} = 1.9Y_{t−1} − 0.9Y_{t−2} + e_{t}: (1 − B)(1 − 0.9B)Y_{t} = e_{t}", y, ORANGE),
                                            ("Its difference ∇Y_{t}: an AR(1) with φ = 0.9 (stationary)", d, BLUE))):
        top = 44 + i * 150
        s.text(16, top - 14, title, size=13, weight="700", fill=col)
        lo, hi = float(data.min()), float(data.max())
        lim_lo, lim_hi = math.floor(lo / 10) * 10, math.ceil(hi / 10) * 10
        if i == 1:
            lim_lo, lim_hi = -8, 8
        ax = Axes(52, top, 376, 100, (0, len(data) - 1), (lim_lo, lim_hi))
        frame(s, ax, yticks=(lim_lo, 0, lim_hi) if lim_lo < 0 < lim_hi else (lim_lo, lim_hi),
              xticks=(0, 75, len(data) - 1) if i == 1 else (), xlabels=("1", "75", "150") if i == 1 else None)
        series(s, ax, range(len(data)), data, color=col, w=1.2)
    caption(s, 16, 340, ["Plug in B = 1: 1 − 1.9 + 0.9 = 0, so (1 − B) is a factor.",
                         "Difference once and the unit root is gone."], size=12)
    save(s, "unit_root_path")


def q7_weights():
    """Midsem Q7 psi-weights (settle at 0.625) vs a stationary AR(1) phi = 0.3 (die out); and Q7 pi-weights (die out)."""
    psi = [1.0, 0.7]
    for j in range(2, 11):
        psi.append(1.2 * psi[-1] - 0.2 * psi[-2])
    pi = [1.0, -0.7, -0.15]
    for j in range(3, 11):
        pi.append(0.5 * pi[-1])
    ar = [0.3 ** j for j in range(11)]
    print("q7 psi", [round(x, 4) for x in psi[:6]], "pi", [round(x, 4) for x in pi[:5]])
    s = Svg(W, 380, "Midsem Q7: psi-weights that never die out",
            "Top: psi-weights of (1 - 0.2B)(1 - B)X_t = (1 - 0.5B)Z_t for j = 0 to 10: 1, 0.7, 0.64, 0.628, ... settling at 0.625, "
            "so every shock is permanent. Middle: a stationary AR(1) with phi = 0.3 for comparison, weights 0.3 to the j dying out. "
            "Bottom: the Q7 pi-weights 1, -0.7, -0.15, -0.075, ... which halve each step: the model is invertible.")
    rows = [("Q7 ψ_{j}: settle at 0.625 (unit root: shocks are permanent)", psi, ORANGE, (0, 1.1)),
            ("AR(1), φ = 0.3, ψ_{j} = 0.3^{j}: die out (stationary)", ar, BLUE, (0, 1.1)),
            ("Q7 π_{j}: shrink by half each step (invertible)", pi, PURPLE, (-1, 1.1))]
    for i, (title, w, col, lim) in enumerate(rows):
        top = 40 + i * 112
        s.text(16, top - 12, title, size=13, weight="700", fill=col)
        ax = Axes(52, top, 376, 66, (-0.6, 10.6), lim)
        frame(s, ax, yticks=(lim[0], 0.625, 1) if i == 0 else ((lim[0], 0, 1) if lim[0] < 0 else (0, 1)),
              ylabels=("0", "0.625", "1") if i == 0 else None, xticks=range(0, 11, 2) if i == 2 else ())
        if i == 0:
            s.line(ax.x0, ax.Y(0.625), ax.x0 + ax.w, ax.Y(0.625), stroke=FG, w=1.2, dash="5 4")
        bars(s, ax, range(11), w, color=[col] * 11, width=0.55)
    s.text(240, 372, "lag j", size=12, anchor="middle", fill=MUTED)
    save(s, "q7_weights")


if __name__ == "__main__":
    paths_acf("ma_paths_acf", "MA processes: a path and the ACF",
              "Three MA models. MA(1) with theta = 0.8: neighbours move together, ACF 0.488 at lag 1 then zero. "
              "MA(1) with theta = -0.8: the path zig-zags, ACF -0.488 at lag 1 then zero. MA(3) with theta = (0.5, 0.4, 0.3): "
              "ACF 0.547, 0.367, 0.2, then zero after lag 3.",
              [("MA(1): Y_{t} = e_{t} + 0.8e_{t−1}", [], [0.8], "cuts off after lag 1"),
               ("MA(1): Y_{t} = e_{t} − 0.8e_{t−1}", [], [-0.8], "negative, then 0"),
               ("MA(3): θ = (0.5, 0.4, 0.3)", [], [0.5, 0.4, 0.3], "cuts off after lag 3")],
              seed=4, foot="ACF bars are exact. Past lag q the bars are exactly 0.")
    inversion_weights()
    paths_acf("ar1_paths_acf", "AR(1) for three values of phi: a path and the ACF",
              "AR(1) with phi = 0.9: long slow excursions, ACF 0.9, 0.81, 0.729 decaying slowly. phi = 0.3: close to white noise, "
              "ACF 0.3, 0.09 dying fast. phi = -0.5: the path flips sign often, ACF -0.5, 0.25, -0.125 alternating.",
              [("AR(1): Y_{t} = 0.9Y_{t−1} + e_{t}", [0.9], [], "0.9^{k}: slow decay"),
               ("AR(1): Y_{t} = 0.3Y_{t−1} + e_{t}", [0.3], [], "0.3^{k}: fast decay"),
               ("AR(1): Y_{t} = −0.5Y_{t−1} + e_{t}", [-0.5], [], "(−0.5)^{k}: alternates")],
              seed=12, foot="The ACF never cuts off: every past shock is still inside Y_{t}, with weight φ^{j}.")
    unit_root_path()
    paths_acf("ar2_q10_paths_acf", "Midsem Q10: three AR(2) models, three ACF shapes",
              "(a) X_t = -1.6 X_(t-1) - 0.64 X_(t-2) + Z_t: a negative double root, the path zig-zags and the ACF flips sign every lag "
              "(-0.976, 0.921, -0.849). (b) phi = (0.4, 0.45): real roots, smooth positive slow decay (0.727, 0.741, 0.624). "
              "(c) phi = (1.2, -0.85): complex roots, a damped wave with period about 7.3 (0.649, -0.072, -0.637, -0.704).",
              [("(a) φ = (−1.6, −0.64): negative real root", [-1.6, -0.64], [], "flips sign every lag"),
               ("(b) φ = (0.4, 0.45): positive real root", [0.4, 0.45], [], "smooth, slow decay"),
               ("(c) φ = (1.2, −0.85): complex roots", [1.2, -0.85], [], "damped wave, P ≈ 7.3")],
              seed=10, foot="Same recipe for all three: ρ₁ = φ₁/(1 − φ₂), then ρ_{k} = φ₁ρ_{k−1} + φ₂ρ_{k−2}.")
    paths_acf("arma11_paths_acf", "ARMA(1,1) versus AR(1): a path and the ACF",
              "AR(1) with phi = 0.7 has ACF 0.7, 0.49, 0.343. ARMA(1,1) with phi = 0.7 and theta = 0.5 has ACF 0.831, 0.582, 0.407: "
              "the MA term raises the first lag, after which both shrink by the same factor 0.7.",
              [("AR(1): Y_{t} = 0.7Y_{t−1} + e_{t}", [0.7], [], "0.7, 0.49, 0.343, …"),
               ("ARMA(1,1): Y_{t} = 0.7Y_{t−1} + e_{t} + 0.5e_{t−1}", [0.7], [0.5], "0.831, then × 0.7")],
              seed=31, foot="From lag 2 on, both ACFs shrink by φ = 0.7 per lag. Only the start differs.")
    q7_weights()
