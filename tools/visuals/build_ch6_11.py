"""Chapter 6-11 figures."""
import math, numpy as np
from scipy.special import gammaln
from svglib import *

D = "/home/shivam/Projects/tsa-study-site/content/diagrams/"

def bar_axes(s, ax, ticks, fmt=lambda t: num(t, 2), size=13):
    for t in ticks:
        s.line(ax.x0, ax.Y(t), ax.x0 + ax.w, ax.Y(t), stroke=GRID, w=1)
        s.text(ax.x0 - 6, ax.Y(t) + 4.5, fmt(t), size=size, anchor="end", fill=MUTED)

# ------------------------------------------------------------ Box-Jenkins loop (07_1 / 07_3)
s = Svg(440, 520, "Box-Jenkins loop",
        "Flowchart: plot and transform, make stationary, identify, estimate, diagnose; if the residuals are not white noise "
        "go back to identify, otherwise forecast.")
BX, BW, BH = 80, 340, 50
steps = [("1. Plot and transform", "log if the spread grows with the level"),
         ("2. Make it stationary", "difference: choose d and D (ADF, KPSS)"),
         ("3. Identify", "ACF/PACF cut-offs; compare AIC, BIC"),
         ("4. Estimate", "Yule–Walker, least squares, MLE"),
         ("5. Diagnose the residuals", "residual ACF, Ljung–Box Q, normality")]
ys = []
y = 16
for i, (t, sub) in enumerate(steps):
    fill = LIGHTBLUE if i in (2, 3, 4) else "#f4f4f5"
    s.rect(BX, y, BW, BH, fill, BLUE if i in (2, 3, 4) else MUTED, rx=8, sw=1.5)
    s.text(BX + 14, y + 21, t, size=15, weight=700)
    s.text(BX + 14, y + 40, sub, size=13, fill=MUTED)
    ys.append(y)
    y += BH + 26
# decision
dy = y
s.rect(BX + 40, dy, BW - 80, 40, "#fff7ed", ORANGE, rx=20, sw=1.8)
s.text(BX + BW / 2, dy + 25, "Residuals white noise?", size=15, anchor="middle", weight=700)
for a, b in zip(ys[:-1], ys[1:]):
    s.line(BX + BW / 2, a + BH, BX + BW / 2, b - 2, w=1.6, marker="arr")
s.line(BX + BW / 2, ys[-1] + BH, BX + BW / 2, dy - 2, w=1.6, marker="arr")
fy = dy + 40 + 36
s.line(BX + BW / 2, dy + 40, BX + BW / 2, fy - 2, w=1.6, marker="arr")
s.text(BX + BW / 2 + 8, dy + 62, "yes", size=14, weight=700, fill=GREEN)
s.rect(BX, fy, BW, BH, "#ecfdf3", GREEN, rx=8, sw=1.5)
s.text(BX + 14, fy + 21, "6. Forecast", size=15, weight=700)
s.text(BX + 14, fy + 40, "ŷ_{n}(l) with ±1.96 sd intervals", size=13, fill=MUTED)
# loop back: decision left -> x=34 -> up to Identify mid -> right into box
ly = ys[2] + BH / 2
s.path(f"M{BX + 40},{dy + 20} L18,{dy + 20} L18,{ly} L{BX - 2},{ly}", stroke=ORANGE, w=2, marker="arro")
for k, w in enumerate(("no:", "try", "other", "p, q")):
    s.text(26, (dy + 20 + ly) / 2 - 8 + 17 * k, w, size=13, weight=700 if k == 0 else None, fill=ORANGE)
s.h = fy + BH + 14
s.head = s.head.replace('viewBox="0 0 440 520"', f'viewBox="0 0 440 {s.h:.0f}"')
s.save(D + "box_jenkins_loop.svg")

