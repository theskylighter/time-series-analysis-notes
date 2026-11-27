"""Chapter 4-5 figures: AR(2) triangle, unit circle, ACF shapes, ACF/PACF grid, psi weights."""
import math, numpy as np
from svglib import *

D = "/home/shivam/Projects/tsa-study-site/content/diagrams/"

# ---------------------------------------------------------------- AR(2) triangle
PTS = [("A", 0.5, 0.3), ("B", 1.2, -0.5), ("C", -0.6, 0.35), ("D", 0.8, 0.4), ("E", 0.3, -1.1), ("F", -0.9, 0.3)]
rows = []
for name, p1, p2 in PTS:
    r = np.roots([-p2, -p1, 1]); m = sorted(np.abs(r), reverse=True)
    cplx = p1 * p1 + 4 * p2 < 0
    stat = all(abs(z) > 1 for z in r)
    tri = (p1 + p2 < 1) and (p2 - p1 < 1) and abs(p2) < 1
    assert stat == tri, name
    rows.append((name, p1, p2, m, cplx, stat))
    print(name, p1, p2, np.round(r, 3), np.round(m, 3), "complex" if cplx else "real", stat)

s = Svg(440, 560, "AR(2) stationarity triangle",
        "The (phi1, phi2) plane. The triangle with corners (-2,-1), (2,-1), (0,1) is the stationary region; below the parabola "
        "phi2 = -phi1^2/4 the roots are complex. Six example points A to F, three inside (stationary) and three outside.")
ax = Axes(56, 44, 364, 300, (-2.3, 2.3), (-1.4, 1.25))
for v in (-2, -1, 0, 1, 2):
    s.line(ax.X(v), ax.y0, ax.X(v), ax.y0 + ax.h, stroke=GRID, w=1)
    s.text(ax.X(v), ax.y0 + ax.h + 18, num(v), size=14, anchor="middle", fill=MUTED)
for v in (-1, 0, 1):
    s.line(ax.x0, ax.Y(v), ax.x0 + ax.w, ax.Y(v), stroke=GRID, w=1)
    s.text(ax.x0 - 8, ax.Y(v) + 5, num(v), size=14, anchor="end", fill=MUTED)
tri = [(-2, -1), (2, -1), (0, 1)]
s.add(f'<polygon points="{" ".join(f"{ax.X(a):.1f},{ax.Y(b):.1f}" for a, b in tri)}" fill="{LIGHTBLUE}" stroke="{BLUE}" stroke-width="2"/>')
par = [(x, -x * x / 4) for x in np.linspace(-2, 2, 81)]
s.add(f'<polygon points="{" ".join(f"{ax.X(a):.1f},{ax.Y(b):.1f}" for a, b in par)}" fill="{LIGHTORANGE}" stroke="none"/>')
s.polyline([(ax.X(a), ax.Y(b)) for a, b in par], stroke=ORANGE, w=1.8, dash="6 4")
s.line(ax.X(0), ax.y0, ax.X(0), ax.y0 + ax.h, stroke=MUTED, w=1)
s.line(ax.x0, ax.Y(0), ax.x0 + ax.w, ax.Y(0), stroke=MUTED, w=1)
s.text(ax.x0 + ax.w, ax.y0 + ax.h + 38, "φ_{1}", size=16, anchor="end", weight=700)
s.text(ax.x0 - 46, ax.y0 + 4, "φ_{2}", size=16, weight=700)
# region + edge labels
s.text(ax.X(-0.4), ax.Y(0.08), "real roots", size=14, anchor="middle", fill=BLUE, weight=600)
s.text(ax.X(0), ax.Y(-0.62), "complex roots:", size=14, anchor="middle", fill=ORANGE, weight=600)
s.text(ax.X(0), ax.Y(-0.62) + 17, "damped waves", size=14, anchor="middle", fill=ORANGE, weight=600)
s.text(ax.X(0.42), ax.Y(0.8), "φ_{1} + φ_{2} = 1", size=13, anchor="start", fill=BLUE)
s.text(ax.X(-0.42), ax.Y(0.8), "φ_{2} − φ_{1} = 1", size=13, anchor="end", fill=BLUE)
s.text(ax.X(-1.15), ax.Y(-1) + 18, "φ_{2} = −1", size=13, anchor="middle", fill=BLUE)
s.text(ax.X(1.45), ax.Y(-1) + 18, "φ_{2} = −φ_{1}²/4", size=13, anchor="middle", fill=ORANGE)
OFF = {"A": (-9, 17), "B": (9, 15), "C": (-9, -8), "D": (9, -6), "E": (9, 5), "F": (-9, 16)}
for name, p1, p2, m, cplx, stat in rows:
    x, y = ax.X(p1), ax.Y(p2)
    if stat:
        s.circle(x, y, 5.5, GREEN, "#ffffff", 1.5)
    else:
        s.add(f'<path d="M{x-5},{y-5} L{x+5},{y+5} M{x-5},{y+5} L{x+5},{y-5}" stroke="{RED}" stroke-width="2.6"/>')
    dx, dy = OFF[name]
    s.text(x + dx, y + dy, name, size=15, weight=700, anchor="start" if dx > 0 else "end")
