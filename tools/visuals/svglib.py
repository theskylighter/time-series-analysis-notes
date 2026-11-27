"""Tiny helpers for the study-site SVG figures (white card, system-ui, phone-safe 440-wide viewBox)."""
import re, html

BLUE, ORANGE, GREEN, RED = "#2563eb", "#ea580c", "#15803d", "#dc2626"
FG, MUTED, GRID, LIGHTBLUE, LIGHTORANGE = "#18181b", "#63636b", "#e4e4e7", "#dbe6fd", "#fde3d3"
FONT = "system-ui,-apple-system,Segoe UI,Roboto,sans-serif"


class Svg:
    def __init__(self, w, h, title, desc, maxw=560):
        self.w, self.h, self.o = w, h, []
        uid = re.sub(r'[^a-z0-9]+', '_', title.lower()).strip('_')
        self.head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" '
                     f'style="max-width:{maxw}px;height:auto;font-family:{FONT}" role="img" '
                     f'aria-labelledby="t_{uid} d_{uid}">\n'
                     f'<title id="t_{uid}">{html.escape(title)}</title>\n'
                     f'<desc id="d_{uid}">{html.escape(desc)}</desc>\n'
                     '<defs><marker id="arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" '
                     f'orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{FG}"/></marker>'
                     '<marker id="arrb" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" '
                     f'orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{BLUE}"/></marker>'
                     '<marker id="arro" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" '
                     f'orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{ORANGE}"/></marker></defs>\n'
                     f'<rect width="100%" height="100%" fill="#ffffff"/>')

    def add(self, s):
        self.o.append(s)

    def text(self, x, y, s, size=15, anchor="start", weight=None, fill=FG, italic=False):
        """s may contain _{sub} and ^{sup}."""
        attrs = f'x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" fill="{fill}"'
        if weight: attrs += f' font-weight="{weight}"'
        if italic: attrs += ' font-style="italic"'
        self.o.append(f"<text {attrs}>{rich(s, size)}</text>")

    def line(self, x1, y1, x2, y2, stroke=FG, w=1.2, dash=None, marker=None, extra=""):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        m = f' marker-end="url(#{marker})"' if marker else ""
        self.o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{stroke}" stroke-width="{w}"{d}{m} {extra}/>')

    def rect(self, x, y, w, h, fill, stroke="none", rx=0, sw=1.2, extra=""):
        self.o.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>')

    def circle(self, cx, cy, r, fill, stroke="none", sw=1.5):
        self.o.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')

    def path(self, d, stroke=FG, w=1.5, fill="none", dash=None, marker=None, opacity=None):
        extra = f' stroke-dasharray="{dash}"' if dash else ""
        if marker: extra += f' marker-end="url(#{marker})"'
        if opacity is not None: extra += f' opacity="{opacity}"'
        self.o.append(f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{w}" stroke-linejoin="round"{extra}/>')

    def polyline(self, pts, **kw):
        self.path("M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts), **kw)

    def save(self, path):
        with open(path, "w") as f:
            f.write(self.head + "\n" + "\n".join(self.o) + "\n</svg>\n")


def rich(s, size):
    s = html.escape(s, quote=False)
    small = max(10, round(size * 0.75))
    def rep(m):
        kind, body = m.group(1), m.group(2)
        dy = 4 if kind == "_" else -6
        return f'<tspan font-size="{small}" dy="{dy}">{body}</tspan><tspan dy="{-dy}">​</tspan>'
    return re.sub(r"([_^])\{([^}]*)\}", rep, s)


def num(v, nd=3):
    s = f"{abs(v):.{nd}f}".rstrip("0").rstrip(".") if nd else f"{abs(v):.0f}"
    return ("−" if v < 0 and float(s) != 0 else "") + s


class Axes:
    """Linear map from data to a rectangle."""
    def __init__(self, x0, y0, w, h, xlim, ylim):
        self.x0, self.y0, self.w, self.h, self.xlim, self.ylim = x0, y0, w, h, xlim, ylim
    def X(self, v): return self.x0 + (v - self.xlim[0]) / (self.xlim[1] - self.xlim[0]) * self.w
    def Y(self, v): return self.y0 + self.h - (v - self.ylim[0]) / (self.ylim[1] - self.ylim[0]) * self.h


def correlogram(svg, ax, vals, lags, color_pos=BLUE, color_neg=ORANGE, band=None, yticks=(-1, -0.5, 0, 0.5, 1),
                barw=None, labels=None, label_size=12, xtick_every=None, tick_size=13):
    for t in yticks:
        y = ax.Y(t)
        svg.line(ax.x0, y, ax.x0 + ax.w, y, stroke=GRID, w=1)
        svg.text(ax.x0 - 6, y + 4.5, num(t, 2), size=tick_size, anchor="end", fill=MUTED)
    if band:
        for b in (band, -band):
            svg.line(ax.x0, ax.Y(b), ax.x0 + ax.w, ax.Y(b), stroke=FG, w=1.2, dash="5 4")
    svg.line(ax.x0, ax.Y(0), ax.x0 + ax.w, ax.Y(0), stroke=MUTED, w=1.2)
    step = ax.w / len(lags)
    bw = barw or max(2.0, step * 0.55)
    for i, (k, v) in enumerate(zip(lags, vals)):
        cx = ax.x0 + step * (i + 0.5)
        y0, y1 = ax.Y(0), ax.Y(v)
        if abs(v) < 1e-12:
            svg.circle(cx, y0, 2.2, MUTED)
        else:
            svg.rect(cx - bw / 2, min(y0, y1), bw, abs(y1 - y0), color_pos if v > 0 else color_neg)
        if labels and labels[i]:
            svg.text(cx, (y1 - 5) if v >= 0 else (y1 + label_size + 2), labels[i], size=label_size, anchor="middle")
        if xtick_every and (k % xtick_every == 0 or k == lags[0]):
            svg.text(cx, ax.y0 + ax.h + 16, str(k), size=tick_size, anchor="middle", fill=MUTED)
    return step