# ------------------------------------------------------------ Spurious vs cointegration (11_1)
T = 100
rng = np.random.default_rng(5)
xw = np.cumsum(rng.standard_normal(T)); yw = np.cumsum(rng.standard_normal(T))
X = np.c_[np.ones(T), xw]; b = np.linalg.lstsq(X, yw, rcond=None)[0]; u = yw - X @ b
se = math.sqrt(u @ u / (T - 2) * np.linalg.inv(X.T @ X)[1, 1]); tstat = b[1] / se
R2 = 1 - u @ u / ((yw - yw.mean()) @ (yw - yw.mean()))
dw = np.sum(np.diff(u) ** 2) / (u @ u)
print(f"spurious pair seed 5: slope {b[1]:.3f} t {tstat:.2f} R2 {R2:.3f} DW {dw:.3f}")
rng = np.random.default_rng(8)
I = np.cumsum(rng.standard_normal(T)); v = rng.standard_normal(T); uu = rng.standard_normal(T)
xc = 0.6 * I + v; yc = I + uu; gap = yc - xc / 0.6
print(f"coint gap sd {gap.std():.3f} (theory {math.sqrt(1 + 1 / 0.36):.3f}); share outside 2sd {np.mean(np.abs(gap) > 2 * math.sqrt(3.78)):.2f}")
s = Svg(440, 700, "Spurious regression vs cointegration",
        "Top: two independent random walks that look related; OLS reports a large t statistic. Middle: two series sharing a "
        "common random-walk trend move together. Bottom: their combination y - x/0.6 is stationary noise.")
def panel(top, h, series, cols, ylim, title, subtitle, ticks):
    s.text(14, top - 30, title, size=16, weight=700)
    s.text(14, top - 11, subtitle, size=13, fill=MUTED)
    ax = Axes(48, top, 380, h, (0, T - 1), ylim)
    for t in ticks:
        s.line(ax.x0, ax.Y(t), ax.x0 + ax.w, ax.Y(t), stroke=GRID, w=1)
        s.text(ax.x0 - 6, ax.Y(t) + 4.5, num(t), size=13, anchor="end", fill=MUTED)
    for ser, col in zip(series, cols):
        s.polyline([(ax.X(i), ax.Y(val)) for i, val in enumerate(ser)], stroke=col, w=2)
    return ax
lo, hi = min(xw.min(), yw.min()), max(xw.max(), yw.max())
print("spurious range", lo, hi)
ax = panel(66, 140, [xw, yw], [BLUE, ORANGE], (math.floor(lo / 10) * 10, math.ceil(hi / 10) * 10),
           "Independent random walks: no link at all",
           f"OLS of y on x: t = {num(tstat, 1)}, R² = {R2:.2f}, DW = {dw:.2f}  (R² > DW: suspect)",
           range(int(math.floor(lo / 10) * 10), int(math.ceil(hi / 10) * 10) + 1, 10))
s.text(14, 232, "Across 2000 simulated pairs, |t| > 1.96 in 49% (T = 20),", size=13, fill=MUTED)
s.text(14, 250, "77% (T = 100) and 89% (T = 500). More data, more nonsense.", size=13, fill=MUTED)
lo2, hi2 = min(yc.min(), (xc / 0.6).min()), max(yc.max(), (xc / 0.6).max())
print("coint range", lo2, hi2)
ax2 = panel(316, 140, [xc / 0.6, yc], [BLUE, ORANGE], (math.floor(lo2 / 5) * 5, math.ceil(hi2 / 5) * 5),
            "Cointegrated: a shared trend I_{t} (the leash)",
            "x = 0.6I + v (drawn as x/0.6, blue) and y = I + u (orange)",
            range(int(math.floor(lo2 / 5) * 5), int(math.ceil(hi2 / 5) * 5) + 1, 5))
B2 = 2 * math.sqrt(1 + 1 / 0.36)
ax3 = panel(516, 110, [gap], [GREEN], (-6, 6), "The distance y − x/0.6 = u − v/0.6: stationary",
            f"variance 1 + 1/0.36 = 3.78; dashed ±2 sd = ±{B2:.2f}", (-5, 0, 5))
