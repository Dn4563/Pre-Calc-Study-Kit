"""Unit 3: Power, Polynomial and Rational Functions. Topics and order from the class Unit 3 guided notes (Days 1-18):
power functions (including negative and rational exponents), graphing polynomials, zeros and multiplicity, dividing
polynomials (long and synthetic), the Remainder and Factor Theorems, the Rational Zero Theorem, irrational zeros and
Descartes' Rule of Signs, complex zeros and the Fundamental Theorem of Algebra, writing polynomials from zeros,
graphing rational functions (holes, vertical, horizontal and slant asymptotes), polynomial and rational inequalities.
Problems are our own."""
DIR = "unit-03-polynomials"
KEY = "C"

DECKS = [
 ("Power and Polynomial Graphs", "A polynomial's graph is decided by two things you can read off the equation: its leading term (which sets the ends) and its factors (which set where and how it meets the x-axis).", [
  ("Power functions", "A power function is one term, a·x^n. The power n alone decides symmetry, the ends and the domain.", [
   ("Power function", "A single term a·x^n: a constant times x raised to a fixed real power. The power decides the shape, the symmetry and the ends.", "−3x^4, 2x^(1/2) and x^−1 all qualify",
    ("Which is a power function?", "f(x) = 5x^(2/3)", [("f(x) = 2^x", "The variable is in the exponent: that's exponential."), ("f(x) = x^2 + 1", "Two terms; this needs exactly one term a·x^n."), ("f(x) = 3x^2 − x", "Two terms.")],
     "One term, a constant times x to a fixed power: 5x^(2/3) qualifies.")),
   ("Even power symmetry", "When n is even, a·x^n gives the same output for x and −x, so the graph mirrors across the y-axis. Why: (−x)^n = x^n when n is even.", "x^4: f(2) = f(−2) = 16",
    ("f(x) = −2x^6 passes through (1, −2). Which point must also be on it?", "(−1, −2)", [("(−1, 2)", "That's origin symmetry, which odd powers have."), ("(1, 2)", "x = 1 can't have two outputs."), ("(−2, −1)", "Swapping x and y gives the inverse, not a symmetric point.")],
     "Even power: f(−1) = −2(−1)^6 = −2, the same as f(1).")),
   ("Odd power symmetry", "When n is odd, a·x^n gives opposite outputs for x and −x, so the graph is symmetric about the origin. Why: (−x)^n = −x^n when n is odd.", "x^3: f(2) = 8, f(−2) = −8",
    ("f(x) = 4x^5 passes through (1, 4). Which point must also be on it?", "(−1, −4)", [("(−1, 4)", "That's y-axis symmetry; odd powers flip the sign."), ("(−4, −1)", "Swapping coordinates gives the inverse."), ("(1, −4)", "x = 1 can only have one output.")],
     "f(−1) = 4(−1)^5 = −4.")),
   ("Negative exponent power function", "a·x^−n means a/x^n, so x = 0 is not allowed: the graph breaks there with a vertical asymptote at x = 0 and levels off toward y = 0 at the ends.", "x^−2 = 1/x^2",
    ("Which describes f(x) = 3x^−2?", "Domain x ≠ 0; range (0, ∞)", [("Domain all reals; range (0, ∞)", "x = 0 would mean dividing by 0."), ("Domain x ≠ 0; range all reals", "3/x^2 is never negative or 0."), ("Domain x > 0; range (0, ∞)", "Negative x works: 3/(−1)^2 = 3.")],
     "3x^−2 = 3/x^2: x ≠ 0, and the output is always positive.")),
   ("Rational exponent power function", "x^(m/n) is the nth root of x^m. If the root n is even, negative x is not allowed; if n is odd, every x works.", "x^(1/2) = √x needs x ≥ 0; x^(1/3) = ∛x takes every x",
    ("What is the domain of f(x) = x^(3/4)?", "[0, ∞)", [("(−∞, ∞)", "The 4 in the denominator is an even root: no negatives."), ("(0, ∞)", "0^(3/4) = 0 is fine, so include 0."), ("[0, 3/4]", "The exponent doesn't put an upper limit on x.")],
     "x^(3/4) = ⁴√(x^3): an even root needs x ≥ 0.")),
  ]),
  ("Polynomial graphs", "The leading term sets the ends; the degree caps the number of turns.", [
   ("Polynomial function", "A sum of terms a·x^n where every power n is a whole number (0, 1, 2, …). Its degree is the largest power.", "4x^3 − x + 7 has degree 3",
    ("Which is NOT a polynomial function?", "f(x) = x^2 + 3/x", [("f(x) = 7", "A constant is degree 0: it still counts."), ("f(x) = (1/2)x^3 − x", "Fraction coefficients are fine; the powers are whole numbers."), ("f(x) = √2·x^4 + 1", "√2 is only a coefficient.")],
     "3/x = 3x^−1: a negative power isn't allowed.")),
   ("Leading term test", "The term with the highest power controls both ends of the graph. Even degree: the ends go the same way. Odd degree: opposite ways. A positive leading coefficient sends the right end up.", "−x^4: both ends down; x^3: left down, right up",
    ("f(x) = −2x^4 + 9x^3 − x. As x → −∞, what does f(x) do?", "f(x) → −∞", [("f(x) → ∞", "Even degree with a negative leading coefficient: both ends go down."), ("f(x) → 0, leveling off", "Polynomials don't level off."), ("f(x) → 9", "The 9x^3 term doesn't control the ends.")],
     "Leading term −2x^4: even degree, negative, so both ends fall.")),
   ("Turning points", "Points where the graph switches between rising and falling (relative maxima and minima). A degree-n polynomial has at most n − 1 of them.", "A cubic turns 0 or 2 times, never 3",
    ("What is the most turns f(x) = x^5 − 4x^3 + 2 can have?", "4", [("5", "At most n − 1 = 4."), ("3", "3 comes from the x^3 term; use the degree, 5."), ("2", "Count from the degree, not the number of terms.")],
     "Degree 5, so at most 5 − 1 = 4.")),
   ("Degree from a graph", "Read the degree off a graph: it is at least (turning points + 1) and at least the number of x-intercepts. Ends going the same way mean even degree.", "3 turns and both ends up: degree 4 or more, even",
    ("A graph rises on both ends and has 3 turning points. What is its least possible degree?", "4", [("3", "Both ends up means even degree."), ("5", "Odd degree sends the ends opposite ways."), ("2", "A degree 2 graph turns only once.")],
     "3 turns needs degree ≥ 4, and the ends say even: 4.")),
  ]),
  ("Zeros and multiplicity", "Each factor (x − c) is a zero at c. How many times it repeats decides whether the graph crosses or bounces.", [
   ("Zeros and linear factors", "If x = c is a zero, then (x − c) is a factor and the graph meets the x-axis at c. Why: plugging in c makes that factor 0, so the whole product is 0.", "(x − 5)(x + 1): zeros 5 and −1",
    ("f(x) = x^3 − 4x. What are its zeros?", "0, 2, −2", [("2, −2", "x is a factor too: x(x^2 − 4)."), ("0, 4, −4", "x^2 − 4 = 0 gives ±2, not ±4."), ("0, 2", "x^2 = 4 has two roots: ±2.")],
     "x(x − 2)(x + 2) = 0.")),
   ("Multiplicity", "How many times a zero's factor appears: in (x − 3)^2(x + 1), the zero 3 counts twice and −1 once.", "x^2(x − 4)^3: 0 twice, 4 three times",
    ("f(x) = x^4 − 6x^3 + 9x^2. How many times does the zero x = 3 count?", "2", [("1", "x^2 − 6x + 9 = (x − 3)^2: it appears twice."), ("3", "3 is the zero, not the count."), ("4", "4 is the degree of the whole polynomial.")],
     "x^2(x^2 − 6x + 9) = x^2(x − 3)^2.")),
   ("Even multiplicity (touches)", "A zero that repeats an even number of times: the graph touches the x-axis there and turns back (bounces). Why: (x − c)^2 never changes sign.", "(x + 2)^2 bounces at −2",
    ("f(x) = (x + 2)^2(x − 1). What happens at x = −2?", "It touches the axis and turns back", [("It crosses the axis", "(x + 2)^2 doesn't change sign, so it can't cross."), ("It crosses, flattening into an S shape", "That's odd multiplicity 3 or more."), ("It has a vertical asymptote", "Polynomials have no asymptotes.")],
     "Even multiplicity (2): touch and turn.")),
   ("Odd multiplicity (crosses)", "A zero that appears an odd number of times: the graph crosses the x-axis there. With 3 or more it flattens out as it crosses.", "x^3 crosses at 0 with a flat S",
    ("At which zero does f(x) = x^3(x − 4)^2 cross the x-axis?", "x = 0 only", [("x = 4 only", "(x − 4)^2 has even multiplicity: it touches."), ("Both x = 0 and x = 4", "x = 4 only touches."), ("Neither zero", "x^3 is odd: it crosses at 0.")],
     "0 has multiplicity 3 (cross, flattened); 4 has multiplicity 2 (touch).")),
  ]),
 ]),
 ("Dividing Polynomials", "Dividing a polynomial works like long division of numbers. It's the tool for testing zeros and breaking a big polynomial into smaller pieces.", [
  ("Division", "Long division works for any divisor; synthetic division is the shortcut for dividing by (x − c).", [
   ("Polynomial long division", "Divide the leading terms, multiply back, subtract, bring down, repeat, just like long division of numbers. The leftover goes over the divisor.", "(x^2 + 5x + 8) ÷ (x + 2) = x + 3 + 2/(x + 2)",
    ("(x^2 + 5x + 8) ÷ (x + 2) = ?", "x + 3 + 2/(x + 2)", [("x + 3", "There's a remainder: (x + 2)(x + 3) = x^2 + 5x + 6, not + 8."), ("x + 7 + 22/(x + 2)", "Subtract 2x from 5x, don't add: 5x − 2x = 3x."), ("x + 3 + 2/x", "The remainder goes over the whole divisor, x + 2.")],
     "x(x + 2) = x^2 + 2x; 5x − 2x = 3x; 3(x + 2) = 3x + 6; 8 − 6 = 2.")),
   ("Missing-term placeholder", "When a power is skipped, write it with a 0 coefficient (x^3 + 0x^2 − 2x + 1) so the columns line up. Skipping it shifts every number after it.", "x^3 − 8 → 1, 0, 0, −8",
    ("To divide x^3 − 8 by x − 2 synthetically, which row of coefficients do you write?", "1, 0, 0, −8", [("1, −8", "The missing x^2 and x terms need 0s."), ("1, 0, −8", "Two powers are missing: x^2 and x."), ("1, 0, 0, −8, 2", "The 2 from x − 2 goes in the box, not the row.")],
     "x^3 + 0x^2 + 0x − 8.")),
   ("Synthetic division", "A shortcut for dividing by (x − c): put c in the box, bring down the first coefficient, multiply by c, add down the next column, repeat. The last number is the remainder.", "Dividing by x + 3 puts −3 in the box",
    ("(2x^3 − 3x^2 + 4) ÷ (x − 2) = ?", "2x^2 + x + 2 + 8/(x − 2)", [("2x^2 − 7x + 14 − 24/(x − 2)", "Dividing by x − 2 puts +2 in the box, not −2."), ("2x + 1 + 6/(x − 2)", "There's no x term: write 0 for it."), ("2x^2 + x + 2", "The last number, 8, is a remainder.")],
     "Row 2, −3, 0, 4 with 2 in the box: 2, 1, 2 | 8.")),
  ]),
  ("Remainder and Factor Theorems", "The remainder from dividing by (x − c) is f(c). A remainder of 0 means (x − c) is a factor.", [
   ("Remainder Theorem", "When f(x) is divided by (x − c), the remainder equals f(c). Why: f(x) = (x − c)q(x) + r, and at x = c the first part is 0.", "f(x) ÷ (x − 3) leaves f(3)",
    ("f(x) = x^4 − 3x^2 + x − 5. What is the remainder when f is divided by x + 2?", "−3", [("1", "Dividing by x + 2 means c = −2; f(2) = 1."), ("−35", "(−2)^4 = +16, not −16."), ("21", "−3x^2 at x = −2 is −3·4 = −12.")],
     "f(−2) = 16 − 12 − 2 − 5 = −3.")),
   ("Factor Theorem", "(x − c) divides f(x) evenly exactly when f(c) = 0. So a remainder of 0 means you found a factor and a zero.", "f(1) = 0 → (x − 1) is a factor",
    ("Which is a factor of f(x) = x^3 − 2x^2 − 5x + 6?", "x + 2", [("x − 2", "f(2) = 8 − 8 − 10 + 6 = −4, not 0."), ("x + 1", "f(−1) = −1 − 2 + 5 + 6 = 8, not 0."), ("x + 3", "f(−3) = −24, not 0.")],
     "f(−2) = −8 − 8 + 10 + 6 = 0. (x − 1) and (x − 3) are the other factors.")),
   ("Depressed polynomial", "The quotient left after dividing out a known factor. Its degree is one less, so you keep factoring it.", "x^3 − 7x + 6 ÷ (x − 2) leaves x^2 + 2x − 3",
    ("x = 2 is a zero of f(x) = x^3 − 7x + 6. After synthetic division by 2, what is left?", "x^2 + 2x − 3", [("x^2 − 2x − 3", "Add down the columns: 0 + 2 = +2."), ("x − 5", "Write 0 for the missing x^2 term."), ("x^3 + 2x − 3", "Dividing lowers the degree by one.")],
     "Row 1, 0, −7, 6 with 2: 1, 2, −3 | 0. Then x^2 + 2x − 3 = (x + 3)(x − 1).")),
  ]),
 ]),
 ("Finding All Zeros", "To find every zero: list candidates (Rational Zero Theorem), narrow them (Descartes), test with synthetic division, then finish the last quadratic with factoring or the quadratic formula.", [
  ("Rational zeros", "Candidates come from the constant and the leading coefficient; testing tells you which are real.", [
   ("Rational Zero Theorem", "With integer coefficients, every rational zero is ±p/q, where p divides the constant term and q divides the leading coefficient. It gives a list of candidates to test.", "2x^3 + … − 6: ±1, 2, 3, 6, 1/2, 3/2",
    ("Which is NOT a possible rational zero of f(x) = 2x^3 + x^2 − 7x − 6?", "2/3", [("3/2", "p = 3 divides 6 and q = 2 divides 2: allowed."), ("−6", "6 divides the constant: allowed."), ("1/2", "p = 1 over q = 2: allowed.")],
     "The bottom must divide the leading coefficient 2, so 3 can't be a denominator.")),
   ("Testing candidates", "Try the ±p/q candidates by plugging in or with synthetic division. A remainder of 0 means you found a zero; then continue with the smaller quotient.", "f(c) = 0 → keep c",
    ("x^3 + 2x^2 − 5x − 6 has candidates ±1, ±2, ±3, ±6. Which is an actual zero?", "x = 2", [("x = 1", "f(1) = 1 + 2 − 5 − 6 = −8."), ("x = 3", "f(3) = 27 + 18 − 15 − 6 = 24."), ("x = −2", "f(−2) = −8 + 8 + 10 − 6 = 4.")],
     "f(2) = 8 + 8 − 10 − 6 = 0. (−1 and −3 also work.)")),
  ]),
  ("Descartes' Rule of Signs", "Sign changes tell you how many positive and negative real zeros to expect.", [
   ("Descartes' Rule (positive zeros)", "Write f(x) in standard form and count the sign changes between terms. The number of positive real zeros equals that count or is less by an even number.", "+ − + : 2 changes → 2 or 0 positive zeros",
    ("f(x) = x^4 − 3x^3 + 2x^2 + x − 5. How many positive real zeros could it have?", "3 or 1", [("3", "It can also be less by 2: 3 or 1."), ("4", "Signs + − + + − change 3 times, not 4."), ("2 or 0", "An odd count 3 drops by 2s: 3, then 1.")],
     "+ to −, − to +, + to −: 3 changes → 3 or 1.")),
   ("Descartes' Rule (negative zeros)", "Replace x with −x (odd powers flip sign), then count the sign changes. That's the number of negative real zeros, or less by an even number.", "f(−x) for 2x^3 + 5x^2 − x + 4 is −2x^3 + 5x^2 + x + 4",
    ("f(x) = 2x^3 + 5x^2 − x + 4. How many negative real zeros could it have?", "1", [("2 or 0", "That's f(x)'s count: + + − + has 2 changes."), ("3 or 1", "Flip only odd powers: −2x^3 + 5x^2 + x + 4."), ("0", "−2x^3 then +5x^2 is one change.")],
     "f(−x) = −2x^3 + 5x^2 + x + 4: − + + +, one change, so exactly 1.")),
  ]),
  ("Irrational and complex zeros", "Once you're down to a quadratic, the quadratic formula finishes the job; irrational and complex zeros come in pairs.", [
   ("Irrational zeros", "When the leftover quadratic won't factor, use the quadratic formula. They come in pairs a ± √b.", "x^2 − 2x − 1 = 0 → 1 ± √2",
    ("x = 1 is a zero of x^3 − 3x^2 + x + 1. What are the other zeros?", "1 ± √2", [("−1 ± √2", "x = (2 ± √8)/2 = 1 ± √2."), ("1 ± √8", "√8 = 2√2, then divide by 2."), ("2 ± √2", "Divide both terms by 2: (2 ± 2√2)/2.")],
     "Divide by (x − 1): x^2 − 2x − 1. Quadratic formula: (2 ± √8)/2 = 1 ± √2.")),
   ("Fundamental Theorem of Algebra", "A polynomial of degree n (n ≥ 1) has exactly n complex zeros, counting repeats. Real numbers count as complex numbers too.", "A degree 4 polynomial has 4 zeros",
    ("How many complex zeros does f(x) = x^5 − x^3 + 2 have, counting multiplicity?", "5", [("3", "Count by the degree, 5, not by the number of terms."), ("2", "Real or not, every zero counts."), ("At most 5", "Exactly 5 when repeats are counted.")],
     "Degree 5 → exactly 5 complex zeros.")),
   ("Complex Conjugate Root Theorem", "If a + bi is a zero of a polynomial with real coefficients, so is a − bi. Why: the i parts must cancel to leave real coefficients.", "2 − 3i is a zero → 2 + 3i is too",
    ("A polynomial with real coefficients has zeros 4 and 2 − 3i. Which must also be a zero?", "2 + 3i", [("−2 + 3i", "Only the sign of the i part changes."), ("−4", "Real zeros don't come in pairs."), ("3 − 2i", "Keep the real part 2; flip the sign of 3i.")],
     "Conjugate of 2 − 3i is 2 + 3i.")),
   ("Irrational conjugate zeros", "With rational coefficients, a + √b and a − √b come together: if 3 + √5 is a zero, so is 3 − √5.", "4 − √2 → 4 + √2",
    ("A polynomial with rational coefficients has zeros 1 and 4 − √2. What is its least possible degree?", "3", [("2", "4 + √2 must also be a zero."), ("4", "Only one partner is added: 1, 4 − √2, 4 + √2."), ("6", "Each zero counts once.")],
     "Zeros 1, 4 − √2, 4 + √2: degree 3.")),
   ("Writing a polynomial from zeros", "Turn each zero c into a factor (x − c), add any conjugates and repeats, then multiply. Multiply conjugate pairs first: they give a quadratic with no i or √.", "Zeros ±i → (x − i)(x + i) = x^2 + 1",
    ("Which polynomial with real coefficients has zeros 2 and i?", "x^3 − 2x^2 + x − 2", [("x^2 − (2 + i)x + 2i", "Real coefficients need −i as a zero too."), ("x^3 − 2x^2 − x + 2", "(x − i)(x + i) = x^2 + 1, not x^2 − 1."), ("x^3 + 2x^2 + x + 2", "The zero 2 gives (x − 2).")],
     "(x − 2)(x^2 + 1) = x^3 − 2x^2 + x − 2.")),
   ("Irreducible quadratic factor", "A quadratic with real coefficients and no real zeros (negative discriminant), like x^2 + 4. Factoring over the reals stops there; its zeros are complex.", "x^2 + 9 = (x + 3i)(x − 3i) only over the complex numbers",
    ("Factor x^3 + 9x completely over the real numbers.", "x(x^2 + 9)", [("x(x + 3)(x − 3)", "x^2 + 9 is a sum, not a difference of squares."), ("x(x + 3)^2", "(x + 3)^2 = x^2 + 6x + 9."), ("(x + 3i)(x − 3i)", "That leaves out x, and uses complex numbers.")],
     "GCF x, and x^2 + 9 has no real zeros.")),
  ]),
 ]),
 ("Rational Functions", "A rational function is a fraction of polynomials. Its graph has breaks where the bottom is 0: a hole if the factor cancels, a vertical asymptote if it doesn't.", [
  ("Domain, holes and vertical asymptotes", "Factor top and bottom first. Every zero of the bottom is out of the domain.", [
   ("Rational function", "A fraction p(x)/q(x) of two polynomials, defined wherever the bottom q(x) is not 0.", "(x + 1)/(x^2 − 9), domain x ≠ ±3",
    ("f(x) = (x + 1)/(x^2 − 9). What is its domain?", "All reals except ±3", [("All reals except 3", "x^2 − 9 = 0 at x = 3 and −3."), ("All reals except −1", "The top can be 0; the bottom can't."), ("All reals except 9", "Solve x^2 = 9: x = ±3.")],
     "x^2 − 9 = (x − 3)(x + 3).")),
   ("Vertical asymptote", "A vertical line x = a that the graph runs up or down alongside. It comes from a bottom factor (x − a) that doesn't cancel. Why: near a you divide by a tiny number.", "1/(x − 4): x = 4",
    ("f(x) = (x − 2)/((x + 1)(x − 2)). Where is the vertical asymptote?", "x = −1", [("x = 2", "x − 2 cancels: that's a hole."), ("x = −1 and x = 2", "Only factors left after canceling give asymptotes."), ("y = 0", "y = 0 is the horizontal asymptote.")],
     "Cancel (x − 2): 1/(x + 1).")),
   ("Hole", "A single missing point, where a factor cancels from the top and the bottom. Find its y by plugging x into the simplified function.", "(x^2 − 4)/(x − 2) = x + 2 with a gap at (2, 4)",
    ("f(x) = (x^2 − 4)/(x − 2). Where is the hole?", "(2, 4)", [("(2, 0)", "Plug 2 into the simplified x + 2: 4."), ("(−2, 0)", "−2 is the x-intercept."), ("Asymptote x = 2", "x − 2 cancels, so it's a hole.")],
     "(x − 2)(x + 2)/(x − 2) = x + 2; at x = 2, y = 4.")),
   ("Behavior near a vertical asymptote", "Check the sign of f just left and right of the line. An odd power like (x − a) gives opposite directions; an even power like (x − a)^2 sends both sides the same way.", "1/x: −∞ on the left, ∞ on the right",
    ("f(x) = 1/(x − 3)^2. As x → 3 from either side, what does f(x) do?", "→ ∞ on both sides", [("→ −∞ on the left, ∞ on the right", "(x − 3)^2 is positive on both sides."), ("→ 0", "Dividing by a tiny number gives a huge number."), ("→ 3", "x = 3 isn't in the domain; outputs blow up.")],
     "The bottom is a tiny positive number on both sides.")),
  ]),
  ("Horizontal and slant asymptotes", "Compare the degree of the top (n) with the degree of the bottom (m).", [
   ("Horizontal asymptote (bottom-heavy)", "If the top's degree is less than the bottom's, the bottom grows faster, so the graph levels off at y = 0.", "(5x + 3)/(x^2 − 1): y = 0",
    ("f(x) = (5x + 3)/(x^2 − 1). What is its horizontal asymptote?", "y = 0", [("y = 5", "Top degree 1 < bottom degree 2: y = 0."), ("None", "Bottom-heavy always gives y = 0."), ("x = ±1", "Those are vertical asymptotes.")],
     "n = 1 < m = 2.")),
   ("Horizontal asymptote (equal degrees)", "If top and bottom have the same degree, the graph levels off at y = (top's leading coefficient)/(bottom's leading coefficient).", "(6x^2 − x)/(3x^2 + 4): y = 2",
    ("f(x) = (6x^2 − x)/(3x^2 + 4). What is its horizontal asymptote?", "y = 2", [("y = 0", "Equal degrees: divide the leading coefficients."), ("y = 6", "Divide by the bottom's 3."), ("y = −1/4", "Use leading coefficients, not the other terms.")],
     "6/3 = 2.")),
   ("No horizontal asymptote (top-heavy)", "If the top's degree is bigger, the outputs keep growing, so the graph never levels off. Bigger by exactly 1 means a slant asymptote.", "(x^3 + 1)/(x^2 − 4): none",
    ("f(x) = (x^3 + 1)/(x^2 − 4). Which is true?", "No horizontal asymptote", [("Horizontal asymptote y = 1", "Degrees 3 and 2 aren't equal."), ("y = 0", "That's when the bottom is bigger."), ("y = −1/4", "Constants don't decide asymptotes.")],
     "n = 3 > m = 2: no horizontal asymptote (a slant one instead).")),
   ("Slant asymptote", "When the top's degree is exactly 1 more than the bottom's, divide: the quotient, without the remainder, is the slanted line the graph approaches.", "(x^2 + 3x + 1)/(x + 1): y = x + 2",
    ("f(x) = (x^2 + 3x + 1)/(x + 1). What is its slant asymptote?", "y = x + 2", [("y = x + 3", "Finish dividing: (x + 1)(x + 2) = x^2 + 3x + 2."), ("y = x + 2 − 1/(x + 1)", "Drop the remainder; the asymptote is just the line."), ("y = 1", "Degrees differ by 1, so it's slanted.")],
     "x^2 + 3x + 1 = (x + 1)(x + 2) − 1.")),
   ("Intercepts of a rational function", "x-intercepts: zeros of the top that don't cancel. y-intercept: f(0), if 0 is in the domain.", "(x − 4)/(x + 2): x-int 4, y-int −2",
    ("f(x) = (x − 4)/(x^2 + x − 2). What are its intercepts?", "x-int (4, 0); y-int (0, 2)", [("x-int (4, 0); y-int (0, −2)", "f(0) = −4/(−2) = +2."), ("x-int (−2, 0) and (1, 0); y-int (0, 2)", "Zeros of the bottom are asymptotes, not intercepts."), ("x-int (4, 0); no y-int", "0 is in the domain, so f(0) exists.")],
     "Top zero 4; f(0) = −4/−2 = 2.")),
  ]),
 ]),
 ("Nonlinear Inequalities", "Polynomial and rational inequalities are solved with a sign chart: find where the expression is 0 or undefined, then test each interval.", [
  ("Sign charts", "The sign can only change at a zero or where the expression is undefined.", [
   ("Critical numbers", "The x-values where an expression equals 0 or is undefined. They split the number line into intervals where the sign stays the same.", "(x + 2)/(x − 5): −2 and 5",
    ("What are the critical numbers of (x + 2)/(x − 5) ≥ 0?", "x = −2 and x = 5", [("x = −2 only", "The bottom's zero, 5, also splits the line."), ("x = 2 and x = −5", "Set each factor to 0: x + 2 = 0 → −2."), ("x = 5 only", "The top's zero, −2, counts too.")],
     "Top 0 at −2; bottom 0 at 5.")),
   ("Sign chart", "Mark the critical numbers on a number line, test one x in each interval, and keep the intervals whose sign matches the inequality.", "(x − 1)(x + 4) < 0: test 0 → −4 < 0 ✓",
    ("Solve (x − 1)(x + 4) < 0.", "(−4, 1)", [("(−∞, −4) ∪ (1, ∞)", "Those intervals give positive values."), ("[−4, 1]", "< is strict: the endpoints give 0, which isn't < 0."), ("(−1, 4)", "The zeros are 1 and −4.")],
     "Test x = 0: (−1)(4) = −4 < 0, so the middle interval.")),
   ("Including endpoints", "With ≤ or ≥, include the zeros of the top (they make the expression 0). Never include zeros of the bottom: the expression is undefined there.", "(x − 3)/(x + 1) ≤ 0 → (−1, 3]",
    ("Solve (x − 3)/(x + 1) ≤ 0.", "(−1, 3]", [("[−1, 3]", "x = −1 makes the bottom 0: never include it."), ("(−1, 3)", "x = 3 makes it 0, and ≤ allows 0."), ("(−∞, −1) ∪ [3, ∞)", "Test x = 0: −3/1 < 0, so the middle interval works.")],
     "Critical −1 and 3; the middle tests negative.")),
   ("Don't multiply by the denominator", "Multiplying an inequality by an expression like (x − 1) flips the sign for some x and not others. Instead, move everything to one side, combine into one fraction, and use a sign chart.", "2/(x − 1) > 1 → (3 − x)/(x − 1) > 0",
    ("Solve 2/(x − 1) > 1.", "(1, 3)", [("(−∞, 3)", "x < 1 makes 2/(x − 1) negative, not > 1."), ("(3, ∞)", "Test x = 4: 2/3 is not > 1."), ("(−∞, 1) ∪ (3, ∞)", "Test x = 2: 2/1 = 2 > 1, so the middle works.")],
     "2/(x − 1) − 1 = (3 − x)/(x − 1) > 0: critical 1 and 3, middle positive.")),
  ]),
 ]),
]

