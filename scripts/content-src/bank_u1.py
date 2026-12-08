"""Unit 1 midterm bank (30, the mock draws 25) and unit test practice. Skills follow the class Midterm Review
(Kuta worksheet, Drive: Pre-Calc/Midterm 2026) items 1-25; the numbers are our own. Answers are checked with sympy below."""
from sympy import I, Rational as R, expand, simplify, sqrt, symbols, solve, nsimplify, Abs, factor

x, y, u, v, n, p = symbols("x y u v n p")
CHECKS = []
def ck(a, b): CHECKS.append((a, b))

BANK = [
 ("Exponents", "Simplify (2u^−3v^2)^2 · 3u^5. Use only positive exponents.", "12v^4/u", [("12u^11v^4", "(u^−3)^2 = u^−6; then u^(−6+5) = u^−1, not u^11."), ("6v^4/u", "(2)^2 = 4, and 4·3 = 12."), ("12uv^4", "u^(−6+5) = u^−1, which belongs in the denominator.")],
  "(2u^−3v^2)^2 = 4u^−6v^4. Times 3u^5: 12u^−1v^4 = 12v^4/u."),
 ("Exponents", "Simplify x^3y^2/((y^−2)^3·(3y)^2).", "x^3y^6/9", [("x^3y^2/9", "(y^−2)^3 = y^−6 in the denominator moves up as y^6: y^(2+6−2) = y^6."), ("9x^3y^6", "(3y)^2 = 9y^2 is in the denominator."), ("x^3/(9y^6)", "y^−6 in a denominator becomes y^6 on top.")],
  "Bottom: y^−6·9y^2 = 9y^−4. x^3y^2/(9y^−4) = x^3y^6/9."),
 ("Exponents", "Simplify (−2a^2b^−1)^3/(4a^3b^2).", "−2a^3/b^5", [("−8a^3/(4b^5)", "Divide the coefficients: −8 ÷ 4 = −2."), ("−2a^3/b", "b^(−3−2) = b^−5."), ("−2a^5/(b^5)", "a^(6−3) = a^3, not a^5.")],
  "(−2a^2b^−1)^3 = −8a^6b^−3. ÷ 4a^3b^2: −2a^3b^−5 = −2a^3/b^5."),
 ("Radicals", "Simplify (3√5 + 4)(−2√5 + 7).", "−2 + 13√5", [("−30 + 28", "FOIL all four products: 21√5 − 8√5 = 13√5 is the middle."), ("58 + 13√5", "3√5·(−2√5) = −6·5 = −30, then −30 + 28 = −2."), ("−58 + 13√5", "The real parts are −30 and +28: −30 + 28 = −2.")],
  "−6·5 + 21√5 − 8√5 + 28 = −30 + 13√5 + 28 = −2 + 13√5."),
 ("Radicals", "Simplify (−5√3 + 2)(−√3 − 4).", "7 + 18√3", [("23 + 18√3", "2·(−4) = −8, so the real part is 15 − 8 = 7."), ("7 − 22√3", "−5√3·(−4) = +20√3 and 2·(−√3) = −2√3: +18√3."), ("15 − 8√3", "FOIL all four products, then combine real parts and √3 parts.")],
  "15 + 20√3 − 2√3 − 8 = 7 + 18√3."),
 ("Complex numbers", "Multiply (2 − 3i)(4 + i)(1 − i).", "1 − 21i", [("11 − 10i", "That's only the first two factors; multiply by (1 − i) too."), ("21 − i", "11 − 11i − 10i + 10i^2: the real part is 11 − 10 = 1."), ("1 + 21i", "−11i − 10i = −21i.")],
  "(2 − 3i)(4 + i) = 8 + 2i − 12i − 3i^2 = 11 − 10i. (11 − 10i)(1 − i) = 11 − 21i − 10 = 1 − 21i."),
 ("Complex numbers", "Multiply −3(2 − 4i)(1 + 2i).", "−30", [("−30 + 24i", "The i terms cancel: 4i − 4i = 0."), ("30", "(2 − 4i)(1 + 2i) = 10, and 10 times −3 is −30."), ("−6 + 24i", "Multiply the binomials first, then by −3.")],
  "(2 − 4i)(1 + 2i) = 2 + 4i − 4i + 8 = 10. Times −3: −30."),
 ("Complex numbers", "Simplify (2i)(3 − i)(1 + 4i).", "−22 + 14i", [("22 + 14i", "22i^2 = −22, not +22."), ("14 − 22i", "2i·7 = 14i is imaginary; 2i·11i = −22 is real."), ("−22i^2 + 14i", "22i^2 is −22; write the answer in a + bi form.")],
  "(3 − i)(1 + 4i) = 7 + 11i. 2i(7 + 11i) = 14i + 22i^2 = −22 + 14i."),
 ("Rational expressions", "Simplify ((x − 2)/(x + 5)) · ((3x^2 + 15x)/(4 − 2x)).", "−3x/2", [("3x/2", "4 − 2x = −2(x − 2), so the result is negative."), ("−3x/(2(x + 5))", "3x^2 + 15x = 3x(x + 5); the x + 5 cancels."), ("−3/2", "3x(x + 5) leaves 3x after cancelling, not 3.")],
  "(x − 2)/(x + 5) · 3x(x + 5)/(−2(x − 2)) = 3x/(−2) = −3x/2."),
 ("Rational expressions", "Simplify ((6p + 6)/9) ÷ ((p^2 − 1)/(3p)).", "2p/(p − 1)", [("2p(p + 1)", "p^2 − 1 = (p − 1)(p + 1), which ends up in the denominator."), ("2/(p − 1)", "After flipping, 3p is on top: 6(p + 1)·3p/(9(p − 1)(p + 1)) = 2p/(p − 1)."), ("(p − 1)/(2p)", "Flip the second fraction, not the first.")],
  "6(p + 1)/9 · 3p/((p − 1)(p + 1)) = 18p/(9(p − 1)) = 2p/(p − 1)."),
 ("Rational expressions", "Simplify ((x^2 − 9)/(x^2 + x − 6)) · ((x^2 − 4)/(3 − x)).", "−x − 2", [("x + 2", "3 − x = −(x − 3): cancelling leaves a −1."), ("−(x + 2)(x − 3)", "x − 3 on top cancels with 3 − x = −(x − 3) on the bottom."), ("−1", "Only common factors cancel; x + 2 stays.")],
  "(x − 3)(x + 3)/((x + 3)(x − 2)) · (x − 2)(x + 2)/(−(x − 3)) = −(x + 2)."),
 ("Radicals", "Simplify −√54 − 2√24 − √18.", "−7√6 − 3√2", [("−√96", "Radicals with different numbers under them don't combine into one."), ("−3√6 − 3√2", "−√54 = −3√6 and −2√24 = −4√6: total −7√6."), ("−11√6 − 3√2", "−2√24 = −2·2√6 = −4√6, not −8√6.")],
  "−3√6 − 4√6 − 3√2 = −7√6 − 3√2."),
 ("Radicals", "Simplify 2√(18x^3) − x√(50x), with x > 0.", "x√(2x)", [("11x√(2x)", "Subtract: 6x√(2x) − 5x√(2x)."), ("√(2x)", "6x − 5x = x, so an x stays in front."), ("2x√(2x)", "√(18x^3) = 3x√(2x), so 2√(18x^3) = 6x√(2x).")],
  "2·3x√(2x) − x·5√(2x) = 6x√(2x) − 5x√(2x) = x√(2x)."),
 ("Radical equations", "Solve √(2x + 7) − x = 2.", "x = 1", [("x = 1 or x = −3", "Check −3: √1 = 1 but −3 + 2 = −1. Extraneous."), ("x = −3", "√1 = 1 ≠ −1: −3 is extraneous."), ("x = 3 or x = −1", "x^2 + 2x − 3 = (x + 3)(x − 1).")],
  "√(2x + 7) = x + 2 → 2x + 7 = x^2 + 4x + 4 → x^2 + 2x − 3 = 0 → x = 1 or −3. Only x = 1 checks."),
 ("Radical equations", "Solve √(3x + 4) = −2 − x.", "No solution", [("x = 0", "Check: √4 = 2 but −2 − 0 = −2."), ("x = −1 or x = 0", "x = −1: √1 = 1 but −2 + 1 = −1. Both fail."), ("x = −1", "√1 = 1 ≠ −1, extraneous.")],
  "Square: 3x + 4 = x^2 + 4x + 4 → x^2 + x = 0 → x = 0 or −1. Both make the right side negative. No solution."),
 ("Radical equations", "Solve √(30 − n) = n.", "n = 5", [("n = −6", "Check: √36 = 6 ≠ −6."), ("n = 5 or n = −6", "−6 is extraneous: a square root can't equal a negative."), ("n = 6", "n^2 + n − 30 = 0 → (n + 6)(n − 5) = 0.")],
  "30 − n = n^2 → n^2 + n − 30 = 0 → n = 5 or −6. √25 = 5 ✓, √36 ≠ −6 ✗."),
 ("Quadratics", "Solve p^2 − 5p = 14 with the quadratic formula.", "p = 7 or p = −2", [("p = −7 or p = 2", "−b = +5: p = (5 ± 9)/2."), ("p = 14 or p = 19", "Write it as p^2 − 5p − 14 = 0 first."), ("p = (5 ± √31)/2", "b^2 − 4ac = 25 + 56 = 81.")],
  "a = 1, b = −5, c = −14. √(25 + 56) = 9. p = (5 ± 9)/2 = 7 or −2."),
 ("Quadratics", "Solve 3n^2 + 5n = 2.", "n = 1/3 or n = −2", [("n = −1/3 or n = 2", "(3n − 1)(n + 2) = 0 gives 1/3 and −2."), ("n = 2/3 or n = −1", "√(25 + 24) = 7: (−5 ± 7)/6."), ("n = −1/3 or n = −2", "Only −2 is right: 3n − 1 = 0 gives n = +1/3.")],
  "3n^2 + 5n − 2 = 0. n = (−5 ± √49)/6 = 2/6 or −12/6."),
 ("Quadratics", "Solve 2x^2 − 2x + 5 = 0.", "x = 1/2 ± (3/2)i", [("x = 1/2 ± 3/2", "b^2 − 4ac = 4 − 40 = −36: the roots are complex."), ("x = 1 ± 3i", "Divide by 2a = 4: (2 ± 6i)/4."), ("x = −1/2 ± (3/2)i", "−b = +2, so the real part is +1/2.")],
  "x = (2 ± √(−36))/4 = (2 ± 6i)/4 = 1/2 ± (3/2)i."),
 ("Complex numbers", "Simplify 5i/(−2 + i).", "1 − 2i", [("−1 + 2i", "Times the conjugate: 5i(−2 − i)/5 = −2i − i^2 = 1 − 2i."), ("5i/(−1)", "Multiply top and bottom by the conjugate −2 − i."), ("−2i − 1", "−i^2 = +1, not −1.")],
  "5i(−2 − i)/((−2)^2 + 1) = (−10i − 5i^2)/5 = (5 − 10i)/5 = 1 − 2i."),
 ("Complex numbers", "Simplify (1 + 5i)/(−3 − 2i).", "−1 − i", [("1 + i", "(1 + 5i)(−3 + 2i) = −3 + 2i − 15i + 10i^2 = −13 − 13i; ÷ 13."), ("−13 − 13i", "Divide by (−3)^2 + 2^2 = 13."), ("−1/3 − (5/2)i", "You can't divide part by part.")],
  "(1 + 5i)(−3 + 2i) = −13 − 13i. Denominator 9 + 4 = 13. Answer −1 − i."),
 ("Absolute value", "Solve −6 + |5n + 4| = −12.", "No solution", [("n = −2", "|5n + 4| = −6: absolute value can't be negative."), ("n = −2 or n = 2/5", "Those come from |5n + 4| = 6, but it equals −6."), ("n = 2/5", "Isolate first: |5n + 4| = −6.")],
  "|5n + 4| = −6. Impossible."),
 ("Absolute value", "Solve |3x − 2| + 4 = 11.", "x = 3 or x = −5/3", [("x = 3", "3x − 2 can also be −7: x = −5/3."), ("x = 13/3 or x = −3", "Subtract 4 first: |3x − 2| = 7."), ("x = 3 or x = 5/3", "3x − 2 = −7 → 3x = −5 → x = −5/3.")],
  "|3x − 2| = 7 → 3x − 2 = 7 (x = 3) or 3x − 2 = −7 (x = −5/3)."),
 ("Inequalities", "Solve |4x + 2| − 3 ≤ 15.", "−5 ≤ x ≤ 4", [("x ≤ −5 or x ≥ 4", "≤ means within: one piece between."), ("−4 ≤ x ≤ 5", "−18 ≤ 4x + 2 ≤ 18 → −20 ≤ 4x ≤ 16."), ("−13/4 ≤ x ≤ 3", "Add 3 first: |4x + 2| ≤ 18.")],
  "|4x + 2| ≤ 18 → −18 ≤ 4x + 2 ≤ 18 → −5 ≤ x ≤ 4."),
 ("Inequalities", "Solve (2 − 3x)/4 ≥ (x + 6)/2.", "x ≤ −2", [("x ≥ −2", "Dividing by −5 flips the sign: −5x ≥ 10 → x ≤ −2."), ("x ≤ −1", "Multiply both sides by 4: (x + 6)/2 becomes 2(x + 6)."), ("x ≤ −2/5", "−5x ≥ 10 means x ≤ 10/(−5) = −2.")],
  "Times 4: 2 − 3x ≥ 2x + 12 → −5x ≥ 10 → x ≤ −2 (flip when dividing by −5)."),
 ("Inequalities", "Solve |5 − 2x| + 1 > 8.", "x < −1 or x > 6", [("−1 < x < 6", "> means outside: two rays, not one piece."), ("x > −1 or x < 6", "Dividing by −2 flips each inequality."), ("x < −3/2 or x > 13/2", "Subtract 1 first: |5 − 2x| > 7.")],
  "|5 − 2x| > 7 → 5 − 2x > 7 (x < −1) or 5 − 2x < −7 (x > 6)."),
 ("Factoring", "Factor completely: 2x^3 − 2x^2 − 12x.", "2x(x − 3)(x + 2)", [("2x(x + 3)(x − 2)", "That gives +x in the middle; you need −x."), ("(2x^2 − 6x)(x + 2)", "Take the GCF 2x out first and finish factoring."), ("2x(x^2 − x − 6)", "x^2 − x − 6 still factors.")],
  "2x(x^2 − x − 6) = 2x(x − 3)(x + 2)."),
 ("Factoring", "Factor completely: 2x^4 − 54x.", "2x(x − 3)(x^2 + 3x + 9)", [("2x(x − 3)(x^2 − 3x + 9)", "Difference of cubes: the middle sign is Opposite (+3x)."), ("2x(x − 3)^3", "(x − 3)^3 isn't x^3 − 27; it has x^2 and x terms."), ("(2x − 6)(x^3 + 3x^2 + 9x)", "2x − 6 and the cubic still factor: take out 2x first.")],
  "GCF 2x: 2x(x^3 − 27). Difference of cubes: (x − 3)(x^2 + 3x + 9)."),
 ("Rational exponents", "Simplify (8x^6/27)^(−2/3).", "9/(4x^4)", [("4x^4/9", "The negative exponent flips the fraction."), ("−4x^4/9", "Negative exponents give reciprocals, not negatives."), ("27/(8x^4)", "Apply the 2/3 to 27 and 8 too: 27^(2/3) = 9.")],
  "Flip: (27/(8x^6))^(2/3). Cube root: 3/(2x^2). Square: 9/(4x^4)."),
 ("Complex numbers", "Simplify (1 + i)^6.", "−8i", [("8i", "(2i)^3 = 8i^3, and i^3 = −i."), ("−8", "i^3 = −i, not −1."), ("−8 + 8i", "(2i)^3 = −8i has no real part.")],
  "(1 + i)^2 = 1 + 2i + i^2 = 2i. (1 + i)^6 = (2i)^3 = 8i^3 = −8i."),
]

