"""Figures for Chapter 0 (basics) and Chapter 1 (what is a time series).

Run:  python3 tools/visuals/build_ch0_1.py      (writes content/diagrams/*.svg, prints check numbers)
Seeds are fixed per figure; theory lines use exact formulas.
"""
import math, os
import numpy as np
from svglib import Svg, Axes, BLUE, ORANGE, GREEN, RED, FG, MUTED, GRID, LIGHTBLUE, LIGHTORANGE, num
from procplot import frame, series, band, scatter, bars, hist_side, caption, PURPLE, LIGHTGREEN

OUT = os.path.join(os.path.dirname(__file__), "..", "..", "content", "diagrams")
W, L, R = 440, 52, 428


def save(svg, name):
    svg.save(os.path.join(OUT, name + ".svg"))
    print("wrote", name)


def fulcrum(svg, x, y, label):
    svg.add(f'<path d="M{x:.1f},{y:.1f} L{x - 9:.1f},{y + 14:.1f} L{x + 9:.1f},{y + 14:.1f} Z" fill="{ORANGE}"/>')
    svg.text(x, y + 30, label, size=13, anchor="middle", fill=ORANGE, weight="600")


# ---------- 0.1 the balance point ----------
def die_balance():
    s = Svg(W, 430, "Expectation is the balance point",
            "Bar charts of a fair die (each face probability 1/6, balance point 3.5) and of a game that pays "
            "minus 2 with probability 0.8 and plus 10 with probability 0.2 (balance point 0.4).")
    s.text(16, 26, "Fair die: each face has probability 1/6", size=15, weight="700")
    ax = Axes(L, 44, R - L, 110, (0.3, 6.7), (0, 0.24))
    frame(s, ax, yticks=(0, 1 / 6), ylabels=("0", "1/6"), xticks=range(1, 7))
    bars(s, ax, range(1, 7), [1 / 6] * 6, color=BLUE, width=0.55)
    fulcrum(s, ax.X(3.5), ax.Y(0) + 22, "E(X) = 3.5")
    s.text(16, 232, "Game: lose 2 (prob 0.8) or win 10 (prob 0.2)", size=15, weight="700")
    ax2 = Axes(L, 250, R - L, 90, (-3.5, 11), (0, 0.9))
    frame(s, ax2, yticks=(0, 0.4, 0.8), xticks=(-2, 0, 2, 4, 6, 8, 10))
    bars(s, ax2, (-2, 10), (0.8, 0.2), color=(ORANGE, BLUE), width=0.7, labels=("0.8", "0.2"))
    fulcrum(s, ax2.X(0.4), ax2.Y(0) + 22, "E(X) = 0.4")
    caption(s, 16, 420, ["Put each probability as a weight at its value; E(X) is where the bar balances."], size=12)
    save(s, "die_balance")


# ---------- 0.2 same mean, different spread ----------
def spread_two_games():
    s = Svg(W, 270, "Same mean, different spread",
            "Game A pays 4, 5 or 6 and game B pays 1, 5 or 9, each with probability one third. Both have mean 5. "
            "Deviations from 5 are minus 1, 0, plus 1 for A and minus 4, 0, plus 4 for B, so the variances are 2/3 and 32/3.")
    ax = Axes(L, 30, R - L, 200, (0, 10), (0, 1))
    for v in range(0, 11):
        s.text(ax.X(v), 250, str(v), size=12, anchor="middle", fill=MUTED)
    s.line(ax.X(5), 30, ax.X(5), 232, stroke=FG, w=1.2, dash="5 4")
    s.text(ax.X(5) + 6, 44, "mean = 5", size=13, fill=FG)
    for row, (name, vals, col, var) in enumerate((("A", (4, 5, 6), BLUE, "Var = 2/3"),
                                                  ("B", (1, 5, 9), ORANGE, "Var = 32/3"))):
        y = 95 + row * 90
        s.text(16, y + 5, name, size=16, weight="700", fill=col)
        s.line(ax.X(0), y, ax.X(10), y, stroke=GRID, w=1)
        for v in vals:
            s.circle(ax.X(v), y, 7, col)
            d = v - 5
            if d:
                s.line(ax.X(5), y - 22, ax.X(v) - (4 if d > 0 else -4), y - 22, stroke=col, w=1.6,
                       marker="arrb" if col == BLUE else "arro")
                s.text((ax.X(5) + ax.X(v)) / 2, y - 28, ("+" if d > 0 else "−") + str(abs(d)), size=13,
                       anchor="middle", fill=col)
        s.text(ax.X(10), y + 28, var, size=14, anchor="end", fill=col, weight="600")
    save(s, "spread_two_games")


