# Deck 1: Factoring Formulas

> The special products. Spot the pattern first (two terms? squares? cubes?), then use the formula instead of guessing.

## Special products

> Each formula works both ways: left to right factors, right to left multiplies out.

| Term | Definition | Hook |
|---|---|---|
| Difference of squares | a² − b² = (a + b)(a − b). Use it on two perfect squares with a minus between them. | x² − 81 = (x + 9)(x − 9) |
| Sum of cubes | a³ + b³ = (a + b)(a² − ab + b²). Signs: same, opposite, always positive (SOAP). | x³ + 8 = (x + 2)(x² − 2x + 4) |
| Difference of cubes | a³ − b³ = (a − b)(a² + ab + b²). Same SOAP signs: same, opposite, always positive. | x³ − 64 = (x − 4)(x² + 4x + 16) |
| Perfect square trinomial (plus) | a² + 2ab + b² = (a + b)². The middle term is twice the product of the square roots. | x² + 6x + 9 = (x + 3)² |
| Perfect square trinomial (minus) | a² − 2ab + b² = (a − b)². Squaring a difference keeps the middle term: (a − b)² is not a² − b². | (x − 4)² = x² − 8x + 16 |

# Deck 2: Exponent and Radical Rules

> Every rule comes from counting factors: x³·x² is (x·x·x)(x·x) = x⁵.

## Exponent rules

> Same base: multiply → add exponents, divide → subtract, power → multiply.

| Term | Definition | Hook |
|---|---|---|
| Product rule | xᵐ · xⁿ = xᵐ⁺ⁿ: multiplying powers of the same base adds the exponents. | x² · x⁵ = x⁷ |
| Quotient rule | xᵐ / xⁿ = xᵐ⁻ⁿ: dividing powers of the same base subtracts the exponents. | x⁹/x⁴ = x⁵ |
| Power of a power | (xᵐ)ⁿ = xᵐⁿ, and (xy)ⁿ = xⁿ yⁿ: a power outside applies to every factor inside. | (x³)² = x⁶ |
| Zero exponent | x⁰ = 1 for any x ≠ 0. Why: xⁿ/xⁿ = 1, and by the quotient rule it's x⁰. | (−5ab)⁰ = 1 |
| Negative exponent | x⁻ⁿ = 1/xⁿ: a minus in the exponent moves the factor across the fraction bar. | x⁻³ = 1/x³ |
| Rational exponent | xᵐᐟⁿ = ⁿ√(xᵐ) = (ⁿ√x)ᵐ: the bottom of the fraction is the root, the top is the power. | 8²ᐟ³ = (∛8)² = 4 |
| Product of radicals | √a · √b = √(ab) and √a/√b = √(a/b), for a, b ≥ 0. | √2 · √8 = √16 = 4 |
| Powers of i | i = √−1, i² = −1, i³ = −i, i⁴ = 1, then it repeats. For iⁿ, use the remainder of n ÷ 4. | i¹⁰: remainder 2 → −1 |
| Conjugate product | (a + bi)(a − bi) = a² + b², a real number. Why: the i terms cancel and −b²i² = +b². | (2 + i)(2 − i) = 5 |

# Deck 3: Quadratic and Function Formulas

> The formulas you plug into: no factoring luck needed.

## Quadratics

> For ax² + bx + c = 0.

| Term | Definition | Hook |
|---|---|---|
| Quadratic formula | x = (−b ± √(b² − 4ac))/(2a). It solves every quadratic, factorable or not. | x² − 2x − 1 = 0 → 1 ± √2 |
| Discriminant | b² − 4ac, the part under the root: positive → two real solutions, 0 → one, negative → two complex. | x² + 4 = 0: −16 → complex |
| Vertex x-coordinate | x = −b/(2a) gives the vertex of y = ax² + bx + c; plug it in for the y. | y = x² − 4x: x = 2 |

## Functions

> Rate of change, composition and inverses.

| Term | Definition | Hook |
|---|---|---|
| Average rate of change | (f(b) − f(a))/(b − a): the slope of the line through two points of the graph. | x² on [0, 2]: 4/2 = 2 |
| Transformation form | g(x) = a·f(b(x − h)) + k: a stretches (negative flips over the x-axis), b squeezes sideways, h moves right, k moves up. | √(x + 2) − 1: left 2, down 1 |
| Composition | (f ∘ g)(x) = f(g(x)): work inside out, g first. | f(x) = x + 1, g(x) = 2x: f(g(3)) = 7 |
| Inverse function | Swap x and y, then solve for y. Check: f(f⁻¹(x)) = x. | f(x) = 2x + 1 → f⁻¹(x) = (x − 1)/2 |

# Deck 4: Polynomial and Rational Formulas

> Theorems you use as formulas for zeros, division and asymptotes.

## Polynomials

> Tools for finding zeros.

| Term | Definition | Hook |
|---|---|---|
| Remainder Theorem formula | f(x) ÷ (x − c) leaves the remainder f(c). | x² + 1 ÷ (x − 3): remainder 10 |
| Rational Zero Theorem formula | Possible rational zeros = ±p/q, p a factor of the constant, q a factor of the leading coefficient. | 2x² + … + 3: ±1, ±3, ±1/2, ±3/2 |
| Horizontal asymptote rules | Degree top < bottom: y = 0. Equal: y = ratio of leading coefficients. Top bigger: none (bigger by 1: slant). | (2x + 1)/(x − 3): y = 2 |

# Deck 5: Exponential and Log Formulas

> Models and log rules. In money problems, r is always a decimal.

## Models

> Start amount times a factor for every period.

| Term | Definition | Hook |
|---|---|---|
| Growth and decay formulas | Growth y = a(1 + r)ᵗ; decay y = a(1 − r)ᵗ; r is the rate as a decimal. | +6% → 1.06; −6% → 0.94 |
| Half-life formula | y = a(1/2)ᵗᐟʰ: the amount halves every h units of time. | h = 2, t = 6 → (1/2)³ |
| Compound interest formula | A = P(1 + r/n)ⁿᵗ, with n compounding periods a year: annually 1, quarterly 4, monthly 12, daily 365. | Monthly 6%: (1.005)¹²ᵗ |
| Continuous interest formula | A = Peʳᵗ, e ≈ 2.718: interest added every instant. | $100 at 5% for 1 year: 100e⁰˙⁰⁵ |
| Logistic formula | f(x) = c/(1 + ae⁻ʳˣ): levels off at the ceiling c; starts at c/(1 + a). | 100/(1 + 4e⁻ˣ): ceiling 100, start 20 |

## Logs (not on the midterm)

> A log is an exponent. Logs are not on the midterm (Dec 16); keep this for later.

| Term | Definition | Hook |
|---|---|---|
| Log definition | log_b x = y ⇔ bʸ = x. log means base 10; ln means base e. | log₂ 16 = 4 ⇔ 2⁴ = 16 |
| Change of base | log_b x = log x/log b = ln x/ln b. | log₂ 10 = log 10/log 2 ≈ 3.32 |
| Log product and quotient rules | log(MN) = log M + log N and log(M/N) = log M − log N. | log 2 + log 5 = log 10 = 1 |
| Log power rule | log(Mᵖ) = p log M: the exponent comes out front. | ln x⁴ = 4 ln x |
