import { useEffect, useMemo, useRef, useState } from "react";
import { Link, useLocation } from "react-router-dom";
import { Lightbulb, Lock, Sigma, X } from "lucide-react";
import { course, findLesson, lessonPath } from "../course";
import { formulaById, formulas, usePocket } from "../formulas";
import { useMediaQuery, useStoredBoolean } from "../hooks";
import { renderMath } from "../math";
import { storageKey } from "../site";
import type { Formula } from "../types";

/** Formulas grouped by chapter, in reading order (only chapters that have any). */
const groups = course.chapters
  .map((ch) => ({
    title: ch.title,
    items: ch.lessons.flatMap((slug) => formulas.filter((f) => f.lesson === slug)),
  }))
  .filter((g) => g.items.length > 0);

function lessonLabel(f: Formula): string {
  const l = findLesson(f.lesson);
  return l ? `${l.number} ${l.title}` : f.lesson;
}

/**
 * Floating "formula pocket": a round button at the bottom right of every page that opens the
 * formulas the reader has collected so far. Uncollected ones show as locked cards with their
 * name and the lesson that unlocks them; "Show all" reveals everything (for exam-eve revision)
 * without changing what has been collected.
 */
export function FormulaPocket() {
  const { ids, last } = usePocket();
  const [open, setOpen] = useState(false);
  const [showAll, toggleShowAll] = useStoredBoolean(storageKey("pocket-show-all"));
  const [toast, setToast] = useState<string | null>(null);
  const [hints, setHints] = useState<ReadonlySet<string>>(new Set());
  const toggleHint = (id: string) =>
    setHints((h) => {
      const next = new Set(h);
      if (!next.delete(id)) next.add(id);
      return next;
    });
  const isPhone = useMediaQuery("(max-width: 640px)");
  const panelRef = useRef<HTMLDivElement>(null);
  const fabRef = useRef<HTMLButtonElement>(null);
  const { pathname } = useLocation();

  const total = formulas.length;
  const got = ids.size;

  // "+1" toast for each new collection.
  useEffect(() => {
    if (!last) return;
    const f = formulaById.get(last.id);
    if (!f) return;
    setToast(f.title);
    const t = window.setTimeout(() => setToast(null), 2600);
    return () => window.clearTimeout(t);
  }, [last]);

  // Render the formulas, then shrink any display formula that is wider than its card so the
  // whole formula is visible (down to 60% size; past that it scrolls sideways).
  useEffect(() => {
    if (!open) return;
    renderMath(panelRef.current);
    panelRef.current?.querySelectorAll<HTMLElement>(".pocket-card-body .math.display").forEach((el) => {
      el.style.fontSize = "";
      const inner = el.querySelector<HTMLElement>(".katex");
      if (!inner) return;
      const ratio = el.clientWidth / inner.scrollWidth;
      if (ratio < 1) el.style.fontSize = `${Math.max(0.6, ratio * 0.97) * 0.9}em`;
    });
  }, [open, ids, showAll, hints, isPhone]);

  // Close on Escape, on navigation, and (on larger screens) on a click outside.
  useEffect(() => setOpen(false), [pathname]);
  useEffect(() => {
    if (!open) return;
    const onKey = (e: KeyboardEvent) => {
      if (e.key === "Escape") {
        setOpen(false);
        fabRef.current?.focus();
      }
    };
    const onDown = (e: PointerEvent) => {
      const t = e.target as Node;
      if (!panelRef.current?.contains(t) && !fabRef.current?.contains(t)) setOpen(false);
    };
    window.addEventListener("keydown", onKey);
    window.addEventListener("pointerdown", onDown);
    if (isPhone) document.body.style.overflow = "hidden";
    return () => {
      window.removeEventListener("keydown", onKey);
      window.removeEventListener("pointerdown", onDown);
      document.body.style.overflow = "";
    };
  }, [open, isPhone]);

  const stats = useMemo(() => groups.map((g) => g.items.filter((f) => ids.has(f.id)).length), [ids]);

  if (total === 0) return null;

  return (
    <>
      {open && isPhone && <div className="pocket-backdrop" aria-hidden="true" />}
      {open && (
        <div ref={panelRef} className="pocket-panel" role="dialog" aria-label="Formula pocket">
          <div className="pocket-head">
            <div className="pocket-titlerow">
              <Sigma className="icon" size={18} aria-hidden="true" />
              <h2>Formula pocket</h2>
              <button type="button" className="icon-btn" onClick={() => setOpen(false)} aria-label="Close formula pocket">
                <X size={18} aria-hidden="true" />
              </button>
            </div>
            <div className="pocket-progress">
              <span>
                <strong>{got}</strong> of {total} collected
              </span>
              <button type="button" className="pocket-toggle" aria-pressed={showAll} onClick={toggleShowAll}>
                {showAll ? "Showing all" : "Show all"}
              </button>
            </div>
            <div className="pocket-bar" aria-hidden="true">
              <span style={{ width: `${(100 * got) / total}%` }} />
            </div>
          </div>
          <div className="pocket-body">
            {got === 0 && !showAll && (
              <p className="pocket-empty">
                Empty for now. Every formula box you read in a lesson drops in here, so this sheet only ever holds
                formulas you have already seen derived.
              </p>
            )}
            {groups.map((g, gi) => {
              const visible = (f: Formula) => ids.has(f.id) || showAll;
              // A chapter with nothing collected yet is a single locked line, not a list of cards.
              if (!g.items.some(visible)) {
                const first = findLesson(g.items[0].lesson);
                return (
                  <section key={g.title} className="pocket-group">
                    <div className="pocket-lockedchapter">
                      <Lock className="icon" size={14} aria-hidden="true" />
                      <span className="pocket-lc-title">{g.title}</span>
                      <Link className="pocket-chip" to={lessonPath(g.items[0].lesson)} title={first ? `Starts in ${first.number} ${first.title}` : undefined}>
                        {stats[gi]}/{g.items.length}
                      </Link>
                    </div>
                  </section>
                );
              }
              return (
                <section key={g.title} className="pocket-group">
                  <h3>
                    <span>{g.title}</span>
                    <span className="pocket-count">
                      {stats[gi]}/{g.items.length}
                    </span>
                  </h3>
                  {g.items.map((f) =>
                    visible(f) ? (
                      <article key={f.id} className={`pocket-card${ids.has(f.id) ? "" : " peeked"}`}>
                        <div className="pocket-card-title">
                          <span className="pocket-name" dangerouslySetInnerHTML={{ __html: f.title }} />
                          {f.derive && (
                            <button
                              type="button"
                              className="pocket-icon"
                              aria-expanded={hints.has(f.id)}
                              aria-label={f.hintLabel === "Meaning" ? "What it means" : "How to derive it"}
                              title={f.hintLabel === "Meaning" ? "What it means" : "How to derive it"}
                              onClick={() => toggleHint(f.id)}
                            >
                              <Lightbulb size={15} aria-hidden="true" />
                            </button>
                          )}
                          <Link className="pocket-chip" to={`${lessonPath(f.lesson)}#f-${f.id}`} title={`Open in ${lessonLabel(f)}`}>
                            {findLesson(f.lesson)?.number ?? "lesson"}
                          </Link>
                        </div>
                        <div className="pocket-card-body" dangerouslySetInnerHTML={{ __html: f.html }} />
                        {hints.has(f.id) && (
                          <p className="pocket-derive">
                            <strong>{f.hintLabel || "Derive it"}:</strong> <span dangerouslySetInnerHTML={{ __html: f.derive }} />
                          </p>
                        )}
                      </article>
                    ) : (
                      <div key={f.id} className="pocket-lockedrow">
                        <Lock className="icon" size={13} aria-hidden="true" />
                        <span className="pocket-name" dangerouslySetInnerHTML={{ __html: f.title }} />
                        <Link className="pocket-chip" to={lessonPath(f.lesson)} title={`Unlocks in ${lessonLabel(f)}`}>
                          {findLesson(f.lesson)?.number ?? "lesson"}
                        </Link>
                      </div>
                    ),
                  )}
                </section>
              );
            })}
          </div>
        </div>
      )}
      {toast && !open && (
        <div className="pocket-toast" role="status">
          <span className="pocket-plus">+1</span>
          <span dangerouslySetInnerHTML={{ __html: toast }} />
        </div>
      )}
      <button
        ref={fabRef}
        type="button"
        className={`pocket-fab${toast ? " bump" : ""}`}
        onClick={() => setOpen((o) => !o)}
        aria-expanded={open}
        aria-label={`Formula pocket: ${got} of ${total} formulas collected`}
        title="Formula pocket"
      >
        <Sigma size={22} aria-hidden="true" />
        <span className="pocket-badge">
          {got}/{total}
        </span>
      </button>
    </>
  );
}