for bb in (B2, -B2):
    s.line(ax3.x0, ax3.Y(bb), ax3.x0 + ax3.w, ax3.Y(bb), stroke=FG, w=1.3, dash="5 4")
s.text(428, 516 + 110 + 20, "t (100 periods, seeds 5 and 8)", size=13, anchor="end", fill=MUTED)
s.h = 516 + 110 + 32
s.head = s.head.replace('viewBox="0 0 440 700"', f'viewBox="0 0 440 {s.h}"')
s.save(D + "spurious_vs_cointegration.svg")

# ------------------------------------------------------------ ES weights (08_3)
J = list(range(10))
w3 = [0.3 * 0.7 ** j for j in J]; w1 = [0.1 * 0.9 ** j for j in J]
print("ES 0.3", np.round(w3, 3), sum(w3[:6]), "0.1", np.round(w1, 3), sum(w1[:6]))
s = Svg(440, 300, "Exponential smoothing weights",
        "Weight on the value j periods old: alpha 0.3 gives 0.300, 0.210, 0.147 and fades fast; alpha 0.1 gives 0.100, 0.090, 0.081 and fades slowly.")
s.rect(14, 14, 14, 14, BLUE); s.text(34, 26, "α = 0.3 (short memory)", size=14)
s.rect(240, 14, 14, 14, ORANGE); s.text(260, 26, "α = 0.1 (long memory)", size=14)
ax = Axes(52, 52, 374, 170, (0, 1), (0, 0.32))
bar_axes(s, ax, (0, 0.1, 0.2, 0.3), fmt=lambda t: f"{t:.1f}")
step = ax.w / len(J)
for j in J:
    cx = ax.x0 + step * (j + 0.5)
    for off, val, col in ((-8, w3[j], BLUE), (8, w1[j], ORANGE)):
        s.rect(cx + off - 7, ax.Y(val), 14, ax.Y(0) - ax.Y(val), col)
    if j < 4:
        s.text(cx - 8, ax.Y(w3[j]) - 5, f"{w3[j]:.3f}"[1:], size=11, anchor="middle")
    s.text(cx, ax.y0 + ax.h + 17, str(j), size=13, anchor="middle", fill=MUTED)
s.text(ax.x0 + ax.w, ax.y0 + ax.h + 36, "j = age of the observation", size=13, anchor="end", fill=MUTED)
s.text(14, 288, f"Weight α(1 − α)^{{j}} .  Newest 6 values: {sum(w3[:6]):.0%} (α = 0.3) vs {sum(w1[:6]):.0%} (α = 0.1).", size=13, fill=MUTED)
s.save(D + "es_weights.svg")

# ------------------------------------------------------------ Short vs long memory (09_1)
K = np.arange(1, 101)
d = 0.4
fi = np.exp(gammaln(K + d) + gammaln(1 - d) - gammaln(K - d + 1) - gammaln(d))
ar = (2 / 3) ** K
print("FI at 10,20,50,100", np.round(fi[[9, 19, 49, 99]], 3), "AR", ar[[9, 19, 49, 99]])
s = Svg(440, 330, "Short memory vs long memory",
        "ACF for lags 1 to 100. AR(1) with phi 2/3 falls to almost zero by lag 10; fractionally integrated noise with d 0.4 is still 0.267 at lag 100.")
ax = Axes(52, 56, 370, 200, (1, 100), (0, 0.7))
bar_axes(s, ax, (0, 0.2, 0.4, 0.6), fmt=lambda t: f"{t:.1f}")
for k in (1, 25, 50, 75, 100):
    s.text(ax.X(k), ax.y0 + ax.h + 17, str(k), size=13, anchor="middle", fill=MUTED)
