"""Depth lint: flags Quick Check answers that are too thin to learn from.

Standard (tasks/lessons.md): every answer is a full, step-by-step solution, not a one-line result.
An answer is "thin" when it computes or derives something (contains "=") and has fewer than MIN_LINES
non-empty lines, or states a result without any shown step (no "Step", table, aligned block or list).
Purely verbal answers (no "=") are exempt.
"""
from __future__ import annotations

import re
from pathlib import Path

from . import config, order, unworked

MIN_LINES = 3
ANS_RE = re.compile(r"^:::ans\s*\n(.*?)\n:::\s*$", re.S | re.M)
Q_RE = re.compile(r"^:::(?:q|try)\s+(.*)$", re.M)


def thin_answers(text: str) -> list[tuple[str, str]]:
    """Return (question title, reason) for each thin answer in one lesson."""
    out = []
    qs = [(m.start(), m.group(1)) for m in Q_RE.finditer(text)]
    for m in ANS_RE.finditer(text):
        body = m.group(1)
        lines = [l for l in body.splitlines() if l.strip()]
        title = next((t for pos, t in reversed(qs) if pos < m.start()), "?")
        shows_work = (re.search(r"\*\*Step|\|---|\\begin\{aligned\}|^\s*(-|\d+\.)\s", body, re.M)
                      or len(re.findall(r"^\*\*[^*]+\*\*", body, re.M)) >= 2)
        if "=" not in body:
            continue  # a purely verbal explanation: no working to show
        if len(lines) < MIN_LINES:
            out.append((title, f"{len(lines)} line(s)"))
        elif not shows_work:
            out.append((title, "no visible steps"))
    return out


FORMULA_RE = re.compile(r"^:::formula ([a-z0-9-]+) \| (.*)$", re.M)


def unpractised(text: str) -> list[str]:
    """Titles of result formulas (those with a *Derive it:* line, not *Meaning:* definitions) in the lesson body
    that have no :::try toy problem before the next formula or section heading."""
    qc = text.find("## Quick Check")
    body = text[: qc if qc >= 0 else len(text)]
    starts = [m.start() for m in FORMULA_RE.finditer(body)]
    out = []
    for m in FORMULA_RE.finditer(body):
        end = body.find("\n:::", m.end())
        if "*Derive it:*" not in body[m.end(): end]:
            continue
        nxt = [p for p in starts if p > m.start()] + [p for p in [body.find("\n## ", m.end())] if p >= 0] + [len(body)]
        if not re.search(r"^:::try ", body[m.end(): min(nxt)], re.M):
            out.append(m.group(2))
    return out


def lint(filter_text: str | None = None) -> int:
    total = 0
    for path in sorted(config.LESSONS_DIR.glob("*.md")):
        if filter_text and filter_text not in path.name:
            continue
        bad = thin_answers(path.read_text(encoding="utf-8"))
        n = len(ANS_RE.findall(path.read_text(encoding="utf-8")))
        if bad:
            total += len(bad)
            print(f"{path.stem}: {len(bad)}/{n} thin")
            for title, why in bad:
                print(f"    - {title[:70]}  ({why})")
    print(f"{total} thin answer(s)")
    missing = 0
    for path in sorted(config.LESSONS_DIR.glob("[0-9]*.md")):
        if filter_text and filter_text not in path.name:
            continue
        for title in unpractised(path.read_text(encoding="utf-8")):
            missing += 1
            print(f"{path.stem}: formula without a Try-it problem: {title}")
    print(f"{missing} formula(s) without a Try-it problem (add a :::try toy problem right after the formula)")
    total += missing
    bare = unworked.unreviewed(config.LESSONS_DIR, filter_text)
    for slug, line, math in bare:
        print(f"{slug}:{line}: result without working: ${math[:80]}$")
    print(f"{len(bare)} unreviewed result(s) without working "
          "(add a :::work box or the steps; if it is fine as is, run: lint --accept)")
    early = [] if filter_text else order.unreviewed(config.LESSONS_DIR)
    for slug, line, concept, text in early:
        print(f"{slug}:{line}: '{concept}' used before its lesson: ...{text}...")
    print(f"{len(early)} unreviewed forward reference(s) "
          "(add a pointer such as '(lesson X.Y)' or a one-line definition; if it is fine as is, run: lint --accept)")
    return total + len(bare) + len(early)
