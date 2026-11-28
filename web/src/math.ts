import katex from "katex";

/** Render every not-yet-rendered TeX span (written by the exporter as .math[data-tex]) under root. */
export function renderMath(root: ParentNode | null | undefined): void {
  root?.querySelectorAll<HTMLElement>(".math[data-tex]").forEach((el) => {
    if (el.dataset.done) return;
    try {
      katex.render(el.dataset.tex ?? "", el, { displayMode: el.classList.contains("display"), throwOnError: true });
      el.dataset.done = "1";
    } catch {
      el.classList.add("math-error");
      el.dataset.done = "err";
    }
  });
}

/**
 * Shrink display formulas under root that are wider than their box, down to `min` of their size,
 * so the whole formula (including the "why" notes beside each step) stays visible. A formula that
 * is still too wide keeps scrolling sideways and gets the `math-scrolls` class (a fade edge).
 * Hidden formulas (inside a closed answer) have no width yet and are skipped; call again on open.
 */
export function fitDisplayMath(root: ParentNode | null | undefined, selector = ".math.display", min = 0.8, base = 1): void {
  root?.querySelectorAll<HTMLElement>(selector).forEach((el) => {
    const inner = el.querySelector<HTMLElement>(".katex");
    if (!inner || el.clientWidth === 0) return;
    el.style.fontSize = base === 1 ? "" : `${base}em`;
    el.classList.remove("math-scrolls");
    const ratio = el.clientWidth / inner.scrollWidth;
    if (ratio < 1) el.style.fontSize = `${Math.max(min, ratio * 0.97) * base}em`;
    el.classList.toggle("math-scrolls", el.scrollWidth > el.clientWidth + 1);
  });
}
