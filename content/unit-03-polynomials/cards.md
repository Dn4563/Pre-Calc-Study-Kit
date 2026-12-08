# Deck 1: Power and Polynomial Graphs

> A polynomial's graph is decided by two things you can read off the equation: its leading term (which sets the ends) and its factors (which set where and how it meets the x-axis).

## Power functions

> A power function is one term, a·xⁿ. The power n alone decides symmetry, the ends and the domain.

| Term | Definition | Hook |
|---|---|---|
| Power function | A single term a·xⁿ: a constant times x raised to a fixed real power. The power decides the shape, the symmetry and the ends. | −3x⁴, 2x¹ᐟ² and x⁻¹ all qualify |
| Even power symmetry | When n is even, a·xⁿ gives the same output for x and −x, so the graph mirrors across the y-axis. Why: (−x)ⁿ = xⁿ when n is even. | x⁴: f(2) = f(−2) = 16 |
| Odd power symmetry | When n is odd, a·xⁿ gives opposite outputs for x and −x, so the graph is symmetric about the origin. Why: (−x)ⁿ = −xⁿ when n is odd. | x³: f(2) = 8, f(−2) = −8 |
| Negative exponent power function | a·x⁻ⁿ means a/xⁿ, so x = 0 is not allowed: the graph breaks there with a vertical asymptote at x = 0 and levels off toward y = 0 at the ends. | x⁻² = 1/x² |
| Rational exponent power function | xᵐᐟⁿ is the nth root of xᵐ. If the root n is even, negative x is not allowed; if n is odd, every x works. | x¹ᐟ² = √x needs x ≥ 0; x¹ᐟ³ = ∛x takes every x |

## Polynomial graphs

> The leading term sets the ends; the degree caps the number of turns.

| Term | Definition | Hook |
|---|---|---|
| Polynomial function | A sum of terms a·xⁿ where every power n is a whole number (0, 1, 2, …). Its degree is the largest power. | 4x³ − x + 7 has degree 3 |
| Leading term test | The term with the highest power controls both ends of the graph. Even degree: the ends go the same way. Odd degree: opposite ways. A positive leading coefficient sends the right end up. | −x⁴: both ends down; x³: left down, right up |
| Turning points | Points where the graph switches between rising and falling (relative maxima and minima). A degree-n polynomial has at most n − 1 of them. | A cubic turns 0 or 2 times, never 3 |
| Degree from a graph | Read the degree off a graph: it is at least (turning points + 1) and at least the number of x-intercepts. Ends going the same way mean even degree. | 3 turns and both ends up: degree 4 or more, even |

## Zeros and multiplicity

> Each factor (x − c) is a zero at c. How many times it repeats decides whether the graph crosses or bounces.

| Term | Definition | Hook |
|---|---|---|
| Zeros and linear factors | If x = c is a zero, then (x − c) is a factor and the graph meets the x-axis at c. Why: plugging in c makes that factor 0, so the whole product is 0. | (x − 5)(x + 1): zeros 5 and −1 |
| Multiplicity | How many times a zero's factor appears: in (x − 3)²(x + 1), the zero 3 counts twice and −1 once. | x²(x − 4)³: 0 twice, 4 three times |
| Even multiplicity (touches) | A zero that repeats an even number of times: the graph touches the x-axis there and turns back (bounces). Why: (x − c)² never changes sign. | (x + 2)² bounces at −2 |
| Odd multiplicity (crosses) | A zero that appears an odd number of times: the graph crosses the x-axis there. With 3 or more it flattens out as it crosses. | x³ crosses at 0 with a flat S |

# Deck 2: Dividing Polynomials

> Dividing a polynomial works like long division of numbers. It's the tool for testing zeros and breaking a big polynomial into smaller pieces.

## Division

> Long division works for any divisor; synthetic division is the shortcut for dividing by (x − c).

