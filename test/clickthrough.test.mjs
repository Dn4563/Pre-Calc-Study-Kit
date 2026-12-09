// Run with: npm test   (builds first)
import { readFileSync } from "node:fs";
import { JSDOM } from "jsdom";
import { clickthrough } from "../core/test-lib.mjs";
const html = new URL("../index.html", import.meta.url).pathname;
const r = await clickthrough(html).catch((e) => {
  console.error("FAIL: " + e.message);
  process.exit(1);
});

// Pre-Calc midterm scope (David, Dec 9): Unit 4 Decks 1-2 only, so no log question may reach the midterm review,
// quick check, read-first terms or mock (checked over 40 different mocks), or the midterm cheat sheet.
const dom = new JSDOM(readFileSync(html, "utf8"), { url: "https://kit.test/index.html#mid", runScripts: "dangerously", pretendToBeVisual: true, beforeParse: (w) => (w.scrollTo = () => {}) });
const bad = dom.window.eval(`(() => {
  const LOG = /\\blog(?!istic)|\\bln\\b/i, out = [], K = "sk:" + COURSE.id + ":mid:kit";
  const txt = (x) => JSON.stringify(x).split(MIDCFG.scopeNote).join(""); // the "Logs are not on it" note itself is fine
  ALL.filter((c) => c.unit === "u4").forEach((c) => LOG.test(txt(c)) && out.push("card " + c.id));
  for (let i = 0; i < 20; i++) [true, false].forEach((chk) => midBuild(chk).cards.forEach((c) => LOG.test(txt(c)) && out.push("review " + c.id)));
  for (let seed = 1; seed <= 40; seed++) {
    localStorage.setItem(K, JSON.stringify({ mid: { seed: seed } }));
    const m = midData();
    m.practice.sections.forEach((s) => s.questions.forEach((q) => q.unit === "u4" && LOG.test(txt(q)) && out.push("mock " + q.id)));
    let pg = "";
    if (seed === 1) m.cheat.forEach((b) => { pg = b.page || pg; if (/^Unit 4/.test(pg) && LOG.test(txt(b.items || b.rows))) out.push("cheat " + b.title); });
  }
  return [...new Set(out)];
})()`);
if (bad.length) {
  console.error("FAIL: a log question can reach the Pre-Calc midterm: " + bad.slice(0, 8).join(", "));
  process.exit(1);
}
console.log(`PASS: ${r.passed + 1} checks across units ${r.units.join(", ")} (no log question in the midterm review, quick check, 40 mocks or cheat sheet)`);
