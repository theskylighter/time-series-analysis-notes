"""Find implicit forward references: a concept named before the lesson that introduces it.

Rule (tasks/lessons.md, "Lesson order"): a lesson may use a model or name only after the lesson that
introduces it. An earlier mention is fine only if the same line points ahead (a link to a later lesson,
"later", "next lesson", "Chapter N", "lesson X.Y") or gives a one-line definition that was reviewed.

Only the first unpointed mention of each concept per lesson is reported. Reviewed mentions are kept in
``order_reviewed.txt`` (one ``slug | concept`` per line), like ``unworked_reviewed.txt``.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

# concept: (pattern, slug prefix of the lesson that introduces it)
CONCEPTS = {
    "stationarity": (r"stationar", "01_3"),
    "autocorrelation": (r"\bACF\b|autocorrelation", "00_3"),
    "PACF": (r"\bPACF\b|partial autocorr", "05_2"),
    "MA(q)": (r"\bMA\((1|2|q)\)", "03_1"),
    "AR(1)": (r"\bAR\(1\)", "03_3"),
    "AR(2)": (r"\bAR\(2\)", "04_1"),
    "ARMA": (r"\bARMA\b", "03_4"),
    "ARIMA": (r"\bARIMA\b", "04_1"),
    "SARIMA": (r"\bSARIMA\b|airline model", "06_5"),
    "ARFIMA": (r"ARFIMA", "09_2"),
    "random walk": (r"random walk", "01_2"),
    "unit root": (r"unit root", "04_1"),
    "invertibility": (r"invertib", "03_2"),
    "psi-weights": (r"ψ-weight|\\psi_j", "03_3"),
    "pi-weights": (r"π-weight", "04_3"),
    "Yule-Walker": (r"Yule", "04_2"),
    "differencing": (r"\bdifferencing\b", "01_3"),
    "seasonal differencing": (r"seasonal differenc", "04_1"),
    "Ljung-Box": (r"Ljung|Box.Pierce", "05_1"),
    "AIC/BIC": (r"\bAIC\b|\bBIC\b", "07_1"),
    "likelihood": (r"likelihood", "07_1"),
    "Dickey-Fuller": (r"Dickey|\bADF\b", "06_3"),
    "KPSS": (r"KPSS", "06_3"),
    "MMSE forecast": (r"MMSE", "08_1"),
    "exponential smoothing": (r"exponential smoothing|\bSES\b", "03_3"),
    "Holt": (r"\bHolt\b", "08_4"),
    "Hurst exponent": (r"Hurst exponent|Hurst lecture", "09_3"),
    "periodogram": (r"periodogram", "09_4"),
    "long memory": (r"long-memory|long memory", "09_1"),
    "Granger causality": (r"Granger caus", "11_4"),
    "cointegration": (r"cointegrat", "11_1"),
    "error correction model": (r"\bECM\b|error.correction model", "11_2"),
    "spurious regression": (r"spurious regression", "11_1"),
    "VAR": (r"\bVAR\b", "10_4"),
    "VMA": (r"\bVMA\b", "10_3"),
    "I(d)": (r"\bI\((0|1|d)\)", "06_2"),
}
POINTER = re.compile(r"\]\(/(\d\d|p\d)_|\blater\b|next (lesson|chapters?)|Chapter \d|lesson \d+\.\d|\(\d+\.\d\)|full lesson|onward",
                     re.I)
REVIEWED_FILE = "order_reviewed.txt"


def _order(lessons_dir: Path) -> list[str]:
    course = json.loads((lessons_dir.parent / "course.json").read_text(encoding="utf-8"))
    return [l["slug"] for ch in course["chapters"] for l in ch["lessons"] if not l["slug"].startswith("p")]


def early_mentions(lessons_dir: Path) -> list[tuple[str, int, str, str]]:
    """(slug, line, concept, text) for the first unpointed mention per concept per lesson before its intro."""
    order = _order(lessons_dir)
    pos = {s[:4]: i for i, s in enumerate(order)}
    out = []
    for slug in order:
        lines = (lessons_dir / f"{slug}.md").read_text(encoding="utf-8").split("\n")
        for concept, (pattern, intro) in CONCEPTS.items():
            if pos[slug[:4]] >= pos[intro]:
                continue
            for n, line in enumerate(lines, 1):
                m = re.search(pattern, line)
                if m and not POINTER.search(line):
                    out.append((slug, n, concept, line[max(0, m.start() - 60): m.end() + 60]))
                    break
                if m:
                    break  # first mention is pointed; later mentions in this lesson are fine
    return out


def unreviewed(lessons_dir, accept=False) -> list[tuple[str, int, str, str]]:
    """Early mentions not yet reviewed. With accept=True, record all current ones as reviewed."""
    path = Path(__file__).with_name(REVIEWED_FILE)
    reviewed = set(path.read_text(encoding="utf-8").splitlines()) if path.exists() else set()
    found = early_mentions(Path(lessons_dir))
    if accept:
        path.write_text("\n".join(sorted(reviewed | {f"{s} | {c}" for s, _, c, _ in found})) + "\n", encoding="utf-8")
        return []
    return [f for f in found if f"{f[0]} | {f[2]}" not in reviewed]