s.polyline([(ax.X(k), ax.Y(v)) for k, v in zip(K, ar)], stroke=BLUE, w=2.4)
s.polyline([(ax.X(k), ax.Y(v)) for k, v in zip(K, fi)], stroke=ORANGE, w=2.4)
for k, va, vf in ((10, ar[9], fi[9]), (50, ar[49], fi[49]), (100, ar[99], fi[99])):
    s.circle(ax.X(k), ax.Y(vf), 4, ORANGE)
    s.text(ax.X(k), ax.Y(vf) - 9, f"{vf:.3f}", size=12, anchor="middle" if k < 100 else "end", weight=600)
s.circle(ax.X(10), ax.Y(ar[9]), 4, BLUE)
s.text(ax.X(10) + 6, ax.Y(ar[9]) - 7, "0.017", size=12, weight=600, fill=BLUE)
s.rect(14, 14, 14, 14, BLUE); s.text(34, 26, "AR(1), φ = 2/3: ρ_{k} = (2/3)^{k}", size=14)
s.rect(240, 14, 14, 14, ORANGE); s.text(260, 26, "FI(0.4): ρ_{k} ≈ 0.67k^{−0.2}", size=14)
s.text(ax.x0 + ax.w, ax.y0 + ax.h + 36, "lag k", size=13, anchor="end", fill=MUTED)
s.text(14, 318, "Same ρ_{1} = 0.667. AR(1) is gone by lag 10; FI(0.4) lingers.", size=13, fill=MUTED)
s.save(D + "short_vs_long_memory.svg")

# ------------------------------------------------------------ Fractional differencing weights (09_2)
pi = [1.0]
for j in range(1, 11): pi.append(pi[-1] * (j - 1 - d) / j)
print("pi d=0.4", np.round(pi, 4))
s = Svg(440, 320, "Fractional differencing weights",
        "Weights pi_j of (1 - B)^d for j = 0 to 10. d = 1 subtracts all of yesterday and nothing older; d = 0.4 subtracts 0.4 of yesterday, 0.12 of the day before, and a little of every older value.")
s.rect(14, 14, 14, 14, BLUE); s.text(34, 26, "d = 0.4: (1 − B)^{0.4}", size=14)
s.rect(240, 14, 14, 14, ORANGE); s.text(260, 26, "d = 1: 1 − B", size=14)
ax = Axes(52, 50, 374, 200, (0, 1), (-1.05, 1.05))
bar_axes(s, ax, (-1, -0.5, 0, 0.5, 1), fmt=lambda t: num(t, 1))
step = ax.w / 11
d1 = [1, -1] + [0] * 9
for j in range(11):
    cx = ax.x0 + step * (j + 0.5)
    for off, val, col in ((-7, pi[j], BLUE), (7, d1[j], ORANGE)):
        if val:
            s.rect(cx + off - 6, min(ax.Y(0), ax.Y(val)), 12, abs(ax.Y(val) - ax.Y(0)), col)
    s.text(cx, ax.y0 + ax.h + 17, str(j), size=13, anchor="middle", fill=MUTED)
for j, lab in ((1, "−0.4"), (2, "−0.12"), (3, "−0.064")):
    cx = ax.x0 + step * (j + 0.5)
    s.text(cx - 7 if j == 1 else cx, ax.Y(pi[j]) + 16, lab, size=11, anchor="middle" if j > 1 else "end", weight=600, fill=BLUE)
s.line(ax.x0, ax.Y(0), ax.x0 + ax.w, ax.Y(0), stroke=MUTED, w=1.2)
s.text(ax.x0 + ax.w, ax.y0 + ax.h + 36, "j (lag)", size=13, anchor="end", fill=MUTED)
s.text(14, 308, "π_{j} = π_{j−1}(j − 1 − d)/j: small negative weights that never reach 0.", size=13, fill=MUTED)
s.save(D + "frac_diff_weights.svg")

