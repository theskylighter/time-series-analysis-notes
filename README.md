# Time Series Analysis — Study Guide

A study site: Markdown lessons rendered by a React app, with every code example executed by a validator so the output on the page is always real.

## Layout

```
content/
  site.json          title, brand name, storage prefix
  course.json        chapters and lessons (slug, title, syllabus tag) in reading order
  lessons/           one Markdown file per lesson; index.md is the home page
  diagrams/          SVG figures, included in a lesson with <<SVG:name>>
tools/
  sitegen.py         command-line entry point (export | check)
  sitegen/           Markdown renderer, exporter, code validator
web/                 React + TypeScript + Vite app
  e2e/smoke.mjs      browser test (headless Chrome)
  src/data/lessons.json   generated from content/ (not committed)
  src/data/search.json    the search index, generated alongside it (not committed)
```

The site has Ctrl/Cmd+K search (the index is built at export time and loaded on first use) and collapsible `:::deep` walkthroughs; `01_1_anatomy.md` shows the deep-dive syntax.

## Commands

Needs Python 3.10+ and Node 18+. The Python side uses only the standard library.

```bash
python tools/sitegen.py export        # content/ -> web/src/data/lessons.json
cd web && npm install                 # first time only
npm run dev                           # http://localhost:5173
npm run build                         # typecheck + production build into web/dist
npm run e2e                           # browser tests (needs Chrome; starts its own preview server)
python tools/sitegen.py check         # run every code example and compare with its ```output block
python tools/sitegen.py check 01_     # only lessons whose file name contains "01_"
python tools/sitegen.py lint          # thin Quick Check answers + results stated without working + concepts named before their lesson (must print 0, 0, 0)
python tools/sitegen.py lint --accept # after checking each flagged item is fine as is: record it as reviewed
```

After editing a lesson, run `export` again (or restart `npm run dev`).

## Writing a lesson

1. Add `{ "slug", "title", "syllabus" }` to `content/course.json`. Slugs named `NN_M_name` (for example `03_2_loops`) get the number 3.2 in the sidebar.
2. Create `content/lessons/<slug>.md`. See `01_1_anatomy.md` for every supported block.
3. `python tools/sitegen.py check <slug>` if it has code, then check the page in `npm run dev`.

## Deploying (Vercel)

`vercel.json` already runs the export and the web build and serves `web/dist` with single-page-app rewrites. Connect the GitHub repo to a Vercel project and every push to `main` deploys.

**Full working boxes.** `:::work Title` … `:::` renders a collapsed "Full working" box: the formal,
exam-style calculation behind a quick result, kept out of the main flow. Use one wherever a lesson
reads a result off (a table, a shared-shock list, a recursion) without the written steps.

**Try-it problems.** `:::try Question` with a nested `:::ans` … `:::` and a closing `:::` renders a toy
problem with a hidden worked answer. Every result formula (a `:::formula` block with a `*Derive it:*`
line) needs one after it in the same section, usually grouped at the end of the section; `lint` enforces
this. Use small numbers, show each step, and only use ideas taught up to that lesson.
