"""Unit 3 midterm bank (30; the mock draws 25) and unit test practice. Skills follow the class Midterm Review items
51-75 (zeros and multiplicity, end behavior, long and synthetic division, the Factor Theorem, rational zeros, all zeros,
writing polynomials from zeros, linear and irreducible quadratic factors, rational function graphs, polynomial and
rational inequalities) plus power functions and Descartes' Rule from the unit notes; numbers are our own.
Answers are checked with sympy below."""
from sympy import I, Rational as R, div, expand, factor, simplify, solve, sqrt, symbols, limit, oo, Poly

x = symbols("x")

BANK = [
 ("Multiplicity", "f(x) = x^3 + 6x^2 + 9x. What are its zeros?", "0, and −3 (multiplicity 2)", [("0, and 3 (multiplicity 2)", "(x + 3)^2 = 0 gives −3."), ("0, 3, −3", "x^2 + 6x + 9 is a perfect square, not x^2 − 9."), ("0, and −3, each with multiplicity 2", "x appears once; only (x + 3) is squared.")],
  "x(x^2 + 6x + 9) = x(x + 3)^2."),
 ("End behavior", "Describe the end behavior of f(x) = −x^4 + 2x^3 + x^2.", "Both ends go down", [("Both ends go up", "The negative leading coefficient sends both ends down."), ("Left end up, right end down", "Even degree: the ends match."), ("Left end down, right end up", "Even degree: the ends match.")],
  "Leading term −x^4: even degree, negative."),
 ("Division", "(2x^3 + 3x^2 − 4) ÷ (x^2 + x − 1) = ?", "2x + 1 + (x − 3)/(x^2 + x − 1)", [("2x + 1", "There's a remainder, x − 3."), ("2x + 1 − (3x + 3)/(x^2 + x − 1)", "0 − (−2x) = +2x: subtracting a negative adds."), ("2x + 1 + (x − 5)/(x^2 + x − 1)", "−4 − (−1) = −3.")],
  "2x·(x^2 + x − 1) leaves x^2 + 2x − 4; 1·(x^2 + x − 1) leaves x − 3."),
 ("Division", "(3x^4 − 2x^2 + x − 6) ÷ (x + 1) = ?", "3x^3 − 3x^2 + x − 6/(x + 1)", [("3x^3 + 3x^2 + x + 2 − 4/(x + 1)", "x + 1 puts −1 in the box."), ("3x^2 − 5x + 6 − 12/(x + 1)", "Write 0 for the missing x^3 term."), ("3x^3 − 3x^2 + x − 6", "−6 is the remainder: it goes over x + 1.")],
  "Row 3, 0, −2, 1, −6, box −1: 3, −3, 1, 0 | −6."),
 ("Remainder Theorem", "Find the remainder when f(x) = 2x^3 − x^2 + 3x − 7 is divided by x − 3.", "47", [("−79", "x − 3 means c = 3, not −3."), ("65", "−x^2 at 3 is −9, not +9."), ("47/(x − 3)", "The remainder itself is f(3) = 47; no fraction.")],
  "f(3) = 54 − 9 + 9 − 7 = 47."),
 ("Factor Theorem", "Is x − 4 a factor of f(x) = x^3 − 3x^2 − 6x + 8?", "Yes: f(4) = 0", [("No: f(−4) = −80", "For x − 4, test c = 4, not −4."), ("No: f(4) = 8", "64 − 48 − 24 + 8 = 0."), ("Yes: f(−4) = 0", "f(−4) = −80; test c = 4.")],
  "f(4) = 64 − 48 − 24 + 8 = 0."),
 ("Factor Theorem", "x + 1 is a factor of f(x) = x^3 + 2x^2 − 5x − 6. Factor f completely.", "(x + 1)(x − 2)(x + 3)", [("(x + 1)(x + 2)(x − 3)", "The quotient is x^2 + x − 6 = (x − 2)(x + 3)."), ("(x + 1)(x^2 + x − 6)", "Factor the quadratic too."), ("(x + 1)(x − 1)(x − 2)(x + 3)", "Degree 3 means three linear factors.")],
  "Box −1: 1, 1, −6 | 0. x^2 + x − 6 = (x + 3)(x − 2)."),
 ("Rational zeros", "Which is NOT a possible rational zero of f(x) = 4x^3 − x^2 + 9?", "4/3", [("9/4", "p = 9 over q = 4: allowed."), ("−3/4", "p = 3, q = 4: allowed."), ("−9/2", "p = 9, q = 2: allowed.")],
  "p must divide 9 and q must divide 4: 4 isn't a factor of 9."),
 ("All zeros", "Find all zeros of f(x) = x^3 − x^2 − 10x − 8.", "−1, −2, 4", [("1, 2, −4", "f(1) = 1 − 1 − 10 − 8 = −18, not 0."), ("−1, 2, −4", "x^2 − 2x − 8 = (x − 4)(x + 2)."), ("−1, −2, 4, and 8", "A cubic has 3 zeros; 8 is only a candidate.")],
  "f(−1) = 0; box −1: 1, −2, −8 | 0; (x − 4)(x + 2)."),
 ("All zeros", "Find all zeros of f(x) = x^3 − 2x^2 + 4x − 8.", "2, 2i, −2i", [("2, 2, −2", "x^2 + 4 = 0 gives ±2i, not ±2."), ("2, 4i, −4i", "√(−4) = 2i."), ("2, and no other zeros", "Degree 3 means three complex zeros; x^2 + 4 gives ±2i.")],
  "Group: x^2(x − 2) + 4(x − 2) = (x − 2)(x^2 + 4)."),
 ("All zeros", "x = 3 is a zero of f(x) = 2x^3 − 5x^2 − 4x + 3. Find all zeros.", "3, 1/2, −1", [("3, −1/2, 1", "2x^2 + x − 1 = (2x − 1)(x + 1)."), ("3, 2, −1", "2x − 1 = 0 gives 1/2."), ("3, 1/2, −1, 0", "Degree 3: only three zeros.")],
  "Box 3: 2, 1, −1 | 0. (2x − 1)(x + 1)."),
 ("Writing polynomials", "Least-degree polynomial with integer coefficients and zeros 2 and 3 − √2?", "x^3 − 8x^2 + 19x − 14", [("x^2 − 6x + 7", "Include the zero 2."), ("(x − 2)(x^2 − 6x + 11)", "(x − 3)^2 − 2 = x^2 − 6x + 7, not + 11."), ("x^3 − 4x^2 − 5x + 14", "The zero 2 gives (x − 2), not (x + 2).")],
  "(x − 3)^2 − 2 = x^2 − 6x + 7; times (x − 2)."),
 ("Writing polynomials", "Least-degree polynomial with real coefficients and zeros −1 and 1 + i?", "x^3 − x^2 + 2", [("x^2 − 2x + 2", "Include the zero −1."), ("x^3 − 3x^2 + 4x − 2", "The zero −1 gives (x + 1)."), ("x^3 + 3x^2 + 4x + 2", "1 ± i gives (x − 1)^2 + 1 = x^2 − 2x + 2.")],
  "(x + 1)(x^2 − 2x + 2) = x^3 − x^2 + 2."),
 ("Irreducible factors", "Factor f(x) = x^3 − 3x^2 + 4x − 12 into linear and irreducible quadratic factors.", "(x − 3)(x^2 + 4)", [("(x − 3)(x − 2)(x + 2)", "x^2 + 4 is a sum: it has no real factors."), ("(x + 3)(x^2 + 4)", "The zero is 3: (x − 3)."), ("(x − 3)(x + 2)^2", "(x + 2)^2 = x^2 + 4x + 4.")],
  "x^2(x − 3) + 4(x − 3)."),
 ("Descartes", "f(x) = x^5 − 2x^3 + x^2 − 4. Possible numbers of positive and negative real zeros?", "Positive: 3 or 1; negative: 2 or 0", [("Positive: 3; negative: 2", "Each count can drop by 2."), ("Positive: 2 or 0; negative: 3 or 1", "f(x) has 3 changes; f(−x) has 2."), ("Positive: 3 or 1; negative: 3, 1 or 0", "f(−x) = −x^5 + 2x^3 + x^2 − 4 has 2 changes.")],
  "f: + − + − (3). f(−x): − + + − (2)."),
 ("Complex zeros", "A degree 4 polynomial with real coefficients has zeros 3 (multiplicity 2) and 1 − 2i. List all its zeros.", "3, 3, 1 − 2i, 1 + 2i", [("3, 1 − 2i, 1 + 2i", "3 counts twice."), ("3, 3, 1 − 2i, −1 + 2i", "Only the sign of the i part changes."), ("3, −3, 1 − 2i, 1 + 2i", "A repeated zero repeats; it doesn't flip sign.")],
  "Multiplicity 2 plus the conjugate pair: 4 zeros."),
 ("Rational functions", "f(x) = (x + 2)/(x^2 − x − 6). Which describes it?", "Hole at x = −2; VA x = 3; HA y = 0", [("VA x = −2 and x = 3; HA y = 0", "x + 2 cancels: a hole, not an asymptote."), ("Hole at x = −2; VA x = 3; no horizontal asymptote", "The bottom has the bigger degree: y = 0."), ("Hole at x = 3; VA x = −2; HA y = 0", "The canceled factor is x + 2.")],
  "(x + 2)/((x − 3)(x + 2)) = 1/(x − 3)."),
 ("Rational functions", "f(x) = (x^2 − 9)/(x^2 − 2x − 3). Where is the hole?", "(3, 3/2)", [("(3, 0)", "Plug 3 into the simplified (x + 3)/(x + 1)."), ("(−1, 3/2)", "x = −1 is the vertical asymptote."), ("(3, 6)", "Divide by x + 1 = 4 too: 6/4 = 3/2.")],
  "(x − 3)(x + 3)/((x − 3)(x + 1)) = (x + 3)/(x + 1); at x = 3: 6/4."),
 ("Rational functions", "f(x) = (x − 3)/(x^2 − x − 2). As x → 2 from the left, f(x) → ?", "∞", [("−∞", "Left of 2, x − 2 < 0 and x − 3 < 0: the signs cancel."), ("0", "The bottom → 0 while the top → −1: it blows up."), ("−1/3", "That's the top over x + 1 only; x − 2 → 0.")],
  "(x − 3)/((x − 2)(x + 1)). Near 2⁻: (−1)/((small −)(3)) → +∞."),
 ("Rational functions", "f(x) = (3x^2 − 5)/(2x^2 + x). Horizontal asymptote?", "y = 3/2", [("y = 0", "Equal degrees: divide the leading coefficients."), ("y = −5", "Use leading coefficients, not constants."), ("y = 3/2 and y = 0", "A rational function has at most one horizontal asymptote.")],
  "3/2."),
 ("Rational functions", "f(x) = (2x^2 − x + 3)/(x − 1). Slant asymptote?", "y = 2x + 1", [("y = 2x − 3", "Dividing by x − 1 puts +1 in the box."), ("y = 2", "Degrees 2 and 1: slanted, not flat."), ("y = 2x + 1 + 4/(x − 1)", "The asymptote drops the remainder.")],
  "Box 1: 2, 1 | 4."),
 ("Rational functions", "What is the domain of f(x) = √(x + 3)/(x^2 − 4)?", "[−3, −2) ∪ (−2, 2) ∪ (2, ∞)", [("[−3, ∞)", "x = ±2 make the bottom 0."), ("(−3, 2) ∪ (2, ∞)", "x = −3 gives √0 = 0, which is allowed; x = −2 is out."), ("(−∞, −3) ∪ (−3, −2) ∪ (−2, 2) ∪ (2, ∞)", "√(x + 3) is undefined for x < −3, and x = −3 is allowed.")],
  "x + 3 ≥ 0 → x ≥ −3; x^2 − 4 ≠ 0 → x ≠ ±2."),
 ("Rational functions", "f(x) = (x^2 − 4)/(x^2 + x − 2). What are its x-intercepts?", "(2, 0) only", [("(2, 0) and (−2, 0)", "x + 2 cancels: −2 is a hole."), ("(1, 0) and (−2, 0)", "Zeros of the bottom aren't intercepts."), ("(−2, 0) only", "−2 is the hole; 2 is the intercept.")],
  "(x − 2)(x + 2)/((x + 2)(x − 1)) = (x − 2)/(x − 1)."),
 ("Inequalities", "Solve 2x^2 + 5x ≥ 3.", "(−∞, −3] ∪ [1/2, ∞)", [("[−3, 1/2] (between the zeros)", "Test 0: 0 ≥ 3 is false, so the middle is out."), ("(−∞, −3) ∪ (1/2, ∞)", "≥ includes the zeros."), ("(−∞, −5/2] ∪ [0, ∞)", "Move 3 over first: 2x^2 + 5x − 3 = 0, not 2x^2 + 5x = 0.")],
  "2x^2 + 5x − 3 = (2x − 1)(x + 3) ≥ 0. Zeros −3 and 1/2; test 0: false. Outside, with endpoints."),
 ("Inequalities", "Solve x^3 − 16x < 0.", "(−∞, −4) ∪ (0, 4)", [("(−4, 0) ∪ (4, ∞)", "Those intervals are positive."), ("(−4, 4)", "0 is a critical number too; test −1: positive."), ("(−∞, −16) ∪ (0, 16)", "x^2 = 16 gives ±4, not ±16.")],
  "x(x − 4)(x + 4): signs − + − +."),
 ("Inequalities", "Solve (x + 4)/(x − 2) ≥ 0.", "(−∞, −4] ∪ (2, ∞)", [("(−∞, −4] ∪ [2, ∞)", "x = 2 makes the bottom 0: never include it."), ("[−4, 2)", "Test 0: 4/(−2) < 0, so the middle fails."), ("x ≥ −4 (multiplying by x − 2)", "Multiplying by x − 2 ignores that it can be negative.")],
  "Critical −4, 2; signs + − +."),
 ("Power functions", "What are the domain and range of f(x) = −2x^(2/3)?", "Domain all reals; range (−∞, 0]", [("Domain [0, ∞); range (−∞, 0]", "The root is a cube root (odd), so negatives work."), ("Domain all reals; range all reals", "(∛x)^2 ≥ 0, so −2 times it is ≤ 0."), ("Domain all reals; range [0, ∞)", "−2 flips it below the axis.")],
  "x^(2/3) = (∛x)^2 ≥ 0."),
 ("Power functions", "f(x) = −3x^−2 + 1. What does f(x) do as x → 0 and as x → ∞?", "−∞ near 0; 1 as x → ∞", [("∞ near 0; 1 as x → ∞", "x^2 > 0, so −3/x^2 is very negative near 0."), ("−∞ near 0; 0 as x → ∞", "−3/x^2 → 0, leaving the + 1."), ("−∞ near 0; −∞ as x → ∞", "−3/x^2 shrinks toward 0 as x grows.")],
  "−3/x^2 → −∞ as x → 0 and → 0 as x → ∞, so f → 1."),
 ("Multiplicity", "f(x) = (x − 1)^3(x + 2)^2. How does the graph meet the x-axis?", "Crosses at 1, touches at −2", [("Touches at 1, crosses at −2", "Odd power 3 crosses; even power 2 touches."), ("Crosses at −1, touches at 2", "(x − 1) is 0 at +1; (x + 2) at −2."), ("Crosses at 1 and −2, flattening at both", "−2 has even multiplicity: it touches.")],
  "1: multiplicity 3 (cross, flattened). −2: multiplicity 2 (touch)."),
 ("Polynomial graphs", "A graph has 4 turning points and its ends go opposite ways. What is its degree?", "Odd, at least 5", [("Even, at least 4", "Opposite ends mean odd degree."), ("Odd, at least 3", "4 turns need degree ≥ 5."), ("Even, at least 6", "Opposite ends mean odd degree.")],
  "Degree ≥ turns + 1 = 5, and odd."),
]