# ------------------------------------------------------------ R/S range (09_3)
yv = np.array([2, 4, 3, 5, 6, 4, 7, 5]); Z = np.concatenate([[0], np.cumsum(yv - yv.mean())])
S = yv.std(); R = Z.max() - Z.min()
print("Z", Z, "R", R, "S", S, "R/S", R / S)
s = Svg(440, 330, "Rescaled range by hand",
        "Running sum Z_t of deviations from the mean for y = 2, 4, 3, 5, 6, 4, 7, 5. It starts and ends at 0, its lowest point is -4.5, so the range R is 4.5; with S = 1.5, R/S = 3.")
ax = Axes(56, 40, 300, 210, (0, 8), (-5, 0.8))
bar_axes(s, ax, (-4, -2, 0), fmt=lambda t: num(t))
for t in range(9):
    s.text(ax.X(t), ax.y0 + ax.h + 17, str(t), size=13, anchor="middle", fill=MUTED)
s.line(ax.x0, ax.Y(0), ax.x0 + ax.w, ax.Y(0), stroke=MUTED, w=1.2)
s.line(ax.x0, ax.Y(-4.5), ax.x0 + ax.w, ax.Y(-4.5), stroke=ORANGE, w=1.3, dash="5 4")
s.polyline([(ax.X(t), ax.Y(z)) for t, z in enumerate(Z)], stroke=BLUE, w=2.4)
for t, z in enumerate(Z):
    s.circle(ax.X(t), ax.Y(z), 4, BLUE)
    if t:
        above = t < 8 and z > (Z[t - 1] + Z[t + 1]) / 2
        if t < 8: s.text(ax.X(t) + (8 if above else 0), ax.Y(z) + (-9 if above else 18), num(z, 1), size=12, anchor="middle", weight=600)
bx = ax.x0 + ax.w + 22
s.line(bx, ax.Y(0), bx, ax.Y(-4.5), stroke=ORANGE, w=2)
s.line(bx - 6, ax.Y(0), bx + 6, ax.Y(0), stroke=ORANGE, w=2)
s.line(bx - 6, ax.Y(-4.5), bx + 6, ax.Y(-4.5), stroke=ORANGE, w=2)
s.text(bx + 10, ax.Y(-2.25) - 8, "R =", size=15, weight=700, fill=ORANGE)
s.text(bx + 10, ax.Y(-2.25) + 12, "4.5", size=15, weight=700, fill=ORANGE)
s.text(ax.x0 + ax.w, ax.Y(-4.5) - 6, "min = −4.5", size=12, anchor="end", fill=ORANGE)
s.text(14, 22, "Running sum Z_{t} of (y_{t} − 4.5)", size=15, weight=700)
s.text(ax.x0 + ax.w, ax.y0 + ax.h + 36, "t", size=13, anchor="end", fill=MUTED)
s.text(14, 312, f"S = {S:.1f} (divisor n), so R/S = 4.5/1.5 = {R / S:.0f}. Z ends at 0: a built-in check.", size=13, fill=MUTED)
s.save(D + "rs_range.svg")

# ------------------------------------------------------------ Periodogram, four numbers (09_4)
yv = np.array([2, -1, 0, -1]); F = np.fft.fft(yv); Iv = np.abs(F) ** 2 / 4
print("I", Iv)
s = Svg(440, 420, "Periodogram from four numbers",
        "Top: data 2, -1, 0, -1 with the period-2 wave 1, -1, 1, -1; products 2, 1, 0, 1 sum to 4, so I(1/2) = 16/4 = 4. Bottom: periodogram 1, 4, 1 at frequencies 1/4, 1/2, 3/4, adding to 6 = sum of squares.")
