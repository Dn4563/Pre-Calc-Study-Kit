# How David wants new units built

These apply to every new unit in this kit, and to any rework of an old one. This is a math course: applied questions make you do a step (simplify, factor, solve, read a graph), and every wrong choice is a real mistake students make, with a why that names it.

## Learn questions
- Turn on mixed Learn questions for the unit: set `"learnMix": true` on the unit in `content/course.json`.
- Write `asks.json` for the unit with one applied question for every card. Applied questions make you use the idea (for example "Strontium is in group 2. What charge does its ion have?"), not repeat the definition. Every wrong choice gets a `why`, and the right answer is never the longest choice. The build checks this.
- Both kinds of questions stay: Learn picks a definition question or an applied question at random. A missed term comes back 2 or 3 questions later, asked the other way.
- Turn on old unit recall for every unit after the first: set `"recall": true` on the unit in `content/course.json`. Learn then asks at most 1 question from an earlier unit, in about 1 of 3 lessons, never in a deck's first lesson; it never counts against the lesson.
- Reteach, don't just test (David, Dec 8): every rule gets a plain explanation of why it works and a worked example.

## Cards
- One fact per card. Split cards that pack several items together (for example a card per family or per group charge, not one card for four families).
- Definitions should explain the idea in other words, not repeat the term.

## Units
- Current state of every site and unit: see `STATUS.md` in the Study-Hub-by-David repo.
- Content is generated: `python3 scripts/content-src/make.py` writes every unit's files from `scripts/content-src/u*.py` (cards, applied questions, guide, cheat sheet, practice, midterm bank). Answers are checked with sympy where they can be. Edit the `.py` files, not the JSON.
- Math is written with `^` in the sources and turned into Unicode (x², x⁻³, x²ᐟ³) by `make.py`, so it shows on any phone.
- The Formula sheet is its own part (`unit-00-formulas`); its cheat sheet is the printable all-units formula sheet. It is not in the midterm.

## Sources
- David's Drive: School 2026-27 / Pre-Calc (guided notes and solutions for Units 1–4, homework solutions, the Midterm Review). The notes are All Things Algebra worksheets: don't copy their problems; write our own with the same skills. Keep the teacher's name and email off the site.

## Process
- When David sends material for a test, add its date to that unit in the hub's `courses.json` as `"testDate": "YYYY-MM-DD"`. The hub shows "Test on [date]" until that day, then nothing, and lists the course with the soonest test first. Don't add status labels; the hub no longer shows them.
- Don't invent content. Mark anything not in David's sources VERIFY.
- Run `npm test`, show screenshots and examples, and wait for David's OK before pushing to `main`.
- Keep `STATUS.md` in the Study-Hub-by-David repo up to date after every change. Also tell David in the chat, in a few short lines, what changed, which site and file it is in, and what was updated in `STATUS.md`. He does not read the whole status file.
- Every change pushed to `main` gets an entry in the hub's `news.json` (id, date, `major` or `small`, `course`: a course id, a list of ids, or `all`; a short title and 1–2 plain sentences). Students see it once in a "What's new" pop-up; show David the entries with the screenshots. When a new kit is added, its entry gets `"everyone": true`, so every returning student hears about it, whatever kits they use.
- Before building anything, describe the plan to David in the chat in plain words (what will change, where, and how it will work) and wait for his OK.

## Midterms
- Midterm Wed Dec 16, 8 A.M. (from David). Mock: 25 questions each from Units 1, 2 and 3 and 10 multiple choice from Unit 4 (`"mcPer"` in `content/course.json`).
