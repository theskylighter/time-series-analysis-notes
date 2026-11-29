"""Find results stated without their working in lesson prose (outside Quick Checks).

A "bare result" is inline math of the form ``$<quantity> = <number>$`` (quantity: a covariance,
correlation, variance, mean, weight, estimate ...) that

* introduces a number that has not appeared earlier in the lesson (restating a known value is fine), and
* is not followed by a ``:::work`` box (the collapsed "Full working") within the next few blocks.

Given parameters (phi, theta, sigma^2, n, c, ...) are inputs, not results, so they are never flagged.
"""
from __future__ import annotations

import re

# Blocks whose content is a summary, a definition or a separately linted answer.
SKIP_BLOCKS = {"q", "ans", "formula", "def", "key", "mistakes", "exam", "analogy"}
RESULT_LHS = re.compile(
    r"^(\\gamma|\\rho|\\text\{(Var|Cov|Corr|AIC|BIC|MSE|MAE|MAPE|RMSE)\}|E\s*[(\[]|\\mu\b|\\psi_|\\pi_|"
    r"\\alpha_|\\hat|\\bar|r_|r\(|n_\{?\\text|\\tilde|\\sigma_\{?\\text|P\b|U_?|Q\b|S_|\\Phi_|\\Gamma)")
NUMBER = re.compile(r"^-?\s*\d+(\.\d+)?\s*(\\sigma\^2|\\%|\\,\\sigma\^2)?$")
MATH = re.compile(r"(?<!\$)\$([^$]+)\$(?!\$)")
WORK_WINDOW = 6  # blocks after a bare result in which a :::work box still counts


def _blocks(text: str):
    """Yield (line_no, kind, text) units: paragraphs and single list items; box markers as kind."""
    lines = text.split("\n")
    stack: list[str] = []
    buf: list[str] = []
    start = 0

    def flush():
        nonlocal buf
        if buf:
            yield_ = (start + 1, "text" if not any(k in SKIP_BLOCKS for k in stack) else "skip", "\n".join(buf))
            buf = []
            return yield_
        return None

    out = []
    for i, line in enumerate(lines):
        m = re.match(r"^:::(\w+)?", line.strip())
        if m:
            u = flush()
            if u: out.append(u)
            if m.group(1):
                stack.append(m.group(1))
                out.append((i + 1, "open:" + m.group(1), line))
            elif stack:
                stack.pop()
            continue
        if not line.strip() or re.match(r"^\s*(-|\d+\.)\s", line):
            u = flush()
            if u: out.append(u)
            if not line.strip():
                continue
        if not buf:
            start = i
        buf.append(line)
    u = flush()
    if u: out.append(u)
    return out


def _num(rhs: str) -> str | None:
    rhs = rhs.strip().rstrip(".,")
    if not NUMBER.match(rhs):
        return None
    return re.match(r"-?\s*\d+(\.\d+)?", rhs).group(0).replace(" ", "")


def bare_results(text: str, context: bool = False) -> list[tuple]:
    """(line, math[, unit text]) for every result whose final value is new and has no working nearby."""
    blocks = _blocks(text)
    seen = ""  # all text before the current block
    out = []
    for idx, (ln, kind, body) in enumerate(blocks):
        if kind == "text" and not body.lstrip().startswith(("|", "$$", "<<")):
            for m in MATH.findall(body):
                parts = re.split(r"=|\\approx", m)
                if len(parts) < 2 or not RESULT_LHS.match(parts[0].strip()):
                    continue
                val = _num(parts[-1])
                if val is None or val in {"0", "1", "-1"}:
                    continue
                if re.search(r"(?<![\d.])" + re.escape(val) + r"(?![\d])", seen):
                    continue  # restating a value already shown
                if any(k == "open:work" for _, k, _ in blocks[idx + 1: idx + 1 + WORK_WINDOW]):
                    continue  # the full working follows in a :::work box
                out.append((ln, m, body) if context else (ln, m))
        seen += "\n" + body
    return out


REVIEWED_FILE = "unworked_reviewed.txt"  # next to this module; one "lesson | math" per line


def _key(slug: str, math: str) -> str:
    return f"{slug} | {' '.join(math.split())}"


def unreviewed(lessons_dir, filter_text=None, accept=False) -> list[tuple[str, int, str]]:
    """Bare results not yet in the reviewed list. With accept=True, record all current ones as reviewed."""
    from pathlib import Path
    reviewed_path = Path(__file__).with_name(REVIEWED_FILE)
    reviewed = set(reviewed_path.read_text(encoding="utf-8").splitlines()) if reviewed_path.exists() else set()
    found = []
    for path in sorted(Path(lessons_dir).glob("*.md")):
        if filter_text and filter_text not in path.name:
            continue
        for line, math in bare_results(path.read_text(encoding="utf-8")):
            found.append((path.stem, line, math))
    if accept:
        keys = sorted(reviewed | {_key(s, m) for s, _, m in found})
        reviewed_path.write_text("\n".join(keys) + "\n", encoding="utf-8")
        return []
    return [(s, l, m) for s, l, m in found if _key(s, m) not in reviewed]