| Term | Definition | Hook |
|---|---|---|
| Polynomial long division | Divide the leading terms, multiply back, subtract, bring down, repeat, just like long division of numbers. The leftover goes over the divisor. | (x² + 5x + 8) ÷ (x + 2) = x + 3 + 2/(x + 2) |
| Missing-term placeholder | When a power is skipped, write it with a 0 coefficient (x³ + 0x² − 2x + 1) so the columns line up. Skipping it shifts every number after it. | x³ − 8 → 1, 0, 0, −8 |
| Synthetic division | A shortcut for dividing by (x − c): put c in the box, bring down the first coefficient, multiply by c, add down the next column, repeat. The last number is the remainder. | Dividing by x + 3 puts −3 in the box |

## Remainder and Factor Theorems

> The remainder from dividing by (x − c) is f(c). A remainder of 0 means (x − c) is a factor.

| Term | Definition | Hook |
|---|---|---|
| Remainder Theorem | When f(x) is divided by (x − c), the remainder equals f(c). Why: f(x) = (x − c)q(x) + r, and at x = c the first part is 0. | f(x) ÷ (x − 3) leaves f(3) |
| Factor Theorem | (x − c) divides f(x) evenly exactly when f(c) = 0. So a remainder of 0 means you found a factor and a zero. | f(1) = 0 → (x − 1) is a factor |
| Depressed polynomial | The quotient left after dividing out a known factor. Its degree is one less, so you keep factoring it. | x³ − 7x + 6 ÷ (x − 2) leaves x² + 2x − 3 |

# Deck 3: Finding All Zeros

> To find every zero: list candidates (Rational Zero Theorem), narrow them (Descartes), test with synthetic division, then finish the last quadratic with factoring or the quadratic formula.

## Rational zeros

> Candidates come from the constant and the leading coefficient; testing tells you which are real.

| Term | Definition | Hook |
|---|---|---|
| Rational Zero Theorem | With integer coefficients, every rational zero is ±p/q, where p divides the constant term and q divides the leading coefficient. It gives a list of candidates to test. | 2x³ + … − 6: ±1, 2, 3, 6, 1/2, 3/2 |
| Testing candidates | Try the ±p/q candidates by plugging in or with synthetic division. A remainder of 0 means you found a zero; then continue with the smaller quotient. | f(c) = 0 → keep c |

## Descartes' Rule of Signs

> Sign changes tell you how many positive and negative real zeros to expect.

| Term | Definition | Hook |
|---|---|---|
| Descartes' Rule (positive zeros) | Write f(x) in standard form and count the sign changes between terms. The number of positive real zeros equals that count or is less by an even number. | + − + : 2 changes → 2 or 0 positive zeros |
| Descartes' Rule (negative zeros) | Replace x with −x (odd powers flip sign), then count the sign changes. That's the number of negative real zeros, or less by an even number. | f(−x) for 2x³ + 5x² − x + 4 is −2x³ + 5x² + x + 4 |

## Irrational and complex zeros

> Once you're down to a quadratic, the quadratic formula finishes the job; irrational and complex zeros come in pairs.

| Term | Definition | Hook |
|---|---|---|
| Irrational zeros | When the leftover quadratic won't factor, use the quadratic formula. They come in pairs a ± √b. | x² − 2x − 1 = 0 → 1 ± √2 |
| Fundamental Theorem of Algebra | A polynomial of degree n (n ≥ 1) has exactly n complex zeros, counting repeats. Real numbers count as complex numbers too. | A degree 4 polynomial has 4 zeros |
| Complex Conjugate Root Theorem | If a + bi is a zero of a polynomial with real coefficients, so is a − bi. Why: the i parts must cancel to leave real coefficients. | 2 − 3i is a zero → 2 + 3i is too |
| Irrational conjugate zeros | With rational coefficients, a + √b and a − √b come together: if 3 + √5 is a zero, so is 3 − √5. | 4 − √2 → 4 + √2 |
| Writing a polynomial from zeros | Turn each zero c into a factor (x − c), add any conjugates and repeats, then multiply. Multiply conjugate pairs first: they give a quadratic with no i or √. | Zeros ±i → (x − i)(x + i) = x² + 1 |
| Irreducible quadratic factor | A quadratic with real coefficients and no real zeros (negative discriminant), like x² + 4. Factoring over the reals stops there; its zeros are complex. | x² + 9 = (x + 3i)(x − 3i) only over the complex numbers |

