# Deck 1: Exponential Functions

> In an exponential function the variable is in the exponent, so every step in x multiplies the output by the same number. That's why it grows (or shrinks) faster and faster.

## Exponential graphs

> The base b decides growth or decay; the graph always hugs a horizontal asymptote on one side.

| Term | Definition | Hook |
|---|---|---|
| Exponential function | f(x) = a·bˣ with the variable in the exponent, b > 0 and b ≠ 1. Each step of 1 in x multiplies the output by b. | 3·2ˣ: 3, 6, 12, 24, … |
| Growth or decay from the base | If b > 1 the outputs grow as x increases; if 0 < b < 1 they shrink. A negative a flips the graph but doesn't change which one it is. | 1.03ˣ grows; 0.97ˣ decays |
| Horizontal asymptote of an exponential | a·bˣ + k levels off at y = k on one side, because bˣ gets closer and closer to 0 but never reaches it. | 2ˣ − 3 levels off at y = −3 |
| Natural base e | An irrational number, about 2.718, that comes from growth compounded continuously. eˣ has base e > 1, so it grows. | e¹ ≈ 2.718, e² ≈ 7.389 |
| Domain and range of an exponential | Any x works, so the domain is all reals. The outputs stay on one side of the asymptote: (0, ∞) for a·bˣ with a > 0, moved by any shift. | 4ˣ − 3: range (−3, ∞) |

## Transformations

> Same rules as Unit 2: inside moves left and right (backwards), outside moves up and down.

| Term | Definition | Hook |
|---|---|---|
| Exponential shifts | In a·bˣ⁻ʰ + k, h moves the graph right and k moves it up. Only k moves the horizontal asymptote. | 2ˣ⁻¹ + 3: right 1, up 3, asymptote y = 3 |
| Exponential reflections | −bˣ flips over the x-axis; b⁻ˣ flips over the y-axis, which turns growth into decay. | 2⁻ˣ = (1/2)ˣ |
| Key point (0, a) | Every a·bˣ passes through (0, a), since b⁰ = 1. Shifts move this point along with the graph. | 5·2ˣ passes through (0, 5) |

# Deck 2: Growth, Decay and Interest

> Real-world exponentials: a starting amount times a factor for every period. Interest is the same idea, with the rate split into several compounding periods per year.

## Growth and decay models

> Growth multiplies by (1 + r); decay by (1 − r). r is a decimal.

| Term | Definition | Hook |
|---|---|---|
| Exponential growth model | y = a(1 + r)ᵗ: start amount a, growing by rate r (as a decimal) each time period, for t periods. | $32,000 salary + 2.5% a year: 32000(1.025)ᵗ |
| Exponential decay model | y = a(1 − r)ᵗ: each period keeps (1 − r) of what was there before. | Loses 12% an hour → keeps 0.88 |
| Growth factor vs rate | The factor is what you multiply by each period; the rate is the percent change. Factor 1.08 means +8%; factor 0.92 means −8%. | 0.75 → losing 25% |
| Half-life | The time it takes an amount to fall to half. y = a(1/2)ᵗᐟʰ, where h is that halving time: every h units of time, the amount halves. | Half-life 3 days, after 9 days: (1/2)³ = 1/8 left |
| Logistic growth | f(x) = c/(1 + a·e⁻ʳˣ): growth that starts fast like an exponential, then levels off at a ceiling c (the carrying capacity, a horizontal asymptote). | c/(1 + a) is the starting value |

## Interest

> Interest earns interest. The more often it's added, the more you end with.

| Term | Definition | Hook |
|---|---|---|
| Compound interest | A = P(1 + r/n)ⁿᵗ: P is the deposit, r the yearly rate (decimal), n how many times a year it compounds, t the years. | Monthly: n = 12; quarterly: n = 4 |
| Continuous compounding | A = Peʳᵗ: interest added every instant. It gives slightly more than any fixed number of periods. | $1,000 at 5% for 2 years: 1000e⁰˙¹ |
| Which compounding gives more | More compounding periods a year give a bigger balance and continuous gives the most, but each extra period adds less. | Annual < quarterly < monthly < daily < continuous |

# Deck 3: Logarithms (not on the midterm)

> A logarithm answers "what exponent?". log₂ 8 = 3 because 2³ = 8. Logs undo exponentials, so they're how you solve for an exponent.

## What a log is (not on the midterm)

> Every log statement is an exponent statement in disguise.

