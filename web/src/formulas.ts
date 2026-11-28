import { useSyncExternalStore } from "react";
import { course } from "./course";
import { storageKey } from "./site";
import type { Formula } from "./types";

/**
 * The formula pocket: which collectable formulas (:::formula blocks) this reader has met.
 * Kept in localStorage, so it is per browser. `last` is the most recent new collection,
 * used for the "+1" toast on the floating button.
 */
export interface PocketState {
  ids: ReadonlySet<string>;
  last: { id: string; at: number } | null;
}

const KEY = storageKey("formulas-collected");
export const formulas: Formula[] = course.formulas ?? [];
export const formulaById = new Map(formulas.map((f) => [f.id, f]));

function load(): Set<string> {
  try {
    const raw = JSON.parse(localStorage.getItem(KEY) ?? "[]");
    return new Set(Array.isArray(raw) ? raw.filter((id) => formulaById.has(id)) : []);
  } catch {
    return new Set();
  }
}

let state: PocketState = { ids: load(), last: null };
const listeners = new Set<() => void>();
const emit = () => listeners.forEach((fn) => fn());

function subscribe(fn: () => void) {
  listeners.add(fn);
  return () => listeners.delete(fn);
}

/** Another tab collected something: pick it up. */
window.addEventListener("storage", (e) => {
  if (e.key === KEY) {
    state = { ids: load(), last: null };
    emit();
  }
});

export function collectFormula(id: string): void {
  if (state.ids.has(id) || !formulaById.has(id)) return;
  const ids = new Set(state.ids).add(id);
  state = { ids, last: { id, at: Date.now() } };
  try {
    localStorage.setItem(KEY, JSON.stringify([...ids]));
  } catch {
    /* storage full or blocked: keep it for this visit only */
  }
  emit();
}

export function usePocket(): PocketState {
  return useSyncExternalStore(subscribe, () => state);
}