GUIDE = {
 "flows": [
  {"id": "W1", "deck": 1, "title": "Worked example: sketch f(x) = x^3 − 4x^2 + 4x", "steps": ["Factor: x(x^2 − 4x + 4) = x(x − 2)^2", "Zeros: 0 (multiplicity 1, crosses) and 2 (multiplicity 2, touches)", "Leading term x^3: left end down, right end up", "y-intercept f(0) = 0", "Sketch: up through 0, turn, touch at 2, rise"]},
  {"id": "W2", "deck": 2, "title": "Worked example: (x^3 − 7x + 6) ÷ (x − 2), synthetic", "steps": ["Row with a 0 for x^2: 1, 0, −7, 6; put 2 in the box", "Bring down 1", "1·2 = 2; 0 + 2 = 2", "2·2 = 4; −7 + 4 = −3", "−3·2 = −6; 6 − 6 = 0 (remainder)", "Quotient x^2 + 2x − 3; remainder 0 so (x − 2) is a factor"]},
  {"id": "W3", "deck": 3, "title": "Worked example: all zeros of f(x) = 2x^3 − 3x^2 − 8x − 3", "steps": ["Candidates ±p/q: ±1, ±3, ±1/2, ±3/2", "f(−1) = −2 − 3 + 8 − 3 = 0, so −1 is a zero", "Divide by (x + 1): 2x^2 − 5x − 3", "Factor: (2x + 1)(x − 3)", "Zeros: −1, −1/2, 3"]},
  {"id": "W4", "deck": 3, "title": "Worked example: polynomial with zeros 3 and 1 + 2i", "steps": ["Add the conjugate: 1 − 2i", "(x − (1 + 2i))(x − (1 − 2i)) = (x − 1)^2 + 4 = x^2 − 2x + 5", "Multiply by (x − 3)", "x^3 − 2x^2 + 5x − 3x^2 + 6x − 15", "f(x) = x^3 − 5x^2 + 11x − 15"]},
  {"id": "W5", "deck": 4, "title": "Worked example: graph f(x) = (2x^2 − 2x)/(x^2 − 1)", "steps": ["Factor: 2x(x − 1)/((x − 1)(x + 1))", "Cancel (x − 1): 2x/(x + 1), hole at x = 1, y = 2/2 = 1 → (1, 1)", "Vertical asymptote x = −1", "Equal degrees: horizontal asymptote y = 2/1 = 2", "Intercepts: (0, 0)"]},
  {"id": "W6", "deck": 5, "title": "Worked example: solve x^3 − x^2 − 6x ≥ 0", "steps": ["Factor: x(x − 3)(x + 2) ≥ 0", "Critical numbers −2, 0, 3", "Test −3: negative; −1: positive; 1: negative; 4: positive", "Keep the positive intervals and include zeros (≥)", "[−2, 0] ∪ [3, ∞)"]},
 ],
 "tables": [
  {"title": "Zeros and the graph", "deck": 1, "rows": [["Factor", "Multiplicity", "At the zero"], ["(x − c)", "1 (odd)", "crosses"], ["(x − c)^2", "2 (even)", "touches and turns back"], ["(x − c)^3", "3 (odd)", "crosses, flattening out"]]},
  {"title": "Finding all zeros", "deck": 3, "rows": [["Step", "Tool"], ["List candidates", "Rational Zero Theorem ±p/q"], ["Narrow the list", "Descartes' Rule of Signs"], ["Test", "synthetic division (remainder 0)"], ["Finish", "factor or quadratic formula on the last quadratic"], ["Pairs", "a ± bi and a ± √b come together"]]},
  {"title": "Asymptotes of p(x)/q(x)", "deck": 4, "rows": [["Degrees", "Horizontal", "Slant"], ["top < bottom", "y = 0", "none"], ["top = bottom", "y = ratio of leading coefficients", "none"], ["top = bottom + 1", "none", "quotient from dividing"], ["top > bottom + 1", "none", "none"]]},
 ],
 "cheat": [
  {"title": "Polynomial graphs", "kind": "list", "items": ["Leading term sets the ends", "At most n − 1 turning points", "Odd multiplicity crosses; even touches", "Power functions: even n y-axis symmetry, odd n origin symmetry"]},
  {"title": "Division", "kind": "list", "items": ["Placeholder 0 for every missing power", "Synthetic: dividing by x − c puts c in the box", "Remainder Theorem: remainder = f(c)", "Factor Theorem: f(c) = 0 ⇔ (x − c) is a factor"]},
  {"title": "Zeros", "kind": "list", "items": ["Rational candidates ±p/q (p | constant, q | leading)", "Descartes: sign changes of f(x) → positive zeros; of f(−x) → negative zeros (or less by 2s)", "Degree n → exactly n complex zeros", "a + bi ↔ a − bi; a + √b ↔ a − √b"]},
  {"title": "Rational functions", "kind": "list", "items": ["Factor first; canceled factor → hole", "Leftover bottom zero → vertical asymptote", "HA: n < m → y = 0; n = m → ratio; n > m → none", "n = m + 1 → slant asymptote: divide"]},
  {"title": "Inequalities", "kind": "list", "items": ["Get 0 on one side; one fraction", "Critical numbers: zeros of top and bottom", "Test each interval", "Include top zeros for ≤ / ≥; never bottom zeros"]},
 ],
}