s.text(14, 24, "Match the data against the period-2 wave", size=15, weight=700)
ax = Axes(56, 44, 300, 130, (-0.5, 3.5), (-2.4, 2.4))
bar_axes(s, ax, (-2, -1, 0, 1, 2), fmt=lambda t: num(t))
wave = [1, -1, 1, -1]
for t in range(4):
    x = ax.X(t)
    if yv[t]:
        s.rect(x - 14, min(ax.Y(0), ax.Y(yv[t])), 28, abs(ax.Y(yv[t]) - ax.Y(0)), BLUE)
    else:
        s.circle(x, ax.Y(0), 3, BLUE)
    s.add(f'<rect x="{x - 6:.1f}" y="{ax.Y(wave[t]) - 6:.1f}" width="12" height="12" fill="none" stroke="{ORANGE}" stroke-width="2.4" transform="rotate(45 {x:.1f} {ax.Y(wave[t]):.1f})"/>')
    s.text(x, ax.y0 + ax.h + 17, f"t = {t}", size=13, anchor="middle", fill=MUTED)
    s.text(x, ax.y0 + ax.h + 38, f"{yv[t]}×{wave[t]} = {yv[t] * wave[t]}".replace("-", "−"), size=13, anchor="middle")
s.line(ax.x0, ax.Y(0), ax.x0 + ax.w, ax.Y(0), stroke=MUTED, w=1.2)
s.rect(ax.x0 + ax.w + 14, 60, 14, 14, BLUE); s.text(ax.x0 + ax.w + 34, 72, "y_{t}", size=14)
s.add(f'<rect x="{ax.x0 + ax.w + 15}" y="92" width="12" height="12" fill="none" stroke="{ORANGE}" stroke-width="2.4" transform="rotate(45 {ax.x0 + ax.w + 21} 98)"/>')
s.text(ax.x0 + ax.w + 34, 103, "wave", size=14)
s.text(14, 244, "Sum 4, so I(½) = 4²/4 = 4.", size=14, weight=700)
s.text(14, 284, "Periodogram", size=15, weight=700)
ax = Axes(56, 300, 300, 80, (0, 1), (0, 4.6))
bar_axes(s, ax, (0, 2, 4), fmt=lambda t: num(t))
for f, val, lab in ((0.25, Iv[1], "¼"), (0.5, Iv[2], "½"), (0.75, Iv[3], "¾")):
    x = ax.x0 + ax.w * f
    s.rect(x - 16, ax.Y(val), 32, ax.Y(0) - ax.Y(val), ORANGE if f == 0.5 else BLUE)
    s.text(x, ax.Y(val) - 5, f"{val:.0f}", size=13, anchor="middle", weight=700)
    s.text(x, ax.y0 + ax.h + 17, "f = " + lab, size=13, anchor="middle", fill=MUTED)
s.text(430, ax.Y(4) + 4, "1 + 4 + 1 = 6", size=13, weight=600, anchor="end")
s.text(430, ax.Y(4) + 22, "= Σy²", size=13, weight=600, anchor="end")
s.h = ax.y0 + ax.h + 30
s.head = s.head.replace('viewBox="0 0 440 420"', f'viewBox="0 0 440 {s.h:.0f}"')
s.save(D + "periodogram_four_points.svg")

# ------------------------------------------------------------ VAR impulse response (10_4)
Phi = np.array([[0.5, 0.2], [0.3, 0.4]])
lam, V = np.linalg.eig(Phi)
c = np.linalg.solve(V, np.array([1.0, 0.0]))
i7 = int(np.argmax(lam))
env = lambda j, row: (c[i7] * V[row, i7]) * lam[i7] ** j
resp = []; vv = np.array([1.0, 0.0])
for j in range(11): resp.append(vv.copy()); vv = Phi @ vv
resp = np.array(resp)
print("eig", lam, "IRF", np.round(resp, 4).tolist(), "env y1 coef", c[i7] * V[0, i7], "y2", c[i7] * V[1, i7])
s = Svg(440, 330, "VAR(1) impulse responses",
        "Response of y1 (blue) and y2 (orange) to a unit shock in e1 at time 0, for Phi = [[0.5, 0.2], [0.3, 0.4]]. Both die out at the rate of the largest eigenvalue, 0.7.")
