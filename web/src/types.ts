/** Shape of web/src/data/lessons.json, written by `python tools/sitegen.py export`. */

export interface SiteInfo {
  title: string;        // browser tab title and home heading
  brand: string;        // short name shown in the top bar
  storagePrefix: string; // namespace for localStorage keys
  description?: string;
  repoUrl?: string;      // GitHub repository; when set, a "GitHub" button appears in the top bar
}

export interface TocEntry {
  level: 2 | 3;
  id: string;
  html: string;
}

export interface Lesson {
  slug: string;
  number: string;
  title: string;
  chapter: string;
  syllabus: string;
  minutes: number;
  html: string;
  toc: TocEntry[];
}

/** A collectable formula (a :::formula block in a lesson), shown in the formula pocket. */
export interface Formula {
  id: string;
  title: string;  // inline HTML
  html: string;   // the formula itself (the block body without its "Derive it" line)
  derive: string; // inline HTML hint: how to derive it, or what a definition means (may be empty)
  hintLabel: string; // "Derive it" or "Meaning"
  lesson: string; // slug of the lesson that teaches it
}

export interface Chapter {
  title: string;
  lessons: string[];
}

export interface CourseData {
  site: SiteInfo;
  courseTitle: string;
  intro: {
    beforeRoadmap: string;
    afterRoadmap: string;
    toc: TocEntry[];
  };
  chapters: Chapter[];
  lessons: Lesson[];
  formulas?: Formula[];
}