SETS = [("Practice Set A", [
 ("Power functions", "Which is true of f(x) = −(1/2)x^7?", "Left end up, right end down", [("Both ends down", "Odd degree: the ends go opposite ways."), ("Left end down, right end up", "The negative coefficient flips the usual odd pattern."), ("Symmetric about the y-axis", "Odd power: origin symmetry.")],
  "Odd and negative: rises to the left, falls to the right."),
 ("Multiplicity", "f(x) = −3x^3 + 6x^2. Which describes its zeros?", "0 (multiplicity 2), 2", [("0, 2, −2", "−3x^2(x − 2) has only two distinct zeros."), ("0 (multiplicity 3)", "Factor out only x^2: −3x^2(x − 2)."), ("0 (multiplicity 2), −2", "x − 2 = 0 gives +2.")],
  "−3x^2(x − 2) = 0: 0 twice (touches), 2 once (crosses)."),
 ("Multiplicity", "f(x) = x^3 − 7x^2 + 16x − 12 has the zero x = 3. What are all its zeros?", "3, and 2 (multiplicity 2)", [("3, 2, −2", "x^2 − 4x + 4 = (x − 2)^2, not (x − 2)(x + 2)."), ("3 (multiplicity 2), and 2", "Divide by (x − 3) first: x^2 − 4x + 4."), ("3, and −2 (multiplicity 2)", "(x − 2)^2 = 0 gives +2.")],
  "Synthetic with 3: 1, −4, 4 | 0. x^2 − 4x + 4 = (x − 2)^2."),
 ("Division", "(x^2 − 3x + 5) ÷ (x + 2) = ?", "x − 5 + 15/(x + 2)", [("x − 5 − 5/(x + 2)", "−5·(−2) = +10, so 5 + 10 = 15."), ("x − 1 + 3/(x + 2)", "Dividing by x + 2 puts −2 in the box."), ("x − 5 + 15/(x − 2)", "The remainder goes over the divisor, x + 2.")],
  "Box −2: 1, −5 | 15."),
 ("Division", "(x^3 + 2x^2 − 5) ÷ (x^2 + x − 1) = ?", "x + 1 − 4/(x^2 + x − 1)", [("x + 1", "(x^2 + x − 1)(x + 1) = x^3 + 2x^2 − 1, so the remainder is −4."), ("x + 3 − (2x + 2)/(x^2 + x − 1)", "Subtract: 2x^2 − x^2 = x^2, so the next term is +1."), ("x + 1 + 4/(x^2 + x − 1)", "−5 − (−1) = −4.")],
  "x(x^2 + x − 1) = x^3 + x^2 − x; left: x^2 + x − 5; 1·(x^2 + x − 1); left: −4."),
 ("Factor Theorem", "Is x + 3 a factor of f(x) = 2x^3 + 5x^2 − 4x − 3?", "Yes, f(−3) = 0", [("No, f(3) = 84", "Test c = −3 for x + 3, not 3."), ("No, f(−3) = −6", "2(−27) + 5(9) + 12 − 3 = −54 + 45 + 12 − 3 = 0."), ("Yes, f(3) = 0", "f(3) = 54 + 45 − 12 − 3 = 84; test c = −3.")],
  "f(−3) = −54 + 45 + 12 − 3 = 0."),
 ("Rational zeros", "List the possible rational zeros of f(x) = 3x^3 − x + 4.", "±1, ±2, ±4, ±1/3, ±2/3, ±4/3", [("±1, ±3, ±1/2, ±1/4, ±3/2, ±3/4", "p from the constant 4; q from the leading 3."), ("±1, ±2, ±4", "Also divide by q = 3."), ("±1, ±2, ±4, ±3, ±6, ±12", "Divide by q, don't multiply.")],
  "p: 1, 2, 4; q: 1, 3."),
 ("Descartes", "f(x) = 3x^4 − 2x^3 + x^2 − 5x + 7. Possible positive real zeros?", "4, 2 or 0", [("4", "Also less by even numbers: 4, 2, 0."), ("3 or 1", "Count again: + − + − + has 4 changes."), ("4 or 3 or 2 or 1", "The count drops by 2s only: 4, 2 or 0.")],
  "+ − + − +: 4 changes."),
 ("Complex zeros", "Find all zeros of f(x) = x^3 + 6x^2 + 10x.", "0, −3 + i, −3 − i", [("0, 3 ± i", "x = (−6 ± √(36 − 40))/2 = −3 ± i."), ("0, −3 + 2i, −3 − 2i", "√(−4) = 2i, then divide by 2: ± i."), ("−3 + i, −3 − i", "Factoring out x gives the zero 0.")],
  "x(x^2 + 6x + 10); quadratic formula: −3 ± i."),
 ("Writing polynomials", "Write a polynomial with integer coefficients and zeros 3 and 2i.", "x^3 − 3x^2 + 4x − 12", [("x^2 − (3 + 2i)x + 6i", "Real coefficients need −2i as well."), ("x^3 − 3x^2 − 4x + 12", "(x − 2i)(x + 2i) = x^2 + 4."), ("x^3 + 3x^2 + 4x + 12", "The zero 3 gives (x − 3).")],
  "(x − 3)(x^2 + 4)."),
 ("Writing polynomials", "Least-degree polynomial with zeros 3 and 1 + √5 (integer coefficients)?", "x^3 − 5x^2 + 2x + 12", [("x^2 − 2x − 4", "Include the zero 3 too."), ("x^3 − 5x^2 + 12x − 18", "(x − 1)^2 − 5, not + 5: x^2 − 2x − 4."), ("x^3 − 2x^2 − 4x + 12", "Multiply every term of x^2 − 2x − 4 by (x − 3).")],
  "(x − (1 + √5))(x − (1 − √5)) = x^2 − 2x − 4; times (x − 3): x^3 − 5x^2 + 2x + 12."),
 ("Rational functions", "f(x) = (x^2 − 25)/(2x + 8). Which is true?", "No HA; VA x = −4", [("HA y = 1/2; VA x = −4", "Top degree 2 > bottom 1: no HA."), ("No HA; VA x = −8", "2x + 8 = 0 at x = −4."), ("Hole at x = 5; VA x = −4", "x − 5 doesn't cancel: it's an x-intercept.")],
  "2x + 8 = 2(x + 4); nothing cancels."),
 ("Rational functions", "f(x) = −2x/(6x + 5). What is its horizontal asymptote?", "y = −1/3", [("y = 0", "Equal degrees: divide the leading coefficients."), ("y = 3", "Divide −2 by 6, not 6 by 2."), ("y = −2/5", "Use leading coefficients: −2 and 6.")],
  "−2/6 = −1/3."),
 ("Inequalities", "Solve (x − 9)(x − 4)(x + 5) > 0.", "(−5, 4) ∪ (9, ∞)", [("(−∞, −5) ∪ (4, 9)", "Test 0: (−9)(−4)(5) > 0, so (−5, 4) is in."), ("(4, 9)", "Test 5: (−4)(1)(10) < 0."), ("[−5, 4] ∪ [9, ∞)", "> is strict: no endpoints.")],
  "Critical −5, 4, 9; signs − + − +."),
 ("Inequalities", "Solve (x − 2)/(x − 6) < 0.", "(2, 6)", [("(−∞, 2) ∪ (6, ∞)", "Test 3: 1/(−3) < 0, so the middle."), ("[2, 6)", "< is strict, so 2 is out."), ("(−6, −2)", "The critical numbers are +2 and +6.")],
  "Middle interval negative."),
])]