MOCK = [
 ("Exponents", "Simplify (3a^2b^−3)^−2.", "b^6/(9a^4)", [("9a^4/b^6", "A −2 power flips everything: 3^−2 = 1/9."), ("−9a^4b^6", "Negative exponents give reciprocals, not negatives."), ("b^6/(6a^4)", "3^2 = 9, not 6.")],
  "3^−2 a^−4 b^6 = b^6/(9a^4)."),
 ("Factoring", "Factor 16x^2 − 24x + 9.", "(4x − 3)^2", [("(4x + 3)^2", "The middle term is negative."), ("(4x − 3)(4x + 3)", "That gives 16x^2 − 9 with no middle term."), ("(8x − 3)^2", "√(16x^2) = 4x.")],
  "Perfect square: (4x)^2 − 2(4x)(3) + 3^2."),
 ("Rational expressions", "Simplify 2/x − 3/(x + 1).", "(2 − x)/(x(x + 1))", [("−1/(x(x + 1))", "Multiply each numerator by the missing factor first."), ("(5x + 2)/(x(x + 1))", "2(x + 1) − 3x = 2x + 2 − 3x = −x + 2."), ("(x + 2)/(x(x + 1))", "2x − 3x = −x, not +x.")],
  "(2(x + 1) − 3x)/(x(x + 1)) = (2 − x)/(x(x + 1))."),
 ("Radicals", "Rationalize 3/(2 + √5).", "−6 + 3√5", [("6 − 3√5", "Denominator 4 − 5 = −1 flips the signs."), ("(6 − 3√5)/9", "(2 + √5)(2 − √5) = 4 − 5 = −1."), ("3/7", "Multiply by the conjugate; don't square parts.")],
  "3(2 − √5)/(4 − 5) = −(6 − 3√5) = −6 + 3√5."),
 ("Complex numbers", "Simplify (2 − i)^3/(1 + i).", "−9/2 − (13/2)i", [("2 − 11i", "That's only (2 − i)^3; divide by 1 + i too."), ("13/2 − (9/2)i", "Multiply by the conjugate 1 − i, not 1 + i."), ("−11/2 − (13/2)i", "11i^2 = −11, so the real part is 2 − 11 = −9.")],
  "(2 − i)^2 = 3 − 4i; (3 − 4i)(2 − i) = 2 − 11i. (2 − 11i)(1 − i)/2 = (−9 − 13i)/2."),
 ("Quadratics", "Which describes the solutions of 3x^2 − 2x + 4 = 0?", "Two complex solutions", [("Two real solutions", "Discriminant 4 − 48 = −44 < 0."), ("One real solution", "That needs a discriminant of 0."), ("Two real, rational solutions", "The discriminant is negative.")],
  "b^2 − 4ac = 4 − 48 = −44 < 0."),
 ("Rational equations", "Solve 3/(x − 1) = 2/(x + 2).", "x = −8", [("x = 8", "Cross-multiply: 3(x + 2) = 2(x − 1) → 3x + 6 = 2x − 2."), ("x = −4", "3x + 6 = 2x − 2 → x = −8."), ("x = 1", "x = 1 is excluded.")],
  "3x + 6 = 2x − 2 → x = −8. Check: 3/(−9) = −1/3, 2/(−6) = −1/3 ✓."),
 ("Inequalities", "Solve −4 < 2 − 3x ≤ 8.", "−2 ≤ x < 2", [("−2 < x ≤ 2", "Dividing by −3 flips: the ≤ and < swap ends."), ("2 < x ≤ −2", "Write it in order from smallest."), ("x < −2 or x ≥ 2", "An \"and\" inequality is one piece.")],
  "−6 < −3x ≤ 6 → 2 > x ≥ −2."),
 ("Exponents", "Evaluate 81^(−3/4).", "1/27", [("27", "Negative exponent: reciprocal."), ("−27", "Negative exponents don't make negatives."), ("1/12", "⁴√81 = 3, 3^3 = 27.")],
  "⁴√81 = 3; 3^3 = 27; reciprocal 1/27."),
 ("Absolute value", "Solve |2x + 5| = 3x.", "x = 5", [("x = 5 or x = −1", "x = −1 gives |3| = −3, false. Check both."), ("x = −1", "3x = −3 is negative; an absolute value can't equal it."), ("x = 1", "2x + 5 = 3x gives x = 5; 2x + 5 = −3x gives x = −1.")],
  "x = 5 ✓ (15 = 15). x = −1 ✗ (3 ≠ −3)."),
]