MOCK = [
 ("Division", "(2x^4 − 3x^3 + 5x − 4) ÷ (x − 2) = ?", "2x^3 + x^2 + 2x + 9 + 14/(x − 2)", [("2x^2 + x + 7 + 10/(x − 2)", "Put a 0 in for the missing x^2 term."), ("2x^3 − 7x^2 + 14x − 23 + 42/(x − 2)", "x − 2 puts +2 in the box, not −2."), ("2x^3 + x^2 + 2x + 9", "There's a remainder, 14.")],
  "Synthetic with 2 and 2, −3, 0, 5, −4: 2, 1, 2, 9 | 14."),
 ("All zeros", "Find all zeros of f(x) = x^4 − 13x^2 + 36.", "±2, ±3", [("4, 9", "Those are values of x^2; take square roots."), ("±2i, ±3i", "x^2 = 4 has real roots."), ("2, 3", "Each square root has a ±.")],
  "(x^2 − 4)(x^2 − 9)."),
 ("Testing zeros", "Which is a zero of f(x) = 2x^3 − 5x + 3?", "x = 1", [("x = −1", "f(−1) = −2 + 5 + 3 = 6."), ("x = 3/2", "f(3/2) = 6.75 − 7.5 + 3 = 2.25."), ("x = 3", "f(3) = 54 − 15 + 3 = 42.")],
  "f(1) = 2 − 5 + 3 = 0."),
 ("Rational functions", "f(x) = (6x^2 − x)/(3x^2 + 2x − 1). Find its horizontal and vertical asymptotes.", "y = 2; x = 1/3 and x = −1", [("y = 2; x = −1/3 and x = 1", "3x^2 + 2x − 1 = (3x − 1)(x + 1): zeros 1/3 and −1."), ("y = 0; x = 1/3 and x = −1", "Equal degrees: 6/3 = 2."), ("y = 2; x = 1/3, x = −1 and x = 0", "x = 0 makes the top 0, not the bottom: an x-intercept.")],
  "HA: 6/3 = 2. Bottom (3x − 1)(x + 1), top x(6x − 1): nothing cancels, so VAs x = 1/3 and x = −1."),
 ("Rational functions", "f(x) = (x^2 + 5x + 6)/(x + 3). Where is the hole?", "(−3, −1)", [("(−3, 0)", "Plug −3 into x + 2: −1."), ("(−2, 0)", "That's the x-intercept."), ("VA x = −3", "x + 3 cancels: it's a hole.")],
  "(x + 2)(x + 3)/(x + 3) = x + 2."),
 ("Inequalities", "Solve x^2 > 4x.", "(−∞, 0) ∪ (4, ∞)", [("(4, ∞)", "Don't divide by x: it can be negative or 0."), ("(0, 4)", "Test 1: 1 > 4 is false."), ("(−∞, 0] ∪ [4, ∞)", "> is strict.")],
  "x(x − 4) > 0."),
 ("Remainder Theorem", "Find the remainder when x^5 − 2x + 1 is divided by x + 1.", "2", [("0", "That's f(1); x + 1 means test −1."), ("4", "(−1)^5 = −1, not +1."), ("−2", "−2(−1) = +2: −1 + 2 + 1 = 2.")],
  "f(−1) = −1 + 2 + 1 = 2."),
 ("Writing polynomials", "Write a polynomial with zeros 0 and 2 (multiplicity 2).", "x^3 − 4x^2 + 4x", [("x^3 − 4x", "(x − 2)^2 isn't x^2 − 4."), ("x^2 − 4x + 4", "Include the zero 0: multiply by x."), ("x^3 + 4x^2 + 4x", "The zero 2 gives (x − 2).")],
  "x(x − 2)^2."),
 ("Descartes", "f(x) = x^4 + x^3 − x − 1. Possible negative real zeros?", "3 or 1", [("1", "f(x) has 1 change; negatives use f(−x)."), ("3", "Also 3 − 2 = 1."), ("2 or 0", "f(−x) = x^4 − x^3 + x − 1: + − + −, 3 changes.")],
  "f(−x): 3 changes."),
 ("Rational functions", "f(x) = (x^2 − 4x + 1)/(x − 2). Slant asymptote?", "y = x − 2", [("y = x − 6", "x − 2 puts +2 in the box."), ("y = 1", "Degrees differ by 1: it's slanted."), ("y = x − 2 − 3/(x − 2)", "Drop the remainder.")],
  "Box 2: 1, −2 | −3."),
]