# ---------- 0.3 covariance quadrants ----------
HOURS = np.array([1, 2, 3, 4, 5.0])
MARKS = np.array([52, 55, 61, 60, 72.0])


def cov_quadrants():
    xb, yb = HOURS.mean(), MARKS.mean()
    prods = (HOURS - xb) * (MARKS - yb)
    print("cov data: means", xb, yb, "products", prods, "sum", prods.sum())
    s = Svg(W, 330, "Covariance: which quadrant is each point in?",
            "Five students: hours studied 1 to 5 and marks 52, 55, 61, 60, 72. Lines at the means 3 and 60 split the plane "
            "into four quadrants. Points top-right or bottom-left give positive products (16, 5, 24); points on a mean line give 0.")
    ax = Axes(L, 20, R - L, 250, (0, 6), (48, 76))
    X0, Y0 = ax.X(xb), ax.Y(yb)
    s.rect(X0, ax.y0, ax.x0 + ax.w - X0, Y0 - ax.y0, LIGHTBLUE)
    s.rect(ax.x0, Y0, X0 - ax.x0, ax.y0 + ax.h - Y0, LIGHTBLUE)
    s.rect(ax.x0, ax.y0, X0 - ax.x0, Y0 - ax.y0, LIGHTORANGE)
    s.rect(X0, Y0, ax.x0 + ax.w - X0, ax.y0 + ax.h - Y0, LIGHTORANGE)
    frame(s, ax, yticks=(50, 55, 60, 65, 70, 75), xticks=range(0, 7), zero=False)
    s.line(X0, ax.y0, X0, ax.y0 + ax.h, stroke=FG, w=1.2, dash="5 4")
    s.line(ax.x0, Y0, ax.x0 + ax.w, Y0, stroke=FG, w=1.2, dash="5 4")
    s.text(ax.X(5.9), ax.y0 + 18, "+ × + = +", size=13, anchor="end", fill=BLUE, weight="600")
    s.text(ax.X(0.15), ax.y0 + ax.h - 8, "− × − = +", size=13, fill=BLUE, weight="600")
    s.text(ax.X(0.15), ax.y0 + 18, "− × + = −", size=13, fill=ORANGE, weight="600")
    s.text(ax.X(5.9), ax.y0 + ax.h - 8, "+ × − = −", size=13, anchor="end", fill=ORANGE, weight="600")
    s.text(X0 + 5, ax.y0 + ax.h - 26, "x̄ = 3", size=12, fill=FG)
    s.text(ax.x0 + 4, Y0 - 5, "ȳ = 60", size=12, fill=FG)
    for x, y, p in zip(HOURS, MARKS, prods):
        s.circle(ax.X(x), ax.Y(y), 5.5, FG)
        right = x != 2
        s.text(ax.X(x) + (8 if right else -8), ax.Y(y) - 7, f"({int(x)}, {int(y)}) → {num(p)}", size=12, fill=FG,
               anchor="start" if right else "end")
    caption(s, 16, 304, ["Horizontal: hours studied. Vertical: marks. Each label shows the product",
                         "(x − x̄)(y − ȳ). Products add to 45: positive, so they move together."], size=12)
    save(s, "cov_quadrants")