# --- checks (sympy) ---
ck((2*u**-3*v**2)**2*3*u**5, 12*v**4/u)
ck(x**3*y**2/((y**-2)**3*(3*y)**2), x**3*y**6/9)
a, b = symbols("a b")
ck((-2*a**2*b**-1)**3/(4*a**3*b**2), -2*a**3/b**5)
ck(expand((3*sqrt(5)+4)*(-2*sqrt(5)+7)), -2+13*sqrt(5))
ck(expand((2-3*I)*(4+I)*(1-I)), 1-21*I)
ck(expand((-5*sqrt(3)+2)*(-sqrt(3)-4)), 7+18*sqrt(3))
ck(set(solve(sqrt(30-n)-n, n)), {5})
ck(set(solve(sqrt(3*x+4)+2+x, x)), set())
ck(expand(-3*(2-4*I)*(1+2*I)), -30)
ck(expand(2*I*(3-I)*(1+4*I)), -22+14*I)
ck(simplify((x-2)/(x+5)*(3*x**2+15*x)/(4-2*x)), -3*x/2)
ck(simplify((6*p+6)/9/((p**2-1)/(3*p))), 2*p/(p-1))
ck(simplify((x**2-9)/(x**2+x-6)*(x**2-4)/(3-x)), -x-2)
ck(-sqrt(54)-2*sqrt(24)-sqrt(18), -7*sqrt(6)-3*sqrt(2))
xq = symbols('xq', positive=True)
ck(2*sqrt(18*xq**3)-xq*sqrt(50*xq), xq*sqrt(2*xq))
ck(expand(5*I/(-2+I)*(-2-I)/(-2-I)), 1-2*I)
ck(simplify((1+5*I)/(-3-2*I)), -1-I)
ck(expand(2*x*(x-3)*(x+2)), 2*x**3-2*x**2-12*x)
ck(expand(2*x*(x-3)*(x**2+3*x+9)), 2*x**4-54*x)
ck(simplify((8*xq**6/27)**R(-2, 3)), 9/(4*xq**4))
ck(set(solve(sqrt(2*x+7)-x-2, x)), {1})
ck(expand((1+I)**6), -8*I)
ck((3*a**2*b**-3)**-2, b**6/(9*a**4))
ck(simplify(2/x-3/(x+1)), (2-x)/(x*(x+1)))
ck(simplify(3/(2+sqrt(5))), -6+3*sqrt(5))
ck(R(81)**R(-3, 4), R(1, 27))
ck(set(solve(p**2-5*p-14, p)), {7, -2})
ck(set(solve(3*n**2+5*n-2, n)), {R(1, 3), -2})
ck(set(solve(2*x**2-2*x+5, x)), {R(1, 2)+R(3, 2)*I, R(1, 2)-R(3, 2)*I})
for A_, B_ in CHECKS:
    d = A_ - B_ if not isinstance(A_, set) else (A_ ^ B_)
    assert (d == set()) if isinstance(d, set) else simplify(d) == 0, (A_, B_)
