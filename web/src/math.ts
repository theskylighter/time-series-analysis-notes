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
