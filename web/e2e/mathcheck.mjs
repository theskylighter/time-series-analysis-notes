// Visit every lesson (direct load), check KaTeX rendered with no errors and no sideways scroll,
// and optionally screenshot selected slugs.  Usage:
//   BASE=http://localhost:4173 SHOTS=02_2_shock_bookkeeping,index OUT=/tmp/shots node e2e/mathcheck.mjs
import { chromium } from "playwright-core";
import fs from "node:fs";
import path from "node:path";

const BASE = process.env.BASE || "http://localhost:4173";
const OUT = process.env.OUT || "/tmp/shots";
const SHOTS = (process.env.SHOTS || "").split(",").filter(Boolean);
const data = JSON.parse(fs.readFileSync(new URL("../src/data/lessons.json", import.meta.url)));
const slugs = data.lessons.map((l) => l.slug);
fs.mkdirSync(OUT, { recursive: true });

const browser = await chromium.launch({ executablePath: process.env.CHROME_PATH, headless: true });
let bad = 0;
for (const [label, vp] of [["laptop", { width: 1440, height: 900 }], ["phone", { width: 390, height: 844 }]]) {
  const page = await browser.newPage({ viewport: vp });
  for (const slug of ["", ...slugs]) {
    await page.goto(`${BASE}/${slug}`, { waitUntil: "load", timeout: 60000 });
    await page.waitForTimeout(400);
    const r = await page.evaluate(() => ({
      math: document.querySelectorAll(".math").length,
      katex: document.querySelectorAll(".math .katex").length,
      err: document.querySelectorAll(".math-error, .katex-error").length,
      overflow: document.documentElement.scrollWidth > window.innerWidth + 1,
      rawTex: /\$[^$\s][^$]*\\[a-z]+/.test(document.querySelector("main")?.innerText || ""),
    }));
    const problems = [];
    if (r.math !== r.katex) problems.push(`math ${r.math} vs katex ${r.katex}`);
    if (r.err) problems.push(`${r.err} math errors`);
    if (r.overflow) problems.push("horizontal overflow");
    if (r.rawTex) problems.push("raw TeX visible");
    if (problems.length) { bad++; console.log(`FAIL [${label}] /${slug}: ${problems.join("; ")}`); }
    if (SHOTS.includes(slug || "index")) {
      await page.screenshot({ path: path.join(OUT, `${slug || "index"}-${label}.png`), fullPage: label === "laptop" ? false : false });
    }
  }
  await page.close();
}
await browser.close();
console.log(bad ? `${bad} page problems` : "all pages OK");
process.exit(bad ? 1 : 0);