s.rect(14, 14, 14, 14, BLUE); s.text(34, 26, "y_{1}: 1, 0.5, 0.31, 0.209 ...", size=14)
s.rect(240, 14, 14, 14, ORANGE); s.text(260, 26, "y_{2}: 0, 0.3, 0.27, 0.201 ...", size=14)
ax = Axes(52, 52, 370, 200, (0, 10), (0, 1.05))
bar_axes(s, ax, (0, 0.25, 0.5, 0.75, 1), fmt=lambda t: num(t, 2))
for j in range(11):
    s.text(ax.X(j), ax.y0 + ax.h + 17, str(j), size=13, anchor="middle", fill=MUTED)
jj = np.linspace(0, 10, 101)
s.polyline([(ax.X(t), ax.Y(env(t, 0))) for t in jj], stroke=FG, w=1.3, dash="5 4")
s.polyline([(ax.X(j), ax.Y(resp[j, 0])) for j in range(11)], stroke=BLUE, w=2.2)
s.polyline([(ax.X(j), ax.Y(resp[j, 1])) for j in range(11)], stroke=ORANGE, w=2.2)
for j in range(11):
    s.circle(ax.X(j), ax.Y(resp[j, 0]), 3.5, BLUE); s.circle(ax.X(j), ax.Y(resp[j, 1]), 3.5, ORANGE)
s.text(ax.X(4.2), ax.Y(0.36), f"dashed: {c[i7] * V[0, i7]:.1f} × 0.7^{{j}}", size=14, weight=600)
s.text(ax.x0 + ax.w, ax.y0 + ax.h + 36, "j (periods after the shock)", size=13, anchor="end", fill=MUTED)
s.text(14, 318, "Eigenvalues of Φ are 0.7 and 0.2; the 0.2 part dies fast, so 0.7 sets the pace.", size=13, fill=MUTED)
s.save(D + "var_impulse_response.svg")

# ------------------------------------------------------------ Airline ACF (06_5)
th, TH = -0.4, -0.6
r1 = th / (1 + th * th); r12 = TH / (1 + TH * TH); r11 = r1 * r12
vals = [0.0] * 15
vals[1], vals[11], vals[12], vals[13] = r1, r11, r12, r11
print("airline", r1, r12, r11)
s = Svg(440, 330, "Airline model ACF",
        "ACF of the airline model with theta -0.4 and Theta -0.6 for lags 1 to 14: -0.345 at lag 1, 0.152 at lags 11 and 13, -0.441 at lag 12, zero elsewhere.")
s.text(14, 24, "(1 − B)(1 − B^{12})Y_{t} = (1 + θB)(1 + ΘB^{12})e_{t}, θ = −0.4, Θ = −0.6", size=14, weight=700)
ax = Axes(52, 56, 374, 180, (0, 1), (-0.6, 0.25))
labs = [""] * 15
for k in (1, 11, 12, 13):
    labs[k - 1] = ("−" if vals[k] < 0 else "") + f"{abs(vals[k]):.3f}"
correlogram(s, ax, vals[1:], list(range(1, 16)), yticks=(-0.5, -0.25, 0, 0.25), labels=labs, label_size=12, xtick_every=1, tick_size=12)
s.text(ax.x0 + ax.w, ax.y0 + ax.h + 36, "lag k", size=13, anchor="end", fill=MUTED)
s.text(14, 296, "ρ_{1} = θ/(1 + θ²), ρ_{12} = Θ/(1 + Θ²), ρ_{11} = ρ_{13} = ρ_{1}ρ_{12}.", size=13, fill=MUTED)
s.text(14, 316, "Shocks sit at lags 0, 1, 12, 13, so only gaps 1, 11, 12, 13 overlap.", size=13, fill=MUTED)
s.save(D + "airline_acf.svg")
print("done")
