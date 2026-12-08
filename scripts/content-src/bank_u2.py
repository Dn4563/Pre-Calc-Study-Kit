"""Unit 2 midterm bank (30; the mock draws 25) and unit test practice. Skills follow the class Midterm Review items
26-50 (piecewise graphs, continuity, function operations, inverses, extrema, rate of change, transformations); numbers
are our own. Answers are checked with sympy below."""
from sympy import Rational as R, expand, simplify, solve, symbols, sqrt, cbrt, diff, Eq

x, y, n = symbols("x y n")
CK = []

BANK = [
 ("Piecewise", "f(x) = 2x + 1 if x < −2; x^2 if −2 ≤ x < 3; 5 if x ≥ 3. Find f(−2) + f(3).", "9", [("2", "f(−2) uses the middle piece (−2 ≤ x): (−2)^2 = 4."), ("14", "f(3) uses the last piece: 5, not 3^2 = 9."), ("1", "f(−2) = 4, not 2(−2) + 1 = −3.")],
  "f(−2) = (−2)^2 = 4; f(3) = 5. Sum 9."),
 ("Piecewise", "g(x) = −1 if x < −2; (x − 4)/3 if −2 ≤ x < 3; x − 4 if x ≥ 3. What is g(0)?", "−4/3", [("−4", "0 is in −2 ≤ x < 3: use (x − 4)/3."), ("−1", "That piece is only for x < −2."), ("Undefined", "0 is inside −2 ≤ x < 3, so the middle piece gives a value.")],
  "(0 − 4)/3 = −4/3."),
 ("Piecewise", "f(x) = x + 4 if x ≤ −1; x^2 + 2 if x > −1. Is f continuous at x = −1?", "Yes: both pieces give 3", [("No: a jump from 3 to 1", "(−1)^2 + 2 = 3, not 1."), ("No: there is a hole", "x = −1 is included in the first piece."), ("No: x^2 is undefined at −1", "x^2 + 2 is defined everywhere.")],
  "Left: −1 + 4 = 3. Right: 1 + 2 = 3. Same height, no gap."),
 ("Continuity", "f(x) = (x^2 − 5x + 4)/(x − 4). Classify the discontinuity.", "Removable at x = 4", [("Infinite at x = 4", "x − 4 cancels: (x − 1)(x − 4)/(x − 4)."), ("Removable at x = 1", "x = 1 is a zero; the hole is where x − 4 cancels."), ("Jump discontinuity at x = 4", "A fraction that cancels leaves a hole, not a jump.")],
  "(x − 4)(x − 1)/(x − 4) = x − 1, hole at (4, 3)."),
 ("Continuity", "f(x) = (x + 1)/(x^2 + 2x + 1). Classify the discontinuity at x = −1.", "Infinite discontinuity", [("Removable discontinuity", "One x + 1 cancels but one stays in the denominator: 1/(x + 1)."), ("Jump discontinuity", "Near −1 the graph blows up."), ("None", "x = −1 makes the denominator 0.")],
  "(x + 1)/(x + 1)^2 = 1/(x + 1): asymptote at x = −1."),
 ("Continuity", "On what intervals is f(x) = 1 if x ≤ −4; −2x − 3 if x > −4 continuous?", "(−∞, −4] and (−4, ∞)", [("(−∞, ∞)", "Left height 1; right approaches −2(−4) − 3 = 5. A jump."), ("(−∞, −4) and (−4, ∞)", "x = −4 belongs to the left piece, so (−∞, −4]."), ("Only on (−4, ∞), the line piece", "The constant piece is continuous too.")],
  "Jump at −4 (heights 1 and 5). Each piece is continuous on its own interval; −4 belongs to the left one."),
 ("Operations", "f(x) = x^2 − 1 and g(x) = x + 1. Find (f/g)(x) and its domain.", "x − 1, x ≠ −1", [("x − 1, all reals", "g(−1) = 0, so −1 stays out even after cancelling."), ("x + 1, x ≠ −1", "(x − 1)(x + 1)/(x + 1) = x − 1."), ("x − 1, x ≠ 1", "Only zeros of g are excluded: g(1) = 2.")],
  "(x − 1)(x + 1)/(x + 1) = x − 1, but g(−1) = 0, so x ≠ −1."),
 ("Composition", "f(x) = √(x − 1) and g(x) = x^2 + 1. Find the domains of (f ∘ g)(x) and (g ∘ f)(x).", "f∘g: all reals; g∘f: x ≥ 1", [("Both: all reals", "g∘f simplifies to x, but f(x) needs x ≥ 1 first."), ("Both: x ≥ 1", "g(x) = x^2 + 1 ≥ 1 always, so f(g(x)) works for every x."), ("f∘g: x ≥ 1; g∘f: all real numbers", "Reversed: f∘g = √(x^2) works everywhere; g∘f needs f(x) first.")],
  "f(g(x)) = √(x^2): all reals. g(f(x)) = x, but only where f is defined: x ≥ 1."),
 ("Operations", "g(n) = n^2 + 3 and h(n) = −n + 2. Find (−2g + h)(n).", "−2n^2 − n − 4", [("−2n^2 − n + 5", "−2(n^2 + 3) = −2n^2 − 6; −6 + 2 = −4."), ("2n^2 − n − 4", "−2 times n^2 is −2n^2."), ("−2n^2 − 2n − 4", "Only g is multiplied by −2; h adds just −n.")],
  "−2n^2 − 6 − n + 2 = −2n^2 − n − 4."),
 ("Composition", "f(x) = x^2 − 4x and g(x) = x + 2. Solve (f ∘ g)(x) = 0.", "x = ±2", [("x = 0 or x = 4", "Those solve f(x) = 0; put g(x) into f first."), ("x = 2 ± √2", "That solves g(f(x)) = 0, the other order."), ("x = 2", "(x + 2)(x − 2) = 0 has two solutions.")],
  "(x + 2)^2 − 4(x + 2) = (x + 2)(x + 2 − 4) = (x + 2)(x − 2) = 0 → x = ±2."),
 ("Composition", "f(x) = 2x^2 − 1 and g(x) = x + 3. Find (f ∘ g)(x).", "2x^2 + 12x + 17", [("2x^2 + 2", "That's g(f(x)) = 2x^2 − 1 + 3."), ("2x^2 + 6x + 17", "2(x + 3)^2 = 2x^2 + 12x + 18."), ("2x^3 + 6x^2 − x − 3", "∘ means put g inside f, not multiply f and g.")],
  "2(x + 3)^2 − 1 = 2x^2 + 12x + 18 − 1."),
 ("Composition", "f(x) = √(x + 5) and g(x) = x^2 − 1. Find g(f(4)).", "8", [("2√5", "That's f(g(4)) = √20. Work inside out: f(4) first."), ("2", "f(4) = √9 = 3; g(3) = 9 − 1 = 8."), ("15", "g(4) = 15 is the wrong order.")],
  "f(4) = 3; g(3) = 8."),
 ("Inverses", "Find the inverse of h(n) = (n + 4)/3.", "h^−1(n) = 3n − 4", [("h^−1(n) = 3n + 4", "Undo + 4 by subtracting 4."), ("h^−1(n) = (n − 4)/3", "Undo ÷ 3 by multiplying by 3."), ("h^−1(n) = 3/(n + 4)", "Not a reciprocal.")],
  "n = (y + 4)/3 → 3n = y + 4 → y = 3n − 4."),
 ("Inverses", "Find the inverse of f(x) = 2∛x + 1.", "f^−1(x) = ((x − 1)/2)^3", [("f^−1(x) = (x − 1)^3/2", "Divide by 2 before cubing."), ("f^−1(x) = ((x + 1)/2)^3", "Undo + 1 by subtracting 1."), ("f^−1(x) = ((x − 1)/2)^(1/3)", "Undo a cube root by cubing, not by taking another root.")],
  "x = 2∛y + 1 → (x − 1)/2 = ∛y → y = ((x − 1)/2)^3."),
 ("Inverses", "f(x) = (2x + 1)/(x − 3). Find f^−1(x).", "(3x + 1)/(x − 2)", [("(x − 3)/(2x + 1)", "The inverse isn't the reciprocal."), ("(3x − 1)/(x − 2)", "x(y − 3) = 2y + 1 → xy − 2y = 3x + 1."), ("−(2x + 1)/(x − 3)", "Negating f doesn't undo it: swap x and y, then solve.")],
  "Swap: x = (2y + 1)/(y − 3) → xy − 3x = 2y + 1 → y(x − 2) = 3x + 1 → y = (3x + 1)/(x − 2)."),
 ("Extrema", "Find the relative minimum of y = 2x^2 + 8x + 3.", "(−2, −5)", [("(−2, −21)", "2x^2 at x = −2 is 2·4 = +8, not −8."), ("(−2, 3)", "y(−2) = 8 − 16 + 3 = −5."), ("(−4, 3)", "That's where y = 3 again, not the vertex.")],
  "x = −2; y = 8 − 16 + 3 = −5."),
 ("Extrema", "y = −x^2 + 6x − 4. Where is it increasing?", "(−∞, 3)", [("(3, ∞)", "Opens down: it rises before the vertex."), ("(−∞, 5)", "5 is the max value (a y); intervals use x."), ("(−∞, −3)", "−b/(2a) = −6/(−2) = +3.")],
  "Vertex x = −6/(−2) = 3; opens down, so increasing on (−∞, 3)."),
 ("Extrema", "y = x^3 − 3x. Which is a relative maximum?", "(−1, 2)", [("(1, −2)", "That's the relative minimum."), ("(0, 0)", "y = x^3 − 3x keeps falling through 0."), ("(−1, −2)", "y(−1) = −1 + 3 = 2.")],
  "Turning points at x = ±1 (by calculator or y' = 3x^2 − 3). y(−1) = 2 is the high one."),
 ("Rate of change", "f(x) = 3x^2 − x. Find its average rate of change on [a, a + 2].", "6a + 5", [("12a + 10", "Divide the change by the interval length, 2."), ("5", "(a + 2)^2 = a^2 + 4a + 4: keep the 4a."), ("6a + 6", "Subtract the −x part too: −(a + 2) + a = −2.")],
  "f(a + 2) − f(a) = 3(4a + 4) − 2 = 12a + 10. ÷ 2 = 6a + 5."),
 ("Rate of change", "Find the average rate of change of f(x) = x^3 − x on [0, 2].", "3", [("6", "Divide (6 − 0) by (2 − 0) = 2."), ("2", "f(2) = 8 − 2 = 6."), ("−3", "Subtract in the same order: (f(2) − f(0))/(2 − 0).")],
  "f(2) = 6, f(0) = 0. 6/2 = 3."),
 ("Transformations", "Describe how f(x) = x^3 becomes g(x) = −((1/3)(x − 2))^3 + 1.", "Stretch ×3 horizontally, flip, right 2, up 1", [("Compress by 1/3 horizontally, flip, right 2, up 1", "b = 1/3 < 1 stretches horizontally by 3."), ("Stretch ×3 horizontally, flip, left 2, up 1", "x − 2 moves right."), ("Stretch ×3 vertically, right 2, up 1", "1/3 is inside (horizontal), and the minus flips.")],
  "b = 1/3 → horizontal stretch by 3; minus → reflect; h = 2; k = 1."),
 ("Transformations", "Describe how f(x) = 1/x becomes g(x) = −2/(x + 1) + 1.", "Stretch ×2, flip, left 1, up 1", [("Compress by 1/2, flip, left 1, up 1", "a = −2: |a| > 1 stretches."), ("Stretch ×2, flip, right 1, up 1", "x + 1 moves left."), ("Stretch ×2, left 1, down 1", "+ 1 moves up, and the minus flips.")],
  "a = −2, h = −1, k = 1."),
 ("Transformations", "f(x) = |x| is compressed horizontally by 1/3 and moved right 2. Write g(x).", "g(x) = |3(x − 2)|", [("g(x) = |3x − 2|", "That moves right 2/3: factor so the 3 multiplies (x − 2)."), ("g(x) = 3|x − 2|", "3 outside stretches vertically."), ("g(x) = |(1/3)(x − 2)|", "b = 1/3 stretches by 3.")],
  "Compress: |3x|. Then x → x − 2."),
 ("Transformations", "f(x) = x^2 is reflected over the x-axis, stretched by 2, moved right 1 and up 3. Write g(x) in standard form.", "−2x^2 + 4x + 1", [("−2x^2 − 4x + 1", "(x − 1)^2 = x^2 − 2x + 1; times −2 gives +4x."), ("−2x^2 + 4x + 5", "−2·1 = −2, then −2 + 3 = 1."), ("−(2x^2 − 4x + 1) + 3", "The −2 multiplies all of (x − 1)^2: −2x^2 + 4x − 2, then + 3.")],
  "g(x) = −2(x − 1)^2 + 3 = −2x^2 + 4x − 2 + 3 = −2x^2 + 4x + 1."),
 ("Transformations", "The point (2, 5) is on f. Where does it go on g(x) = −2f(3(x + 1))?", "(−1/3, −10)", [("(3, −10)", "Solve 3(x + 1) = 2: divide by 3, then subtract 1."), ("(5/3, −10)", "+1 inside moves left: 2/3 − 1 = −1/3."), ("(−1/3, −5/2)", "Outside numbers multiply y: −2·5 = −10.")],
  "x: 3(x + 1) = 2 → x = −1/3. y: −2·5 = −10."),
 ("Domain and range", "What is the range of g(x) = −2√(x + 1) + 3?", "(−∞, 3]", [("[3, ∞)", "The −2 flips the root downward from 3."), ("[−1, ∞)", "That's the domain."), ("(−∞, −1]", "The range starts at the shifted y, 3.")],
  "√(x + 1) ≥ 0, so −2√ ≤ 0, so g ≤ 3."),
 ("Symmetry", "Which function is odd?", "f(x) = x^3 − 2x", [("f(x) = x^3 − 2", "The constant breaks odd symmetry."), ("f(x) = x^4 − 2x^2", "All even powers: even."), ("f(x) = |x| + x", "f(−x) = |x| − x: neither.")],
  "f(−x) = −x^3 + 2x = −f(x)."),
 ("End behavior", "Describe the end behavior of f(x) = 4x^4 − 12x^3 + 9x^2.", "Both ends up", [("Left down, right up", "Even degree: both ends match."), ("Both ends down", "Leading coefficient +4 is positive."), ("Left up, right down", "Even degree: the ends match.")],
  "Leading term 4x^4: even, positive."),
 ("Inverses", "Which function's inverse is NOT a function?", "f(x) = (x − 1)^2", [("f(x) = (x − 1)^3", "A cubic is one-to-one."), ("f(x) = ∛(x + 1) − 1", "Cube roots are one-to-one."), ("f(x) = √(x − 1)", "On its domain √ is one-to-one.")],
  "f(0) = f(2) = 1: it fails the horizontal line test."),
]