# table
ty = ax.y0 + ax.h + 66
s.text(42, ty, "(φ_{1}, φ_{2})", size=14, weight=700); s.text(150, ty, "root moduli |z|", size=14, weight=700); s.text(426, ty, "verdict", size=14, weight=700, anchor="end")
for i, (name, p1, p2, m, cplx, stat) in enumerate(rows):
    y = ty + 21 * (i + 1)
    s.text(14, y, name, size=14, weight=700)
    s.text(42, y, f"({num(p1, 2)}, {num(p2, 2)})", size=14)
    s.text(150, y, ", ".join(f"{v:.3f}".rstrip('0') for v in m) + (" (complex)" if cplx else ""), size=14)
    s.text(426, y, "stationary" if stat else "not stationary", size=14, anchor="end", fill=GREEN if stat else RED, weight=600)
s.text(14, ty + 21 * 7 + 6, "B: a slide says “modulus 2”; it is √2 = 1.414.", size=13, fill=MUTED)
s.h = ty + 21 * 7 + 22
s.head = s.head.replace('viewBox="0 0 440 560"', f'viewBox="0 0 440 {s.h}"')
s.save(D + "ar2_stationarity_triangle.svg")

# ---------------------------------------------------------------- unit circle
EX = [("A", "AR(1), φ = 0.7", [-0.7, 1], True),
      ("B", "AR(2), (0.5, 0.3)", [-0.3, -0.5, 1], True),
      ("C", "AR(2), (1.2, −0.5)", [0.5, -1.2, 1], True),
      ("D", "(1 − 0.2B)(1 − B): unit root", list(np.polymul([-0.2, 1], [-1, 1])), False),
      ("E", "AR(2), (0.8, 0.4)", [-0.4, -0.8, 1], False)]
pts = []
for name, lab, poly, ok in EX:
    r = np.roots(poly)
    print(name, np.round(r, 3), np.round(np.abs(r), 3))
    pts.append((name, lab, r, ok))
s = Svg(440, 470, "AR roots and the unit circle",
        "Roots of the AR polynomial plotted in the complex plane. Roots outside the unit circle (A, B, C) mean stationary; "
        "D has a root exactly at z = 1 (unit root) and E has a root at 0.87 inside the circle.")
ax = Axes(20, 36, 400, 220, (-3.3, 3.3), (-1.8, 1.8))
s.add(f'<rect x="{ax.x0}" y="{ax.y0}" width="{ax.w}" height="{ax.h}" fill="{LIGHTBLUE}" opacity="0.55"/>')
rpx = ax.X(1) - ax.X(0)
s.add(f'<circle cx="{ax.X(0):.1f}" cy="{ax.Y(0):.1f}" r="{rpx:.1f}" fill="#fde2e2" stroke="{FG}" stroke-width="2"/>')
s.line(ax.x0, ax.Y(0), ax.x0 + ax.w, ax.Y(0), stroke=MUTED, w=1)
s.line(ax.X(0), ax.y0, ax.X(0), ax.y0 + ax.h, stroke=MUTED, w=1)
for v in (-2, 2, 3):
    s.text(ax.X(v), ax.Y(0) + 15 if v < 0 else ax.Y(0) + 15, num(v), size=12, anchor="middle", fill=MUTED)
s.text(ax.x0 + ax.w - 4, ax.Y(0) - 8, "Re z", size=13, anchor="end", fill=MUTED)
s.text(ax.X(0) + 5, ax.y0 + 14, "Im z", size=13, fill=MUTED)
s.text(ax.X(-0.12), ax.Y(0.55), "inside:", size=11, anchor="middle", fill=RED, weight=600)
s.text(ax.X(-0.12), ax.Y(0.33), "not stationary", size=11, anchor="middle", fill=RED, weight=600)
s.text(ax.x0 + 6, ax.y0 + 16, "outside: stationary", size=13, fill=BLUE, weight=600)
LOFF = {("A", 0): (0, -11), ("B", 0): (-2, -11), ("B", 1): (0, 21), ("C", 0): (10, -4), ("C", 1): (10, 10),
        ("D", 0): (-11, -9), ("E", 0): (0, 21), ("E", 1): (-10, 21)}
