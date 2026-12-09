"""Writes every Pre-Calc unit's content files from the u*.py sources in this folder.
Run: python3 scripts/content-src/make.py   (needs sympy: pip install sympy; the sources check answers with it)

Each source module defines:
  DIR      content folder name
  DECKS    [(deck, intro, [(section, intro, [(term, definition, hook, (question, right, [(wrong, why)] * 3, explanation))])])]
  GUIDE    {"flows": [...], "tables": [...], "cheat": [...]}   (flows are worked examples, step by step)
  SETS     [(name, [mcq, ...])]                           practice multiple choice; mcq = (topic, stem, right, [(wrong, why)] * 3, worked)
  WORK     [(id, title, stem, [(k, prompt, model, accept_or_None)])]   show-your-work problems
  BANK     [mcq, ...]                                     hidden midterm bank (the mock draws from it)
  WATCH    markdown text for watch.md
Math is written with ^ for powers (x^2y = x²y, x^(m+n), x^-3, x^(2/3); a bare exponent is digits or one letter) and _ for numeric log bases (log_2); this script
turns them into Unicode so they show on any phone."""
import importlib, json, os, random, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "../../content")
sys.path.insert(0, HERE)
from review import CHEAT, MISSED, STYLE  # noqa: E402

SUP = dict(zip("0123456789+-−()=/abcdefghijklmnoprstuvwxyzABDEGHIJKLMNOPRTUVW·.",
               "⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻⁻⁽⁾⁼ᐟᵃᵇᶜᵈᵉᶠᵍʰⁱʲᵏˡᵐⁿᵒᵖʳˢᵗᵘᵛʷˣʸᶻᴬᴮᴰᴱᴳᴴᴵᴶᴷᴸᴹᴺᴼᴾᴿᵀᵁⱽᵂ˙˙"))
SUB = dict(zip("0123456789", "₀₁₂₃₄₅₆₇₈₉"))


def sup(t):
    out = "".join(SUP.get(ch, "") for ch in t)
    assert len(out) == len(t), f"no superscript for {t!r}"
    return out


def M(s):
    """x^2 -> x², x^(m+n) -> xᵐ⁺ⁿ, x^-3 -> x⁻³, log_2 -> log₂. Spaces inside ^( ) are dropped."""
    if not isinstance(s, str):
        return s
    def rep(m):
        t = m.group(1)
        if t.startswith("("):
            depth, j = 0, 0
            for j, ch in enumerate(t):
                depth += ch == "("; depth -= ch == ")"
                if depth == 0: break
            return sup(t[1:j].replace(" ", "")) + t[j + 1:]
        return sup(t)
    s = re.sub(r"\^(\((?:[^()]|\([^()]*\))*\)|[-−]?[0-9]+|[-−]?[a-z])", rep, s)
    s = re.sub(r"_([0-9]+)", lambda m: "".join(SUB[c] for c in m.group(1)), s)
    assert "^" not in s, s
    return s


def MM(x):
    if isinstance(x, str): return M(x)
    if isinstance(x, list): return [MM(v) for v in x]
    if isinstance(x, tuple): return tuple(MM(v) for v in x)
    if isinstance(x, dict): return {k: MM(v) for k, v in x.items()}
    return x


BAD = []


def check_choices(where, right, wrongs, strict=False):
    rl, wl = len(right), [len(w[0]) for w in wrongs]
    if strict and not (rl < max(wl) <= max(1.6 * rl, rl + 15)): BAD.append(f"{where}: bank lengths need right < longest wrong <= max(1.6x, +15): {right!r} {[w[0] for w in wrongs]}")
    if not (rl <= max(wl)): BAD.append(f"{where}: right answer is the longest: {right!r} vs {[w[0] for w in wrongs]}")
    if len({right, *[w[0] for w in wrongs]}) != 1 + len(wrongs): BAD.append(f"{where}: repeated choice {right!r} {[w[0] for w in wrongs]}")
    if not all(w[1] for w in wrongs): BAD.append(f"{where}: a wrong choice has no why")


def mcqs(items, prefix, seed, strict=False, decks=None):
    order = ([0, 1, 2, 3] * len(items))[:len(items)]
    random.Random(seed).shuffle(order)
    out = []
    for i, (topic, stem, right, wrongs, exp) in enumerate(items):
        stem, right, wrongs, exp = MM((stem, right, wrongs, exp))
        check_choices(f"{prefix}{i + 1} ({stem[:50]})", right, wrongs, strict)
        t = order[i]
        opts = [w[0] for w in wrongs]; why = [w[1] for w in wrongs]
        opts.insert(t, right); why.insert(t, "")
        q = {"id": f"{prefix}{i + 1}", "type": "mcq", "skill": topic, "topic": topic, "stem": stem,
             "options": opts, "ans": t, "exp": exp, "why": why}
        if decks is not None:
            # A deck-tagged bank (Unit 4) feeds the midterm's "decks" filter: every topic needs a deck, and no
            # question on the midterm decks may be about logs (David, Dec 9: logs are not on the midterm).
            assert topic in decks, f"{prefix}{i + 1}: topic {topic!r} has no deck in BANK_DECK"
            q["deck"] = decks[topic]
            text = " ".join([stem, exp] + opts + why)
            if re.search(r"\blog(?!istic)|\bln\b", text, re.I): BAD.append(f"{prefix}{i + 1}: a midterm bank question mentions logs: {stem}")
        out.append(q)
    return out