# sympy checks
X = x
def same(a, b): assert simplify(a - b) == 0, (a, b)
same(factor(x**3 + 6*x**2 + 9*x), x*(x + 3)**2)
q, r = div(2*x**3 + 3*x**2 - 4, x**2 + x - 1, x); same(q, 2*x + 1); same(r, x - 3)
q, r = div(3*x**4 - 2*x**2 + x - 6, x + 1, x); same(q, 3*x**3 - 3*x**2 + x); same(r, -6)
f = 2*x**3 - x**2 + 3*x - 7; assert f.subs(x, 3) == 47 and f.subs(x, -3) == -79
assert (x**3 - 3*x**2 - 6*x + 8).subs(x, 4) == 0 and (x**3 - 3*x**2 - 6*x + 8).subs(x, -4) == -80
same(expand((x + 1)*(x - 2)*(x + 3)), x**3 + 2*x**2 - 5*x - 6)
assert sorted(solve(x**3 - x**2 - 10*x - 8, x)) == [-2, -1, 4]
assert set(solve(x**3 - 2*x**2 + 4*x - 8, x)) == {2, 2*I, -2*I}
assert sorted(solve(2*x**3 - 5*x**2 - 4*x + 3, x)) == [-1, R(1, 2), 3]
same(expand((x - 2)*((x - 3)**2 - 2)), x**3 - 8*x**2 + 19*x - 14)
same(expand((x + 1)*(x**2 - 2*x + 2)), x**3 - x**2 + 2)
same(expand((x - 3)*(x**2 + 4)), x**3 - 3*x**2 + 4*x - 12)
same(simplify((x**2 - 9)/(x**2 - 2*x - 3)).subs(x, 3), R(3, 2))
assert limit(2/(x + 1), x, -1, "+") == oo
q, r = div(2*x**2 - x + 3, x - 1, x); same(q, 2*x + 1); same(r, 4)
q, r = div(x**3 - 6*x**2 + 11*x - 6, x - 1, x); same(q, x**2 - 5*x + 6); assert r == 0
assert set(solve(x**4 - 13*x**2 + 36, x)) == {2, -2, 3, -3}
assert (2*x**3 - 5*x + 3).subs(x, 1) == 0 and (x**5 - 2*x + 1).subs(x, -1) == 2
q, r = div(x**2 - 4*x + 1, x - 2, x); same(q, x - 2); assert r == -3
from sympy import solve_univariate_inequality as sui, Interval, Union
assert sui(x**3 - 16*x < 0, x, relational=False) == Union(Interval.open(-oo, -4), Interval.open(0, 4))
assert sui((x + 4)/(x - 2) >= 0, x, relational=False) == Union(Interval(-oo, -4), Interval.open(2, oo))
assert sui(x**2 - 2*x - 15 <= 0, x, relational=False) == Interval(-3, 5)