def corr_gallery():
    rng = np.random.default_rng(7)
    s = Svg(W, 300, "What different correlations look like",
            "Four clouds of 150 points with correlation about minus 0.8, 0, 0.5 and 0.95.")
    pw, ph = 170, 100
    spots = [(L, 30), (L + 200, 30), (L, 170), (L + 200, 170)]
    for (x0, y0), rho in zip(spots, (-0.8, 0.0, 0.5, 0.95)):
        a = rng.standard_normal(150); b = rng.standard_normal(150)
        y = rho * a + math.sqrt(1 - rho ** 2) * b
        r = np.corrcoef(a, y)[0, 1]
        ax = Axes(x0, y0, pw, ph, (-3.2, 3.2), (-3.2, 3.2))
        s.rect(x0, y0, pw, ph, "none", stroke=GRID)
        scatter(s, ax, a, y, color=BLUE if rho >= 0 else ORANGE, r=2.1, opacity=0.6)
        s.text(x0 + pw / 2, y0 - 8, f"ρ = {num(rho, 2)}  (sample r = {num(r, 2)})", size=13, anchor="middle", weight="600")
    caption(s, 16, 290, ["Close to ±1: points hug a line. 0: no straight-line pattern."], size=12)
    save(s, "corr_gallery")


# ---------- 0.4 white noise ----------
def white_noise_path():
    rng = np.random.default_rng(14)
    e = rng.standard_normal(100)
    r1 = np.corrcoef(e[:-1], e[1:])[0, 1]
    print("WN: mean %.3f var %.3f r1 %.3f outside %d" % (e.mean(), e.var(), r1, np.sum(np.abs(e) > 2)))
    s = Svg(W, 250, "White noise: no pattern to follow",
            "One hundred values of Gaussian white noise with variance 1. They jump around 0 with no trend and no memory; "
            "about 95 percent stay inside the dashed lines at plus and minus 2.")
    s.text(16, 24, "e_{t} ~ WN(0, 1): 100 values", size=15, weight="700")
    ax = Axes(L, 40, R - L, 160, (0, 99), (-3.3, 3.3))
    frame(s, ax, yticks=(-3, -2, -1, 0, 1, 2, 3), xticks=(0, 25, 50, 75, 99), xlabels=("1", "25", "50", "75", "100"))
    for b in (2, -2):
        s.line(ax.x0, ax.Y(b), ax.x0 + ax.w, ax.Y(b), stroke=FG, w=1.2, dash="5 4")
    series(s, ax, range(100), e, color=BLUE, w=1.3, dots=1.8)
    caption(s, 16, 236, [f"Dashed: ±2σ = ±2. Here {int(np.sum(np.abs(e) > 2))} of 100 values fall outside (about 5 expected)."], size=12)
    save(s, "white_noise_path")


def shocks_to_ma1():
    rng = np.random.default_rng(5)
    e = rng.standard_normal(31)
    y = e[1:] + 0.8 * e[:-1]
    t = np.arange(1, 31)
    s = Svg(W, 400, "Building Y_t = e_t + 0.8 e_(t-1) from shocks",
            "Top: thirty white-noise shocks as bars. Bottom: the series Y_t = e_t + 0.8 e_(t-1). Because neighbouring values "
            "share one shock, Y is smoother than the shocks: a high value tends to be followed by another high value.")
    s.text(16, 24, "The shocks e_{t} (white noise)", size=15, weight="700")
    ax = Axes(L, 38, R - L, 110, (0.3, 30.7), (-2.8, 2.8))
    frame(s, ax, yticks=(-2, 0, 2), xticks=(1, 10, 20, 30))
    bars(s, ax, t, e[1:], color=[BLUE if v >= 0 else ORANGE for v in e[1:]], width=0.6)
    s.text(16, 200, "Y_{t} = e_{t} + 0.8e_{t−1}", size=15, weight="700")
    ax2 = Axes(L, 214, R - L, 120, (0.3, 30.7), (-3.6, 3.6))
    frame(s, ax2, yticks=(-3, 0, 3), xticks=(1, 10, 20, 30))
    series(s, ax2, t, y, color=PURPLE, w=1.8, dots=2.5)
    caption(s, 16, 386, ["Y_{t} and Y_{t+1} both contain e_{t}, so neighbours move together."], size=12)
    save(s, "shocks_to_ma1")