def build(mod):
    U = importlib.import_module(mod)
    root = os.path.join(ROOT, U.DIR)
    os.makedirs(root, exist_ok=True)
    md, asks, seen = [], {}, set()
    for d, (deck, dintro, secs) in enumerate(U.DECKS, 1):
        md += [f"# Deck {d}: {M(deck)}", "", f"> {M(dintro)}", ""]
        for sname, sintro, cards in secs:
            md += [f"## {M(sname)}", "", f"> {M(sintro)}", "", "| Term | Definition | Hook |", "|---|---|---|"]
            for term, dfn, hook, (q, right, wrongs, exp) in cards:
                term, dfn, hook, q, right, wrongs, exp = MM((term, dfn, hook, q, right, wrongs, exp))
                assert term not in seen, f"repeated term {term}"; seen.add(term)
                base = term.split(" (")[0].lower()
                if base in dfn.lower(): BAD.append(f"definition repeats its term: {term}")
                check_choices(f"card {term}", right, wrongs)
                cell = lambda s: s.replace("|", "∣")
                md.append(f"| {cell(term)} | {cell(dfn)} | {cell(hook)} |")
                asks[cell(term)] = [{"q": q, "right": right, "wrong": [list(w) for w in wrongs], "exp": exp}]
            md.append("")
    open(os.path.join(root, "cards.md"), "w").write("\n".join(md))
    json.dump(asks, open(os.path.join(root, "asks.json"), "w"), indent=1, ensure_ascii=False)
    guide = dict(U.GUIDE)
    if U.DIR in CHEAT: guide["cheat"] = CHEAT[U.DIR]
    json.dump(MM(guide), open(os.path.join(root, "guide.json"), "w"), indent=1, ensure_ascii=False)
    json.dump([], open(os.path.join(root, "scenarios.json"), "w"))
    open(os.path.join(root, "watch.md"), "w").write(M(U.WATCH))
    tips = ["Work it on paper first, then pick. The wrong choices are real mistakes, so a guess that \"looks right\" often is one.",
            "After you answer, read the worked solution even if you were right: it shows the fastest clean method."]
    secs = []
    for n, (name, items) in enumerate(getattr(U, "SETS", []), 1):
        secs.append({"name": name, "mode": "practice", "tips": tips, "questions": mcqs(items, f"{U.KEY}{n}-", 700 + n)})
    frq = lambda items: [MM({"id": qid, "type": "frq", "topic": title, "title": title, "stem": stem, "data": [],
                             "parts": [dict({"k": k, "prompt": p, "model": m}, **({"accept": a} if a else {})) for k, p, m, a in parts]})
                         for qid, title, stem, parts in items]
    if U.DIR in MISSED:
        note, items = MISSED[U.DIR]
        secs.insert(0, {"name": "You missed this before", "mode": "practice",
                        "tips": [M(note), "Work each one on paper, then open the worked solution and mark yourself."], "questions": frq(items)})
    work = list(getattr(U, "WORK", None) or []) + STYLE.get(U.DIR, [])
    if work:
        qs = frq(work)
        secs.append({"name": "Show your work", "mode": "practice",
                     "tips": ["Write every step on paper, as you would on the test, then open the worked solution and mark yourself.",
                              "Parts with a single number or short answer check themselves when you type it."], "questions": qs})
    if getattr(U, "MOCK", None):
        secs.append({"name": "Unit test practice", "mode": "exam", "exam": "Mock test",
                     "examTips": ["Treat this like the real test: Timer on, no notes, paper and a calculator.", "Then use Retest Missed Questions."],
                     "tips": tips, "questions": mcqs(U.MOCK, f"{U.KEY}M-", 790)})
    json.dump({"sections": secs}, open(os.path.join(root, "practice.json"), "w"), indent=1, ensure_ascii=False)
    if getattr(U, "BANK", None):
        json.dump({"sections": [{"name": "Midterm bank", "mode": "bank", "tips": [], "questions": mcqs(U.BANK, f"{U.KEY}B-", 900, True, getattr(U, "BANK_DECK", None))}]},
                  open(os.path.join(root, "bank.json"), "w"), indent=1, ensure_ascii=False)
    print(f"{U.DIR}: {len(seen)} cards, " + ", ".join(f"{s['name']} {len(s['questions'])}" for s in secs) + f", bank {len(getattr(U, 'BANK', []))}")


if __name__ == "__main__":
    for m in (sys.argv[1:] or ["u0", "u1", "u2", "u3", "u4"]):
        build(m)
    if BAD:
        print("\n".join(BAD)); sys.exit(1)