for name, lab, r, ok in pts:
    for j, z in enumerate(sorted(r, key=lambda c: (c.real, c.imag))):
        if abs(z.real) > 3.3:
            x = ax.x0 + ax.w - 8; y = ax.Y(0)
            s.line(x - 26, y + 34, x, y + 34, stroke=GREEN, w=2, marker="arr")
            s.text(x - 30, y + 39, f"{name}: z = {z.real:.0f}", size=12, anchor="end", fill=GREEN, weight=600)
            continue
        x, y = ax.X(z.real), ax.Y(z.imag)
        outside = abs(z) > 1 + 1e-9
        on = abs(abs(z) - 1) < 1e-9
        col = GREEN if outside else RED
        if on:
            s.circle(x, y, 6, "#ffffff", RED, 2.4)
        elif outside:
            s.circle(x, y, 5, GREEN, "#ffffff", 1.2)
        else:
            s.add(f'<path d="M{x-5},{y-5} L{x+5},{y+5} M{x-5},{y+5} L{x+5},{y-5}" stroke="{RED}" stroke-width="2.4"/>')
        key = (name, j)
        dx, dy = LOFF.get(key, (0, -11))
        s.text(x + dx, y + dy, name, size=13, weight=700, anchor="middle" if dx == 0 else ("start" if dx > 0 else "end"))
ty = ax.y0 + ax.h + 30
for i, (name, lab, r, ok) in enumerate(pts):
    mods = sorted(set(round(float(abs(z)), 3) for z in r), reverse=True)
    y = ty + 21 * i
    s.text(14, y, name, size=14, weight=700)
    s.text(34, y, lab, size=14)
    s.text(426, y, "|z| = " + ", ".join(f"{m:g}" for m in mods), size=14, anchor="end", fill=GREEN if ok else RED, weight=600)
ny = ty + 21 * 5 + 4
s.text(14, ny, "C: roots 1.2 ± 0.748i, modulus √2 = 1.414 (not 2, as one slide says).", size=13, fill=MUTED)
s.text(14, ny + 19, "R and FPP3 plot the inverse roots 1/z instead: they must lie", size=13, fill=MUTED)
s.text(14, ny + 38, "INSIDE the circle. Same condition, seen from the other side.", size=13, fill=MUTED)
s.h = ny + 52
s.head = s.head.replace('viewBox="0 0 440 470"', f'viewBox="0 0 440 {s.h}"')
s.save(D + "unit_circle_roots.svg")

# ---------------------------------------------------------------- ACF shapes (05_1)
L = list(range(1, 21))
ma2 = [0.366, -0.131] + [0] * 18
ar7 = [0.7 ** k for k in L]
arn = [(-0.5) ** k for k in L]
r = [1, 1.2 / 1.5]
for k in range(2, 21): r.append(1.2 * r[-1] - 0.5 * r[-2])
ar2 = r[1:]
print("AR2 (1.2,-0.5) rho", np.round(ar2[:8], 3))
rng = np.random.default_rng(3); y = np.cumsum(rng.standard_normal(200)); d = y - y.mean()
rw = [float(d[:200 - k] @ d[k:] / (d @ d)) for k in L]
print("RW sample acf", np.round(rw[:5], 3), rw[-1])
band = 1.96 / math.sqrt(200)
print("band", band)
panels = [("MA(2), θ = (0.7, −0.2): cuts off after lag 2", ma2, None),
          ("AR(1), φ = 0.7: smooth geometric decay φ^{k}", ar7, None),
          ("AR(1), φ = −0.5: sign flips every lag", arn, None),
          ("AR(2), (1.2, −0.5): damped wave, period 11.3", ar2, None),
          ("Random walk, simulated n = 200: very slow decay", rw, band)]
PH, GAP = 92, 46
s = Svg(440, 40 + len(panels) * (PH + GAP) + 26, "Five correlogram shapes",
        "Theoretical ACFs for lags 1 to 20: MA(2) cut-off, AR(1) geometric decay, AR(1) alternating, AR(2) damped wave, "
        "and the sample ACF of one simulated random walk with the plus or minus 0.139 band.")
for i, (title, vals, b) in enumerate(panels):
    top = 40 + i * (PH + GAP)
    s.text(14, top - 14, title, size=15, weight=700)
    ax = Axes(52, top, 374, PH, (0, 1), (-1, 1))
    correlogram(s, ax, vals, L, band=b, yticks=(-1, 0, 1), xtick_every=5, tick_size=13)
s.text(14, s.h - 12, "Lags 1 to 20. Dashed: ±1.96/√200 = ±0.139. Random walk: seed 3.", size=13, fill=MUTED)
s.save(D + "acf_shapes.svg")