def lag_scatter_pair():
    rng = np.random.default_rng(0)
    e = rng.standard_normal(401)
    y = e[1:] + 0.8 * e[:-1]
    wn = e[1:]
    s = Svg(W, 270, "Lag-1 scatter: white noise versus a moving average",
            "Each point plots a value against the previous value. White noise gives a round cloud (correlation near 0). "
            "Y_t = e_t + 0.8 e_(t-1) gives a tilted cloud, with theoretical correlation 0.8/1.64 = 0.488.")
    for i, (data, col, title, theo) in enumerate(((wn, BLUE, "White noise e_{t}", "theory ρ = 0"),
                                                  (y, PURPLE, "Y_{t} = e_{t} + 0.8e_{t−1}", "theory ρ = 0.488"))):
        x0 = 30 + i * 210
        ax = Axes(x0, 40, 180, 170, (-4, 4), (-4, 4))
        s.rect(x0, 40, 180, 170, "none", stroke=GRID)
        s.line(ax.X(0), 40, ax.X(0), 210, stroke=GRID); s.line(x0, ax.Y(0), x0 + 180, ax.Y(0), stroke=GRID)
        scatter(s, ax, data[:-1], data[1:], color=col, r=1.9, opacity=0.5)
        r = np.corrcoef(data[:-1], data[1:])[0, 1]
        print("lag scatter", title, "r = %.3f" % r)
        s.text(x0 + 90, 28, title, size=13, anchor="middle", weight="600")
        s.text(x0 + 90, 230, f"sample r = {num(r, 2)}, {theo}", size=12, anchor="middle", fill=MUTED)
    caption(s, 16, 258, ["Horizontal: previous value. Vertical: current value. 400 points each."], size=12)
    save(s, "lag_scatter_pair")


# ---------- 1.1 order matters ----------
def die_vs_stock():
    rng = np.random.default_rng(7)
    die = rng.integers(1, 7, 60).astype(float)
    price = 100 + np.cumsum(rng.normal(0.1, 1.2, 60))
    def r1(v):
        d = v - v.mean(); return (d[:-1] * d[1:]).sum() / (d * d).sum()
    print("r1 die %.3f price %.3f" % (r1(die), r1(price)))
    s = Svg(W, 390, "Die rolls versus a stock price",
            f"Top: 60 die rolls, which jump with no memory (lag-1 autocorrelation {r1(die):.2f}). Bottom: 60 days of a "
            f"stock-like price, where each day is close to the day before (lag-1 autocorrelation {r1(price):.2f}).")
    s.text(16, 24, f"60 die rolls: r₁ = {num(r1(die), 2)}", size=15, weight="700")
    ax = Axes(L, 38, R - L, 110, (0, 61), (0.5, 6.5))
    frame(s, ax, yticks=(1, 2, 3, 4, 5, 6), xticks=(1, 20, 40, 60), zero=False)
    series(s, ax, range(1, 61), die, color=BLUE, w=1.1, dots=2)
    s.text(16, 196, f"60 days of a stock price: r₁ = {num(r1(price), 2)}", size=15, weight="700")
    lo, hi = 2 * math.floor(price.min() / 2), 2 * math.ceil(price.max() / 2)
    ax2 = Axes(L, 210, R - L, 110, (0, 61), (lo, hi))
    frame(s, ax2, yticks=range(lo, hi + 1, 2), xticks=(1, 20, 40, 60), zero=False)
    series(s, ax2, range(1, 61), price, color=ORANGE, w=1.8, dots=1.8)
    caption(s, 16, 358, ["Shuffle the top series and it looks just the same.", "Shuffle the bottom one and the story is gone."], size=12)
    save(s, "die_vs_stock")


