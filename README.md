# Pre-Calculus Honors Study Kit by David Noskow

Live site (once Pages is on): https://dn4563.github.io/Pre-Calc-Study-Kit/

Built like the other kits: content files in `content/`, the shared engine in `core/` (copied from Study-Hub-by-David/kit-core), and one built `index.html`. Don't edit `index.html` or the content JSON by hand.

## Change content
Edit `scripts/content-src/u*.py`, then run `python3 scripts/content-src/make.py` (needs `pip install sympy`). It writes each unit's `cards.md`, `asks.json`, `guide.json`, `practice.json`, `bank.json` and `watch.md`.

## Build and test
Node 18 or newer. The first time, run `npm install`. After every change run `npm test`. To update the engine, clone Study-Hub-by-David next to this repo and run `npm run sync-core`.

## Publish
Merge into `main`, then turn on Pages once: Settings → Pages → Deploy from a branch → `main` / `(root)`.

See `CLAUDE.md` for how units should be built.