# ---------------------------------------------------------------- ACF / PACF grid (05_2)
L8 = list(range(1, 9))
th = 0.5
ma_acf = [th / (1 + th * th)] + [0] * 7
ma_pacf = [-((-th) ** k) * (1 - th * th) / (1 - th ** (2 * (k + 1))) for k in L8]
ar_acf = [0.7 ** k for k in L8]
ar_pacf = [0.7] + [0] * 7
print("MA pacf", np.round(ma_pacf, 4))
s = Svg(440, 440, "ACF and PACF signatures",
        "Two by two grid. AR(1) with phi 0.7: ACF decays geometrically, PACF cuts off after lag 1. "
        "MA(1) with theta 0.5: ACF cuts off after lag 1, PACF decays with alternating signs.")
s.text(150, 24, "ACF", size=16, weight=700, anchor="middle")
s.text(340, 24, "PACF", size=16, weight=700, anchor="middle")
grid = [("AR(1), φ = 0.7", ar_acf, ar_pacf, ["0.7", "0.49", "0.34"] + [""] * 5, ["0.7"] + [""] * 7, "decays", "cuts off after 1"),
        ("MA(1), θ = 0.5", ma_acf, ma_pacf, ["0.4"] + [""] * 7, ["0.4", "−0.19", "0.09"] + [""] * 5, "cuts off after 1", "decays, alternating")]
for i, (lab, a, p, la, lp, ta, tp) in enumerate(grid):
    top = 70 + i * 190
    s.text(14, top - 22, lab, size=15, weight=700)
    for j, (vals, labs, tag) in enumerate(((a, la, ta), (p, lp, tp))):
        ax = Axes(66 + j * 190, top, 170, 100, (0, 1), (-0.4, 1))
        correlogram(s, ax, vals, L8, yticks=(0, 1) if j == 0 else (), labels=labs, label_size=12, xtick_every=1, tick_size=12)
        if j == 1:
            s.line(ax.x0, ax.Y(0), ax.x0 + ax.w, ax.Y(0), stroke=MUTED, w=1.2)
        s.text(ax.x0 + ax.w / 2, ax.y0 + ax.h + 40, tag, size=14, anchor="middle", fill=ORANGE if "cuts" in tag else BLUE, weight=600)
s.text(14, 428, "Lags 1 to 8. AR(p): PACF cuts off after p.  MA(q): ACF cuts off after q.", size=13, fill=MUTED)
s.save(D + "acf_pacf_signatures.svg")

# ---------------------------------------------------------------- psi weights (04_5)
J = list(range(0, 8))
arma = [1] + [0.7 ** (j - 1) * 1.2 for j in J[1:]]
ar1 = [0.7 ** j for j in J]
print("psi arma", np.round(arma, 3), "ar1", np.round(ar1, 3))
s = Svg(440, 300, "Psi weights of ARMA(1,1) vs AR(1)",
        "Bar chart of psi_j for j = 0 to 7. ARMA(1,1) with phi 0.7 and theta 0.5: 1, 1.2, 0.84, 0.588 ... AR(1) with phi 0.7: 1, 0.7, 0.49 ...")
ax = Axes(52, 50, 374, 180, (0, 1), (0, 1.3))
for t in (0, 0.5, 1):
    s.line(ax.x0, ax.Y(t), ax.x0 + ax.w, ax.Y(t), stroke=GRID, w=1)
    s.text(ax.x0 - 6, ax.Y(t) + 5, num(t), size=13, anchor="end", fill=MUTED)
step = ax.w / len(J)
for j in J:
    cx = ax.x0 + step * (j + 0.5)
    for off, v, col in ((-9, arma[j], BLUE), (9, ar1[j], ORANGE)):
        s.rect(cx + off - 8, ax.Y(v), 16, ax.Y(0) - ax.Y(v), col)
    s.text(cx, ax.y0 + ax.h + 18, str(j), size=13, anchor="middle", fill=MUTED)
    s.text(cx - 9, ax.Y(arma[j]) - 5, f"{arma[j]:.3f}".rstrip("0").rstrip("."), size=11, anchor="middle")
s.text(ax.x0 + ax.w, ax.y0 + ax.h + 36, "j (periods since the shock)", size=13, anchor="end", fill=MUTED)
s.rect(14, 14, 14, 14, BLUE); s.text(34, 26, "ARMA(1,1), φ = 0.7, θ = 0.5", size=14)
s.rect(264, 14, 14, 14, ORANGE); s.text(284, 26, "AR(1), φ = 0.7", size=14)
s.text(14, 288, "The MA term changes only ψ_{1} = φ + θ; after that both shrink by 0.7.", size=13, fill=MUTED)
s.save(D + "psi_weights_arma11.svg")
print("done")