# ---------- 1.2 ensembles ----------
def ensemble_slices():
    rng = np.random.default_rng(2026)
    M, T = 4000, 50
    paths = np.concatenate([np.zeros((M, 1)), np.cumsum(rng.standard_normal((M, T)), axis=1)], axis=1)
    v10, v40 = paths[:, 10].var(), paths[:, 40].var()
    print("ensemble: var at 10 %.2f, at 40 %.2f, mean %.2f %.2f" % (v10, v40, paths[:, 10].mean(), paths[:, 40].mean()))
    s = Svg(W, 340, "Averages are taken across universes at a fixed time",
            "Thirty random-walk paths, each a different universe. At t = 10 and t = 40 the values of all 4000 simulated universes "
            "are collected into a sideways histogram. Both are centred at 0, but the one at t = 40 is wider: "
            f"sample variance {v10:.1f} at t = 10 versus {v40:.1f} at t = 40 (theory 10 and 40).")
    s.text(16, 24, "Random walk Y_{t} = e_{1} + … + e_{t}: 30 universes", size=15, weight="700")
    ax = Axes(L, 40, R - L - 40, 240, (0, 50), (-20, 20))
    frame(s, ax, yticks=(-20, -10, 0, 10, 20), xticks=(0, 10, 20, 30, 40, 50))
    for p in paths[1:30]:
        series(s, ax, range(T + 1), p, color=BLUE, w=0.9, opacity=0.35)
    series(s, ax, range(T + 1), paths[0], color=BLUE, w=2)
    for tt, v in ((10, v10), (40, v40)):
        s.line(ax.X(tt), ax.y0, ax.X(tt), ax.y0 + ax.h, stroke=ORANGE, w=1.6)
        hist_side(s, ax, tt, paths[:, tt], bins=np.arange(-21, 22, 1.5), scale=0.06)
        s.text(ax.X(tt) + 4, ax.y0 + 14, f"t = {tt}: Var ≈ {v:.0f}", size=12, fill=ORANGE, weight="600")
    caption(s, 16, 312, ["Orange: the values of all 4000 universes at that time, as a histogram.",
                         "Both are centred at 0 (mean 0) but the later one is wider: Var(Y_{t}) = t."], size=12)
    save(s, "ensemble_slices")


def coin_walk_tree():
    s = Svg(W, 330, "All 8 universes of a 3-day coin random walk",
            "A lattice: start at 0, each day step up 1 or down 1 with probability one half. After day 1 the walk is at minus 1 or 1 "
            "(4 universes each). After day 2: minus 2, 0, 2 with 2, 4, 2 universes. After day 3: minus 3, minus 1, 1, 3 with "
            "1, 3, 3, 1 universes. The variances are 1, 2 and 3.")
    ax = Axes(70, 30, 300, 230, (0, 3), (-3.4, 3.4))
    frame(s, ax, yticks=(-3, -2, -1, 0, 1, 2, 3), xticks=(0, 1, 2, 3), xlabels=("t = 0", "t = 1", "t = 2", "t = 3"), zero=False)
    from math import comb
    for t in range(3):
        for k in range(t + 1):
            y = 2 * k - t
            n_here = comb(t, k) * 2 ** (3 - t)            # universes passing through this node
            for dy in (1, -1):
                s.line(ax.X(t), ax.Y(y), ax.X(t + 1), ax.Y(y + dy), stroke=BLUE, w=0.8 + n_here * 0.45)
    for t in range(4):
        for k in range(t + 1):
            y = 2 * k - t
            n_here = comb(t, k) * 2 ** (3 - t)
            s.circle(ax.X(t), ax.Y(y), 11, "#ffffff", stroke=FG, sw=1.3)
            s.text(ax.X(t), ax.Y(y) + 4.5, num(y), size=12, anchor="middle", weight="600")
            if t > 0:
                s.text(ax.X(t) + 15, ax.Y(y) + 4.5, f"×{n_here}", size=12, fill=ORANGE)
    for t, v in ((1, "Var = 1"), (2, "Var = 2"), (3, "Var = 3")):
        s.text(ax.X(t), 300, v, size=13, anchor="middle", fill=FG, weight="600")
    caption(s, 16, 322, ["Circle: value of Y_{t}. Orange: how many of the 8 universes are there."], size=12)
    save(s, "coin_walk_tree")