# Deck 4: Rational Functions

> A rational function is a fraction of polynomials. Its graph has breaks where the bottom is 0: a hole if the factor cancels, a vertical asymptote if it doesn't.

## Domain, holes and vertical asymptotes

> Factor top and bottom first. Every zero of the bottom is out of the domain.

| Term | Definition | Hook |
|---|---|---|
| Rational function | A fraction p(x)/q(x) of two polynomials, defined wherever the bottom q(x) is not 0. | (x + 1)/(x² − 9), domain x ≠ ±3 |
| Vertical asymptote | A vertical line x = a that the graph runs up or down alongside. It comes from a bottom factor (x − a) that doesn't cancel. Why: near a you divide by a tiny number. | 1/(x − 4): x = 4 |
| Hole | A single missing point, where a factor cancels from the top and the bottom. Find its y by plugging x into the simplified function. | (x² − 4)/(x − 2) = x + 2 with a gap at (2, 4) |
| Behavior near a vertical asymptote | Check the sign of f just left and right of the line. An odd power like (x − a) gives opposite directions; an even power like (x − a)² sends both sides the same way. | 1/x: −∞ on the left, ∞ on the right |

## Horizontal and slant asymptotes

> Compare the degree of the top (n) with the degree of the bottom (m).

| Term | Definition | Hook |
|---|---|---|
| Horizontal asymptote (bottom-heavy) | If the top's degree is less than the bottom's, the bottom grows faster, so the graph levels off at y = 0. | (5x + 3)/(x² − 1): y = 0 |
| Horizontal asymptote (equal degrees) | If top and bottom have the same degree, the graph levels off at y = (top's leading coefficient)/(bottom's leading coefficient). | (6x² − x)/(3x² + 4): y = 2 |
| No horizontal asymptote (top-heavy) | If the top's degree is bigger, the outputs keep growing, so the graph never levels off. Bigger by exactly 1 means a slant asymptote. | (x³ + 1)/(x² − 4): none |
| Slant asymptote | When the top's degree is exactly 1 more than the bottom's, divide: the quotient, without the remainder, is the slanted line the graph approaches. | (x² + 3x + 1)/(x + 1): y = x + 2 |
| Intercepts of a rational function | x-intercepts: zeros of the top that don't cancel. y-intercept: f(0), if 0 is in the domain. | (x − 4)/(x + 2): x-int 4, y-int −2 |

# Deck 5: Nonlinear Inequalities

> Polynomial and rational inequalities are solved with a sign chart: find where the expression is 0 or undefined, then test each interval.

## Sign charts

> The sign can only change at a zero or where the expression is undefined.

| Term | Definition | Hook |
|---|---|---|
| Critical numbers | The x-values where an expression equals 0 or is undefined. They split the number line into intervals where the sign stays the same. | (x + 2)/(x − 5): −2 and 5 |
| Sign chart | Mark the critical numbers on a number line, test one x in each interval, and keep the intervals whose sign matches the inequality. | (x − 1)(x + 4) < 0: test 0 → −4 < 0 ✓ |
| Including endpoints | With ≤ or ≥, include the zeros of the top (they make the expression 0). Never include zeros of the bottom: the expression is undefined there. | (x − 3)/(x + 1) ≤ 0 → (−1, 3] |
| Don't multiply by the denominator | Multiplying an inequality by an expression like (x − 1) flips the sign for some x and not others. Instead, move everything to one side, combine into one fraction, and use a sign chart. | 2/(x − 1) > 1 → (3 − x)/(x − 1) > 0 |