| Term | Definition | Hook |
|---|---|---|
| Logarithm | log_b x = y means bʸ = x: the exponent you need on b to get x. | log₂ 32 = 5 because 2⁵ = 32 |
| Common log | log x with no base written means base 10: log 1000 = 3 because 10³ = 1000. | log 0.1 = −1 |
| Natural log | ln x means log base e: ln e³ = 3, and ln 1 = 0. | ln x = 2 → x = e² |
| Evaluating logs | Write the input as a power of the base, then read off the exponent: log₃ 81 = 4 because 3⁴ = 81. | log₅ (1/25) = −2 |
| Change of base formula | log_b x = log x / log b (or ln x / ln b). It lets a calculator with only log and ln work out any base. | log₃ 20 = log 20/log 3 ≈ 2.73 |

## Log graphs (not on the midterm)

> y = log_b x is the inverse of y = bˣ.

| Term | Definition | Hook |
|---|---|---|
| Domain of a log | You can only take the log of a positive number, so log(x − h) needs x − h > 0. The graph has a vertical asymptote at x = h. | log(x − 2): x > 2 |
| Log graphs | y = log_b x is bˣ reflected across y = x. It passes through (1, 0) and (b, 1), with a vertical asymptote at x = 0. | log₂ x: (1, 0), (2, 1), (4, 2) |

# Deck 4: Log Properties (not on the midterm)

> Logs are exponents, so the exponent rules turn into log rules: multiplying adds, dividing subtracts, powers multiply.

## Expanding and condensing (not on the midterm)

> The three rules work in both directions.

| Term | Definition | Hook |
|---|---|---|
| Product property | log_b(MN) = log_b M + log_b N. Why: multiplying powers adds exponents, and logs are exponents. | log 6 = log 2 + log 3 |
| Quotient property | log_b(M/N) = log_b M − log_b N, because dividing powers subtracts exponents. | ln(x/5) = ln x − ln 5 |
| Power property | log_b(Mᵖ) = p·log_b M: an exponent inside comes out front as a multiplier. | log x⁵ = 5 log x |
| Condensing logs | Run the properties backward: turn coefficients into exponents first, then combine sums into products and differences into quotients. | 2 ln a + ln b = ln(a²b) |

## Special values (not on the midterm)

> A log and a power of the same base undo each other.

| Term | Definition | Hook |
|---|---|---|
| Log of 1 and of the base | log_b 1 = 0 (because b⁰ = 1) and log_b b = 1 (because b¹ = b). | log₉ 1 = 0; ln e = 1 |
| Inverse properties | log_b(bˣ) = x, and b raised to the power log_b x is x: a base and a log of the same base undo each other. | log 10⁷ = 7; ln e⁴ = 4 |

# Deck 5: Solving Exponential and Log Equations (not on the midterm)

> To solve for an exponent, match bases or take a log. To solve a log equation, rewrite it as an exponential. Always check answers in log equations.

## Exponential equations (not on the midterm)

> Isolate the power first, then match bases or take logs.

| Term | Definition | Hook |
|---|---|---|
| Common base method | If both sides can be written with the same base, set the exponents equal: bᵐ = bⁿ means m = n. | 9ˣ = 27 → 3²ˣ = 3³ → x = 3/2 |
| Solving with logs | When the bases don't match, take log (or ln) of both sides and bring the exponent down with the power property. | 5ˣ = 30 → x = log 30/log 5 |
| Isolate first | Before taking logs, get the exponential alone: undo any added constant, then divide off any coefficient. | 2·3ˣ + 1 = 19 → 3ˣ = 9 |
| Doubling time | To find when an amount doubles, set a·bᵗ = 2a, cancel a, and solve bᵗ = 2 with logs. | 1.05ᵗ = 2 → t = ln 2/ln 1.05 |

## Log equations (not on the midterm)

> Turn the log equation into an exponential one, then check.

| Term | Definition | Hook |
|---|---|---|
| Solving log equations | Isolate the log, then rewrite in exponential form: log_b(stuff) = c becomes stuff = bᶜ. | log₃ x = 4 → x = 81 |
| One-to-one property of logs | If log_b M = log_b N, then M = N: drop the logs and solve. | ln(2x) = ln 10 → x = 5 |
| Extraneous log solutions | Check every answer in the original equation: one that makes any log's input zero or negative must be thrown out. | x = −2 in log(x) is rejected |

## Modeling (not on the midterm)

> Pick the model from the shape of the data.

| Term | Definition | Hook |
|---|---|---|
| Choosing a regression model | Match the data's shape: steady multiplying growth → exponential; growth that levels off at a ceiling → logistic; quick rise then slow endless climb → logarithmic; a·xᵇ curve → power. | Ceiling → logistic |