def trend_noise_paths():
    rng = np.random.default_rng(8)
    T = 40
    t = np.arange(T + 1)
    s = Svg(W, 300, "Linear trend plus noise: only the mean moves",
            "Five universes of Y_t = 2 + 0.5t + e_t with noise variance 1. All paths wiggle around the dashed mean line "
            "2 + 0.5t with the same width at every time.")
    s.text(16, 24, "Y_{t} = 2 + 0.5t + e_{t}: 5 universes", size=15, weight="700")
    ax = Axes(L, 40, R - L, 210, (0, T), (-2, 26))
    frame(s, ax, yticks=(0, 5, 10, 15, 20, 25), xticks=(0, 10, 20, 30, 40))
    band(s, ax, t, 2 + 0.5 * t - 2, 2 + 0.5 * t + 2)
    for i in range(5):
        y = 2 + 0.5 * t + rng.standard_normal(T + 1)
        series(s, ax, t, y, color=BLUE, w=2 if i == 0 else 0.9, opacity=None if i == 0 else 0.45)
    series(s, ax, t, 2 + 0.5 * t, color=FG, w=1.6, dash="6 4")
    caption(s, 16, 280, ["Dashed: the mean μ_{t} = 2 + 0.5t. Shaded: μ_{t} ± 2σ, the same width everywhere."], size=12)
    save(s, "trend_noise_paths")


def cosine_phase_paths():
    rng = np.random.default_rng(2)
    U = rng.uniform(0, 2 * math.pi, 6)
    w = 2 * math.pi / 12
    tt = np.linspace(0, 36, 361)
    s = Svg(W, 300, "A cosine wave with a random starting point",
            "Six universes of Y_t = cos(2 pi t / 12 + U), each with its own random phase U. Every path is a perfect wave, "
            "but at any fixed time the six values are spread between minus 1 and 1, averaging to about 0.")
    s.text(16, 24, "Y_{t} = cos(2πt/12 + U): 6 universes", size=15, weight="700")
    ax = Axes(L, 40, R - L, 200, (0, 36), (-1.25, 1.25))
    frame(s, ax, yticks=(-1, -0.5, 0, 0.5, 1), xticks=(0, 6, 12, 18, 24, 30, 36))
    cols = [BLUE, ORANGE, GREEN, PURPLE, RED, "#0891b2"]
    s.line(ax.X(15), ax.y0, ax.X(15), ax.y0 + ax.h, stroke=FG, w=1.2, dash="4 4")
    for u, c in zip(U, cols):
        series(s, ax, tt, np.cos(w * tt + u), color=c, w=1.4, opacity=0.85)
        s.circle(ax.X(15), ax.Y(math.cos(w * 15 + u)), 4.2, c, stroke="#fff", sw=1.2)
    vals = np.cos(w * 15 + U)
    print("cosine at t=15:", vals.round(3), "mean %.3f" % vals.mean())
    s.text(ax.X(15) + 5, ax.y0 + 12, "t = 15", size=12, fill=FG)
    caption(s, 16, 272, ["Dots: the six values at t = 15. Over all possible U they average to 0",
                         "and have variance ½, whatever t you pick."], size=12)
    save(s, "cosine_phase_paths")