MOCK = [
 ("Domain", "Domain of f(x) = √(x + 2)/(x − 5)?", "[−2, 5) ∪ (5, ∞)", [("(−2, ∞)", "x = −2 gives √0 = 0, which is allowed; x = 5 isn't."), ("[−2, ∞)", "x = 5 makes the denominator 0."), ("(−∞, 5) ∪ (5, ∞)", "x + 2 must be ≥ 0.")],
  "x ≥ −2 and x ≠ 5."),
 ("Function notation", "f(x) = x^2 + x. Simplify f(a + 1) − f(a).", "2a + 2", [("1", "f(a + 1) = a^2 + 3a + 2, minus a^2 + a."), ("2a + 1", "(a + 1)^2 + (a + 1) = a^2 + 3a + 2."), ("a^2 + 2a + 2", "Subtract f(a) too.")],
  "a^2 + 3a + 2 − a^2 − a = 2a + 2."),
 ("Transformations", "g(x) = √(−x) + 2 compared with √x:", "Reflected over the y-axis, up 2", [("Reflected over the x-axis, up 2", "−x inside flips left-right."), ("Reflected over the y-axis, left 2", "+ 2 outside moves up."), ("Shifted left, up 2", "−x is a reflection, not a shift.")],
  "f(−x) mirrors across the y-axis."),
 ("Composition", "f(x) = 1/x and g(x) = x − 2. Domain of (f ∘ g)(x)?", "All reals except 2", [("All reals except 0", "f(g(x)) = 1/(x − 2): x ≠ 2."), ("All real numbers", "x = 2 makes g(x) = 0, which f can't take."), ("x > 2", "x < 2 works too.")],
  "1/(x − 2)."),
 ("Inverses", "Find f^−1(x) for f(x) = 5∛x − 2.", "f^−1(x) = ((x + 2)/5)^3", [("f^−1(x) = (x + 2)^3/5", "Divide by 5 before cubing."), ("f^−1(x) = ((x − 2)/5)^3", "Undo − 2 by adding 2."), ("f^−1(x) = 5(x + 2)^3", "Undo × 5 by dividing.")],
  "x = 5∛y − 2 → (x + 2)/5 = ∛y."),
 ("Continuity", "f(x) = (x^2 − 1)/(x^2 − x). Which is true?", "Hole at x = 1, asymptote at x = 0", [("Asymptotes at x = 0 and 1", "x − 1 cancels: (x + 1)(x − 1)/(x(x − 1))."), ("Holes at x = 0 and 1", "x doesn't cancel, so x = 0 is an asymptote."), ("Hole at x = 0, asymptote at x = 1", "It's the other way round.")],
  "(x + 1)/x after cancelling x − 1."),
 ("Rate of change", "Average rate of change of f(x) = 2^x on [1, 3]?", "3", [("6", "(8 − 2)/(3 − 1) = 3."), ("2", "f(3) = 8, f(1) = 2."), ("4", "Divide by 2, not by 1.5.")],
  "(8 − 2)/2 = 3."),
 ("Extrema", "f(x) = x^2 − 6x + 5. Decreasing on:", "(−∞, 3)", [("(3, ∞)", "Opens up: it falls before the vertex."), ("(−∞, −4)", "−4 is the minimum value, a y."), ("(1, 5)", "Those are the zeros.")],
  "Vertex at x = 3; opens up."),
 ("Piecewise", "f(x) = x^2 − 1 if x < 2; 3x − k if x ≥ 2. What value of k makes f continuous?", "k = 3", [("k = −3", "Set the pieces equal at 2: 3 = 6 − k → k = 3."), ("k = 5", "2^2 − 1 = 3, not 1."), ("No value works", "Set the pieces equal at x = 2: 3 = 6 − k.")],
  "Left piece at 2: 4 − 1 = 3. Right piece: 6 − k. 6 − k = 3 → k = 3."),
 ("Symmetry", "f is odd, f(2) = 5 and g(x) = f(x) + 3. Find g(−2).", "−2", [("8", "Odd: f(−2) = −f(2) = −5, then + 3."), ("−8", "Add 3 after negating: −5 + 3 = −2."), ("Can't tell", "Odd means f(−x) = −f(x), so f(−2) = −5 is known.")],
  "f(−2) = −5, so g(−2) = −5 + 3 = −2."),
]

CK += [
 (expand(-3*x+2-(4*x-5)), -7*x+7), (expand((x+3)*(x-10)), x**2-7*x-30), (expand(-2*(n**2+3)+(-n+2)), -2*n**2-n-4),
 (expand(2*(x+3)**2-1), 2*x**2+12*x+17), ((sqrt(4+5))**2-1, 8), ((-2)**2+5, 9), (R(0-4, 3), R(-4, 3)),
 (simplify((x**2-5*x+4)/(x-4)), x-1), (2*(-2)**2+8*(-2)+3, -5), (-(1)+3, 2),
 (R((31-1), 3)-0, 10), ((2**3-2-0)/R(2), 3), (simplify((x+2)/5 - ((x+2)/5)), 0),
]
for a_, b_ in CK:
    assert simplify(a_ - b_) == 0, (a_, b_)
assert solve(Eq((7 - 5*x), -3), x) == [2]
assert sorted(solve(diff(x**3 - 3*x, x), x)) == [-1, 1]
