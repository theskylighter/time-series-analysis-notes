"""Generate content/diagrams/ar1_vs_random_walk_fan.svg: 40 paths of AR(1) phi=0.7 vs a random walk,
same shocks (seed 2024), same y-scale, with +-2 sd bands from theory."""
import numpy as np, math
OUT = "/home/shivam/Projects/tsa-study-site/content/diagrams/ar1_vs_random_walk_fan.svg"
N, T, PHI = 40, 100, 0.7
rng = np.random.default_rng(2024)
e = rng.standard_normal((N, T))
rw = np.concatenate([np.zeros((N, 1)), np.cumsum(e, axis=1)], axis=1)          # t = 0..100
ar = np.zeros((N, T + 1))
for t in range(1, T + 1):
    ar[:, t] = PHI * ar[:, t - 1] + e[:, t - 1]
ts = np.arange(T + 1)
ar_sd = np.sqrt([(1 - PHI ** (2 * t)) / (1 - PHI ** 2) for t in ts])            # exact Var from Y_0 = 0
rw_sd = np.sqrt(ts)
lim = 2 / math.sqrt(1 - PHI ** 2)
print("AR band limit +-%.2f; RW band at 100 +-%.1f" % (lim, 2 * rw_sd[-1]))
print("sample sd at t=100: AR %.2f, RW %.2f" % (ar[:, -1].std(), rw[:, -1].std()))
print("range AR %.2f..%.2f RW %.2f..%.2f" % (ar.min(), ar.max(), rw.min(), rw.max()))
frac_out_ar = np.mean(np.abs(ar[:, -1]) > 2 * ar_sd[-1]); frac_out_rw = np.mean(np.abs(rw[:, -1]) > 2 * rw_sd[-1])
print("share outside band at t=100: AR %.3f RW %.3f" % (frac_out_ar, frac_out_rw))

SUB = lambda b, i: f'{b}<tspan font-size="13" dy="4">{i}</tspan><tspan dy="-4"> </tspan>'
SUBT = lambda c: "Y" + '<tspan font-size="13" dy="4">t</tspan><tspan dy="-4"> = %sY</tspan>' % c + '<tspan font-size="13" dy="4">t\u22121</tspan><tspan dy="-4"> + e</tspan>' + '<tspan font-size="13" dy="4">t</tspan>'
W, L, R = 440, 50, 428
YMAX = 28
PH = 170                                          # plot height per panel
TOPS = [70, 70 + PH + 104]
H = TOPS[1] + PH + 82
xs = lambda t: L + (R - L) * t / T
def ys(v, top): return top + PH / 2 - v / YMAX * (PH / 2)
def path(vals, top):
    return "M" + " ".join(f"{xs(t):.1f},{ys(v, top):.1f}" for t, v in enumerate(vals))

C = {"ar": "#2563eb", "rw": "#ea580c", "band": "#18181b", "grid": "#e4e4e7", "muted": "#63636b"}
o = []
o.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="100%" '
         f'style="max-width:560px;height:auto;font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif" '
         f'role="img" aria-labelledby="fanTitle fanDesc">')
o.append('<title id="fanTitle">Stationary AR(1) levels off, a random walk fans out</title>')
o.append('<desc id="fanDesc">Forty simulated paths of Y_t = 0.7 Y_(t-1) + e_t and forty of the random walk Y_t = Y_(t-1) + e_t, '
         'built from the same shocks and drawn on the same scale. The AR(1) band settles at plus or minus 2.80; '
         'the random walk band is plus or minus 2 root t, reaching plus or minus 20 at t = 100.</desc>')
o.append('<rect width="100%" height="100%" fill="#ffffff"/>')
panels = [
    ("ar", ar, ar_sd, "AR(1), φ = 0.7: Yₜ = 0.7Yₜ₋₁ + eₜ", "band settles at ±2/√(1−0.49) = ±%.2f" % lim),
    ("rw", rw, rw_sd, "Random walk, φ = 1: Yₜ = Yₜ₋₁ + eₜ", "band ±2√t keeps growing: ±20 at t = 100"),
]
for (key, data, sd, title, note), top in zip(panels, TOPS):
    o.append(f'<text x="{L - 44}" y="{top - 30}" font-size="18" font-weight="700" fill="#18181b">{title}</text>')
    # grid + axis
    for v in (-20, -10, 0, 10, 20):
        y = ys(v, top)
        o.append(f'<line x1="{L}" x2="{R}" y1="{y:.1f}" y2="{y:.1f}" stroke="{C["grid"]}" stroke-width="1"/>')
        lab = ("−" if v < 0 else "") + str(abs(v))
        o.append(f'<text x="{L - 8}" y="{y + 5:.1f}" font-size="15" text-anchor="end" fill="{C["muted"]}">{lab}</text>')
    o.append(f'<line x1="{L}" x2="{R}" y1="{ys(0, top):.1f}" y2="{ys(0, top):.1f}" stroke="{C["muted"]}" stroke-width="1.2"/>')
    # paths
    o.append(f'<g fill="none" stroke="{C[key]}" stroke-width="1" stroke-opacity="0.28" stroke-linejoin="round">')
    for p in data[1:]:
        o.append(f'<path d="{path(p, top)}"/>')
    o.append('</g>')
    o.append(f'<path d="{path(data[0], top)}" fill="none" stroke="{C[key]}" stroke-width="2.4" stroke-linejoin="round"/>')
    # +-2 sd band
    for s in (1, -1):
        o.append(f'<path d="{path(s * 2 * sd, top)}" fill="none" stroke="{C["band"]}" stroke-width="1.8" stroke-dasharray="6 4"/>')
    for t in (0, 25, 50, 75, 100):
        o.append(f'<text x="{xs(t):.1f}" y="{top + PH + 22}" font-size="15" text-anchor="{'end' if t == 100 else 'middle'}" fill="{C["muted"]}">{t}</text>')
    o.append(f'<text x="{L - 44}" y="{top - 8}" font-size="16" fill="#18181b">dashed: {note}</text>')

o.append(f'<text x="{L - 44}" y="{H - 34}" font-size="15" fill="{C["muted"]}">Horizontal axis: time t. 40 paths per panel, built</text>')
o.append(f'<text x="{L - 44}" y="{H - 14}" font-size="15" fill="{C["muted"]}">from the same shocks, same scale. Bold: one path.</text>')
o.append('</svg>')
open(OUT, "w").write("\n".join(x for x in o if x))
print("wrote", OUT)