WORK = [
 ("W1", "Graphing polynomials", "f(x) = 9x^4 − 12x^3 + 4x^2.", [("a", "Factor completely", "x^2(9x^2 − 12x + 4) = x^2(3x − 2)^2.", None), ("b", "Zeros with multiplicity", "0 (multiplicity 2) and 2/3 (multiplicity 2).", None), ("c", "Where does it cross the x-axis?", "Nowhere: both multiplicities are even, so it touches at 0 and 2/3.", None), ("d", "End behavior", "Degree 4, positive: both ends up.", None)]),
 ("W2", "Division", "Divide (5x^4 + 7x^3 − 3x^2 + 2) by (x + 2).", [("a", "Synthetic setup", "Box −2; row 5, 7, −3, 0, 2 (0 for the missing x).", None), ("b", "Quotient and remainder", "5, −3, 3, −6 | 14: 5x^3 − 3x^2 + 3x − 6 + 14/(x + 2).", None), ("c", "Use the Remainder Theorem: f(−2) = ?", "14.", ["14"])]),
 ("W3", "All zeros", "f(x) = x^3 − 2x^2 − 9x + 18.", [("a", "Possible rational zeros", "±1, ±2, ±3, ±6, ±9, ±18.", None), ("b", "Find all zeros", "Group: x^2(x − 2) − 9(x − 2) = (x − 2)(x − 3)(x + 3): 2, 3, −3.", None)]),
 ("W4", "Complex zeros", "f(x) = x^4 − 5x^2 − 36.", [("a", "Factor", "(x^2 − 9)(x^2 + 4) = (x − 3)(x + 3)(x^2 + 4).", None), ("b", "All zeros", "±3, ±2i.", None)]),
 ("W5", "Rational graph", "f(x) = (x^2 + x − 6)/(x^2 − 4).", [("a", "Simplify and find any hole", "(x + 3)(x − 2)/((x + 2)(x − 2)) = (x + 3)/(x + 2); hole at x = 2, y = 5/4: (2, 5/4).", None), ("b", "Asymptotes", "VA x = −2; HA y = 1.", None), ("c", "Intercepts", "x-int (−3, 0); y-int f(0) = 3/2: (0, 3/2).", None)]),
 ("W6", "Inequalities", "Solve each with a sign chart.", [("a", "x^2 − 4x − 5 ≥ 0", "(x − 5)(x + 1) ≥ 0: (−∞, −1] ∪ [5, ∞).", ["(-∞,-1]∪[5,∞)", "(−∞, −1] ∪ [5, ∞)", "(-inf,-1]u[5,inf)"]), ("b", "(x − 3)/(x + 8) > 0", "Critical −8, 3: (−∞, −8) ∪ (3, ∞).", ["(-∞,-8)∪(3,∞)", "(−∞, −8) ∪ (3, ∞)", "(-inf,-8)u(3,inf)"])]),
]

WATCH = """# Watch out

- (deck 1) The graph touches at an even-multiplicity zero: (x − 2)^2 does NOT cross.
- (deck 2) Dividing by x + 3 puts −3 in the synthetic box. And write 0 for every missing power.
- (deck 2) The remainder goes over the divisor: + r/(x − c), not + r.
- (deck 3) ±p/q: p from the constant (last term), q from the leading coefficient. Not the other way around.
- (deck 3) Descartes counts can drop by 2s: 3 sign changes means 3 or 1 positive zeros.
- (deck 3) Complex and irrational zeros come in pairs: add the partner before multiplying.
- (deck 4) Factor and cancel BEFORE naming asymptotes: a canceled factor is a hole, not an asymptote.
- (deck 5) Never include a zero of the denominator in an inequality's answer, even with ≤ or ≥.
"""
from bank_u3 import BANK, MOCK  # noqa: E402