# ---------- 1.3 stationarity gallery ----------
def process_gallery():
    rng = np.random.default_rng(31)
    T = 100
    e = rng.standard_normal(T + 1)
    t = np.arange(1, T + 1)
    procs = [
        ("e_{t}: white noise", e[1:], True),
        ("3 + e_{t} − 0.5e_{t−1}", 3 + e[1:] - 0.5 * e[:-1], True),
        ("1 + 0.1t + e_{t}: trend", 1 + 0.1 * t + e[1:], False),
        ("e_{1} + … + e_{t}: random walk", np.cumsum(e[1:]), False),
        ("0.05t·e_{t}: growing spread", 0.05 * t * e[1:], False),
        ("(−1)^{t}e_{t}: sign flips", (-1.0) ** t * e[1:], True),
    ]
    verdicts = ["stationary", "stationary", "fails: mean = 1 + 0.1t", "fails: Var = tσ²", "fails: Var = 0.0025t²σ²", "stationary"]
    s = Svg(W, 500, "Six processes: which are stationary?",
            "Six simulated paths of 100 values built from the same shocks: white noise; 3 plus an MA(1); a linear trend plus noise; "
            "a random walk; noise whose spread grows with t; and white noise with alternating signs. The first two and the last "
            "are stationary; the trend, random walk and growing-spread series are not.")
    pw, ph = 170, 95
    for i, ((title, y, ok), verdict) in enumerate(zip(procs, verdicts)):
        x0 = 36 + (i % 2) * 210
        y0 = 46 + (i // 2) * 155
        lo, hi = float(y.min()), float(y.max())
        pad = (hi - lo) * 0.08
        ax = Axes(x0, y0, pw, ph, (1, T), (lo - pad, hi + pad))
        s.rect(x0, y0, pw, ph, "none", stroke=GRID)
        if ax.ylim[0] < 0 < ax.ylim[1]:
            s.line(x0, ax.Y(0), x0 + pw, ax.Y(0), stroke=GRID)
        series(s, ax, t, y, color=BLUE if ok else ORANGE, w=1.1)
        s.text(x0, y0 - 9, title, size=13, weight="600")
        s.text(x0, y0 + ph + 17, ("✓ " if ok else "✗ ") + verdict, size=12, fill=GREEN if ok else RED, weight="600")
    s.text(16, 20, "Each panel: 100 values, same shocks, own vertical scale", size=13, fill=MUTED)
    caption(s, 16, 492, ["Blue passes all three checks. Orange fails at least one."], size=12)
    save(s, "process_gallery")


def odd_even_densities():
    s = Svg(W, 280, "Same mean and variance, different shape",
            "The standard normal density and the density of Exp(1) minus 1. Both have mean 0 and variance 1, but the normal "
            "is symmetric while the shifted exponential is skewed with a long right tail.")
    ax = Axes(L, 30, R - L, 180, (-3.5, 4.5), (0, 1.05))
    frame(s, ax, yticks=(0, 0.5, 1), xticks=(-3, -2, -1, 0, 1, 2, 3, 4), zero=False)
    x = np.linspace(-3.5, 4.5, 400)
    series(s, ax, x, np.exp(-x ** 2 / 2) / math.sqrt(2 * math.pi), color=BLUE, w=2.2)
    xe = np.linspace(-1, 4.5, 300)
    series(s, ax, xe, np.exp(-(xe + 1)), color=ORANGE, w=2.2)
    s.line(ax.X(-1), ax.Y(0), ax.X(-1), ax.Y(1), stroke=ORANGE, w=2.2)
    s.text(ax.X(-3.3), ax.Y(0.48), "odd t: N(0, 1)", size=13, fill=BLUE, weight="600")
    s.text(ax.X(-0.8), ax.Y(0.93), "even t: Exp(1) − 1", size=13, fill=ORANGE, weight="600")
    caption(s, 16, 254, ["Both: mean 0, variance 1 (weak stationarity is happy).",
                         "Different shapes, so the joint distribution changes with t (not strict)."], size=12)
    save(s, "odd_even_densities")


if __name__ == "__main__":
    for f in (die_balance, spread_two_games, cov_quadrants, corr_gallery, white_noise_path, shocks_to_ma1,
              lag_scatter_pair, die_vs_stock, ensemble_slices, coin_walk_tree, trend_noise_paths, cosine_phase_paths,
              process_gallery, odd_even_densities):
        f()
