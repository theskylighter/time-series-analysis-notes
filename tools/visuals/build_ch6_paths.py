"""Process diagrams for Chapter 6 (differencing, unit roots, seasonality, SARIMA).

Run:  python3 tools/visuals/build_ch6_paths.py
(build_ch6_11.py holds the older Chapter 6-11 figures; this file adds the path diagrams.)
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


def stack(name, title, desc, panels, foot=None, ph=62, gap=96, x_label=None):
    """panels: list of (label, y, color, show_mean_line)."""
    H = 40 + len(panels) * gap + (30 if foot else 6)
    s = Svg(W, H, title, desc)
    for i, (label, y, col, mean) in enumerate(panels):
        top = 40 + i * gap
        s.text(16, top - 12, label, size=13, weight="700", fill=col)
        lo, hi = float(np.min(y)), float(np.max(y))
        pad = (hi - lo) * 0.1 + 1e-9
        ax = Axes(52, top, 376, ph, (0, len(y) - 1), (lo - pad, hi + pad))
        mid = (lo + hi) / 2
        frame(s, ax, yticks=(round(lo, 1), round(hi, 1)), xticks=(0, len(y) - 1) if i == len(panels) - 1 else (),
              xlabels=("1", str(len(y))) if i == len(panels) - 1 else None, zero=False, tick=11)
        if mean is not None:
            s.line(ax.x0, ax.Y(mean), ax.x0 + ax.w, ax.Y(mean), stroke=FG, w=1.1, dash="5 4")
        series(s, ax, range(len(y)), y, color=col, w=1.2)
    if foot:
        caption(s, 16, H - 12, [foot], size=12)
    save(s, name)


def differencing_demo():
    rng = np.random.default_rng(3)
    T = 100
    t = np.arange(T)
    e = rng.standard_normal(T)
    lin = 10 + 0.5 * t + e
    quad = 5 + 0.02 * t ** 2 + rng.standard_normal(T)
    d1 = np.diff(lin)
    q1 = np.diff(quad)
    q2 = np.diff(quad, 2)
    print("diff demo: mean dlin %.2f, mean d2quad %.3f (theory 0.04)" % (d1.mean(), q2.mean()))
    stack("differencing_demo", "Differencing removes polynomial trends",
          "Row 1: Y_t = 10 + 0.5t + e_t rises steadily. Row 2: its first difference hovers around the slope 0.5. "
          "Row 3: Y_t = 5 + 0.02 t squared + noise curves upward. Row 4: one difference still trends upward. "
          "Row 5: two differences hover around 2 times 0.02 = 0.04.",
          [("Y_{t} = 10 + 0.5t + e_{t}: linear trend", lin, BLUE, None),
           ("∇Y_{t}: flat, around the slope 0.5 (dashed)", d1, BLUE, 0.5),
           ("Y_{t} = 5 + 0.02t² + noise: quadratic trend", quad, ORANGE, None),
           ("∇Y_{t}: still trending (a line)", q1, ORANGE, None),
           ("∇²Y_{t}: flat, around 2! × 0.02 = 0.04 (dashed)", q2, ORANGE, 0.04)],
          foot="Degree k needs k differences. Each panel has its own vertical scale.")


def ts_vs_ds():
    rng = np.random.default_rng(5)
    T = 150
    t = np.arange(T)
    s_ar = np.zeros(T)
    e = rng.standard_normal(T)
    for i in range(1, T):
        s_ar[i] = 0.5 * s_ar[i - 1] + e[i]
    ts = 2 + 0.3 * t + s_ar
    ds = np.cumsum(0.3 + rng.standard_normal(T) * 1.0) + 2
    def detrend(y):
        b, a = np.polyfit(t, y, 1)
        return y - (a + b * t)
    stack("ts_vs_ds", "Trend-stationary versus difference-stationary",
          "Row 1: a trend-stationary series 2 + 0.3t + AR(1) noise stays close to its line. Row 2: a random walk with drift 0.3 "
          "wanders away from any line for long stretches. Row 3: de-trending the first leaves stationary noise. "
          "Row 4: de-trending the random walk leaves long slow swings that are not stationary. Row 5: differencing the random walk "
          "leaves white noise around 0.3.",
          [("Trend-stationary: 2 + 0.3t + AR(1) noise", ts, BLUE, None),
           ("Random walk with drift: Y_{t} = 0.3 + Y_{t−1} + e_{t}", ds, ORANGE, None),
           ("Trend-stationary, de-trended: stationary noise ✓", detrend(ts), BLUE, 0),
           ("Random walk, de-trended: still wanders ✗", detrend(ds), ORANGE, 0),
           ("Random walk, differenced: white noise around 0.3 ✓", np.diff(ds), ORANGE, 0.3)],
          foot="Match the cure to the cause: de-trend a fixed line, difference a random walk.")


def adf_idea():
    from procplot import scatter
    rng = np.random.default_rng(14)
    T = 300
    e = rng.standard_normal(T)
    ar = np.zeros(T)
    for i in range(1, T):
        ar[i] = 0.5 * ar[i - 1] + e[i]
    rw = np.cumsum(rng.standard_normal(T))
    s = Svg(W, 280, "The ADF idea: does yesterday's level pull today's change?",
            "Scatter of the change Y_t - Y_(t-1) against yesterday's level Y_(t-1), 300 points each. Stationary AR(1) with phi = 0.5: "
            "a clear downward slope near gamma = phi - 1 = -0.5 (high levels are followed by falls). Random walk: no slope, gamma near 0.")
    for i, (title, y, col) in enumerate((("AR(1), φ = 0.5", ar, BLUE), ("Random walk", rw, ORANGE))):
        x, d = y[:-1], np.diff(y)
        g, a = np.polyfit(x, d, 1)
        print(title, "gamma hat %.3f" % g)
        x0 = 36 + i * 210
        lim_x = max(abs(x.min()), abs(x.max())) * 1.05
        ax = Axes(x0, 40, 180, 170, (-lim_x if i == 0 else x.min() - 1, lim_x if i == 0 else x.max() + 1), (-4, 4))
        s.rect(x0, 40, 180, 170, "none", stroke=GRID)
        s.line(x0, ax.Y(0), x0 + 180, ax.Y(0), stroke=GRID)
        scatter(s, ax, x, d, color=col, r=1.8, opacity=0.5)
        xs = np.array(ax.xlim)
        s.line(ax.X(xs[0]), ax.Y(a + g * xs[0]), ax.X(xs[1]), ax.Y(a + g * xs[1]), stroke=FG, w=2)
        s.text(x0 + 90, 28, f"{title}: estimated γ = {num(g, 2)}", size=13, anchor="middle", weight="600", fill=col)
    s.text(16, 232, "Horizontal: yesterday's level Y_{t−1}. Vertical: today's change ∇Y_{t}.", size=12, fill=MUTED)
    s.text(16, 250, "Black line: least-squares fit. ADF tests whether its slope γ is zero.", size=12, fill=MUTED)
    save(s, "adf_idea")


def season_vs_cycle():
    rng = np.random.default_rng(21)
    T = 96
    t = np.arange(T)
    pattern = np.array([-3, -2, 0, 2, 4, 5, 4, 2, 0, -2, -4, -6], float)
    det = pattern[t % 12] + rng.normal(0, 0.8, T)
    srw = np.zeros(T)
    srw[:12] = pattern
    for i in range(12, T):
        srw[i] = srw[i - 12] + rng.normal(0, 1.0)
    e = rng.standard_normal(T + 200)
    cyc = np.zeros(T + 200)
    for i in range(2, T + 200):
        cyc[i] = 1.2 * cyc[i - 1] - 0.7 * cyc[i - 2] + e[i]
    cyc = cyc[200:]
    H = 40 + 3 * 112 + 30
    sv = Svg(W, H, "Seasonal patterns versus a cycle",
             "Row 1: deterministic monthly seasonality, the same 12-month shape every year plus noise; peaks fall on the same month. "
             "Row 2: a seasonal random walk, each month drifting slowly from year to year. Row 3: an AR(2) cycle with phi = (1.2, -0.7), "
             "whose peaks come about every 8 steps but at irregular times.")
    rows = [("Deterministic season (s = 12): peaks every 12, same month", det, BLUE, True),
            ("Seasonal random walk: S_{t} = S_{t−12} + v_{t}, shape drifts", srw, PURPLE, True),
            ("AR(2) cycle, φ = (1.2, −0.7): peaks every ~8, irregular", cyc, ORANGE, False)]
    for i, (label, y, col, grid12) in enumerate(rows):
        top = 40 + i * 112
        sv.text(16, top - 12, label, size=13, weight="700", fill=col)
        lim = math.ceil(np.abs(y).max())
        ax = Axes(52, top, 376, 72, (0, T - 1), (-lim, lim))
        if grid12:
            for k in range(0, T, 12):
                sv.line(ax.X(k + 5), ax.y0, ax.X(k + 5), ax.y0 + ax.h, stroke=GRID, w=1, dash="3 3")
        frame(sv, ax, yticks=(-lim, 0, lim), xticks=(0, 24, 48, 72, 95) if i == 2 else (),
              xlabels=("1", "25", "49", "73", "96") if i == 2 else None, tick=11)
        series(sv, ax, range(T), y, color=col, w=1.3)
    caption(sv, 16, H - 12, ["Dotted: month 6 of each year. Seasonal rows peak there; the cycle does not."], size=12)
    save(sv, "season_vs_cycle")


def airline_sim():
    rng = np.random.default_rng(1949)
    n, burn = 144, 26
    th, Th, sd = -0.4, -0.6, 0.035
    e = rng.normal(0, sd, n + burn)
    W = np.zeros(n + burn)
    for t in range(13, n + burn):
        W[t] = e[t] + th * e[t - 1] + Th * e[t - 12] + th * Th * e[t - 13]
    # integrate: Y_t = Y_{t-1} + Y_{t-12} - Y_{t-13} + W_t, start from a seasonal level with a rising trend
    pattern = 0.22 * np.sin(2 * np.pi * (np.arange(13) - 3) / 12)
    Y = np.zeros(n + burn)
    Y[:13] = 4.7 + 0.01 * np.arange(13) + pattern
    for t in range(13, n + burn):
        Y[t] = Y[t - 1] + Y[t - 12] - Y[t - 13] + W[t] + (0.01 if t % 12 == 0 else 0) * 0
    Y = Y[burn:] + 0.009 * np.arange(n)
    d1 = np.diff(Y)
    Wd = d1[12:] - d1[:-12]          # seasonal (lag-12) difference of the first difference
    print('airline W sd %.4f, lag1/12 acf' % Wd.std(), round(np.corrcoef(Wd[:-1], Wd[1:])[0, 1], 2), round(np.corrcoef(Wd[:-12], Wd[12:])[0, 1], 2))
    stack("airline_sim", "A simulated airline model",
          "Top: 12 years of a simulated log series from SARIMA(0,1,1)(0,1,1)_12 with theta = -0.4 and Theta = -0.6: a rising trend "
          "with a repeating, slowly changing yearly shape. Bottom: after one regular and one seasonal difference, a stationary MA(13)-type series.",
          [("log Y_{t}: trend + yearly pattern that slowly changes", Y, BLUE, None),
           ("W_{t} = ∇∇₁₂ log Y_{t}: stationary, ACF spikes only at 1, 11, 12, 13", Wd, ORANGE, 0)],
          foot="Horizontal: month. The model has only two parameters, θ and Θ.", ph=90, gap=128)


if __name__ == "__main__":
    differencing_demo()
    ts_vs_ds()
    adf_idea()
    season_vs_cycle()
    airline_sim()
