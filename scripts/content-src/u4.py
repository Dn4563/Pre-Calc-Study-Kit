"""Unit 4: Exponential and Logarithmic Functions. Topics and order from the class Unit 4 guided notes (Days 1-16):
graphing exponentials and the natural base, transformations, growth and decay (y = a(1 + r)^t, y = a(1 − r)^t,
half-life), logistic growth f(x) = c/(1 + ae^(−rx)), compound and continuous interest, logarithms (forms, common and
natural logs, change of base), log properties, graphing logs, solving exponential and log equations, applications,
and choosing a regression model. Problems are our own."""
DIR = "unit-04-exponentials"
KEY = "D"

DECKS = [
 ("Exponential Functions", "In an exponential function the variable is in the exponent, so every step in x multiplies the output by the same number. That's why it grows (or shrinks) faster and faster.", [
  ("Exponential graphs", "The base b decides growth or decay; the graph always hugs a horizontal asymptote on one side.", [
   ("Exponential function", "f(x) = a·b^x with the variable in the exponent, b > 0 and b ≠ 1. Each step of 1 in x multiplies the output by b.", "3·2^x: 3, 6, 12, 24, …",
    ("Which is an exponential function?", "f(x) = 3(0.5)^x", [("f(x) = 0.5x^3", "The variable is in the base: that's a power function."), ("f(x) = 1^x", "Base 1 isn't allowed: 1^x is always 1."), ("f(x) = (−2)^x + 3", "The base must be positive.")],
     "Variable in the exponent, base 0.5 > 0.")),
   ("Growth or decay from the base", "If b > 1 the outputs grow as x increases; if 0 < b < 1 they shrink. A negative a flips the graph but doesn't change which one it is.", "1.03^x grows; 0.97^x decays",
    ("Which function shows decay?", "f(x) = 5(3/4)^x", [("f(x) = 0.5(2)^x", "b = 2 > 1: growth. a = 0.5 is only the start."), ("f(x) = (4/3)^x", "4/3 > 1: growth."), ("f(x) = 2(1.03)^x", "1.03 > 1: 3% growth.")],
     "b = 3/4 is between 0 and 1.")),
   ("Horizontal asymptote of an exponential", "a·b^x + k levels off at y = k on one side, because b^x gets closer and closer to 0 but never reaches it.", "2^x − 3 levels off at y = −3",
    ("f(x) = −2(3)^x + 5. What are its horizontal asymptote and range?", "y = 5; range (−∞, 5)", [("y = 0; range (−∞, 0)", "The + 5 lifts the asymptote to y = 5."), ("y = 5; range (5, ∞)", "a = −2 flips the graph below the asymptote."), ("y = −2; range (−∞, −2)", "a stretches and flips; k = 5 sets the asymptote.")],
     "k = 5; the negative a puts the graph below it.")),
   ("Natural base e", "An irrational number, about 2.718, that comes from growth compounded continuously. e^x has base e > 1, so it grows.", "e^1 ≈ 2.718, e^2 ≈ 7.389",
    ("Which is closest to e^2?", "7.39", [("5.44", "That's 2e, not e^2."), ("2.72", "That's e^1."), ("4.00", "e ≈ 2.718, not 2.")],
     "2.718^2 ≈ 7.39.")),
   ("Domain and range of an exponential", "Any x works, so the domain is all reals. The outputs stay on one side of the asymptote: (0, ∞) for a·b^x with a > 0, moved by any shift.", "4^x − 3: range (−3, ∞)",
    ("f(x) = 4^x − 3. What is its range?", "(−3, ∞)", [("(0, ∞)", "− 3 moves the asymptote to y = −3."), ("[−3, ∞)", "The asymptote value −3 is never reached."), ("(−∞, ∞)", "Exponentials stay on one side of the asymptote.")],
     "Asymptote y = −3, graph above it.")),
  ]),
  ("Transformations", "Same rules as Unit 2: inside moves left and right (backwards), outside moves up and down.", [
   ("Exponential shifts", "In a·b^(x − h) + k, h moves the graph right and k moves it up. Only k moves the horizontal asymptote.", "2^(x − 1) + 3: right 1, up 3, asymptote y = 3",
    ("How does g(x) = 2^(x + 3) − 1 compare with 2^x?", "Left 3, down 1", [("Right 3, down 1", "x + 3 inside moves left."), ("Left 3, up 1", "− 1 outside moves down."), ("Left 1, down 3", "Inside is horizontal; outside is vertical.")],
     "x + 3 → left 3; − 1 → down 1.")),
   ("Exponential reflections", "−b^x flips over the x-axis; b^(−x) flips over the y-axis, which turns growth into decay.", "2^(−x) = (1/2)^x",
    ("Which is the graph of 3^x reflected over the y-axis?", "f(x) = (1/3)^x", [("f(x) = −3^x", "That flips over the x-axis."), ("f(x) = 3^x − 1", "That's a shift down."), ("f(x) = −(1/3)^x", "That flips over both axes.")],
     "3^(−x) = (1/3)^x.")),
   ("Key point (0, a)", "Every a·b^x passes through (0, a), since b^0 = 1. Shifts move this point along with the graph.", "5·2^x passes through (0, 5)",
    ("What is the y-intercept of f(x) = 3(2)^x + 4?", "(0, 7)", [("(0, 3)", "Add the + 4: 3·1 + 4."), ("(0, 10)", "2^0 = 1, not 2."), ("(0, 4)", "3·2^0 = 3, then + 4.")],
     "f(0) = 3·1 + 4 = 7.")),
  ]),
 ]),
 ("Growth, Decay and Interest", "Real-world exponentials: a starting amount times a factor for every period. Interest is the same idea, with the rate split into several compounding periods per year.", [
  ("Growth and decay models", "Growth multiplies by (1 + r); decay by (1 − r). r is a decimal.", [
   ("Exponential growth model", "y = a(1 + r)^t: start amount a, growing by rate r (as a decimal) each time period, for t periods.", "$32,000 salary + 2.5% a year: 32000(1.025)^t",
    ("A town of 12,000 grows 3% per year. Which models it after t years?", "y = 12000(1.03)^t", [("y = 12000(0.03)^t", "The factor is 1 + r = 1.03, not r."), ("y = 12000(1.3)^t", "3% = 0.03, so the factor is 1.03."), ("y = 12000(0.97)^t", "0.97 is 3% decay.")],
     "1 + 0.03 = 1.03.")),
   ("Exponential decay model", "y = a(1 − r)^t: each period keeps (1 − r) of what was there before.", "Loses 12% an hour → keeps 0.88",
    ("A $25,000 car loses 15% of its value each year. What is it worth after 4 years?", "$13,050.16", [("$10,000.00", "15% of the starting value each year would be linear; it's 15% of the current value."), ("$12.66", "Use 0.85, not 0.15: it keeps 85%."), ("$43,725.16", "Decay uses 1 − r = 0.85, not 1.15.")],
     "25000(0.85)^4 ≈ 13,050.16.")),
   ("Growth factor vs rate", "The factor is what you multiply by each period; the rate is the percent change. Factor 1.08 means +8%; factor 0.92 means −8%.", "0.75 → losing 25%",
    ("y = 400(0.88)^t. What does 0.88 tell you?", "It decreases 12% per period", [("It decreases 88% per period", "It keeps 88%, so it loses 12%."), ("It grows 88% per period", "0.88 < 1: decay."), ("It decreases 0.12% per period", "0.12 as a decimal is 12%.")],
     "1 − 0.88 = 0.12 = 12%.")),
   ("Half-life", "The time it takes an amount to fall to half. y = a(1/2)^(t/h), where h is that halving time: every h units of time, the amount halves.", "Half-life 3 days, after 9 days: (1/2)^3 = 1/8 left",
    ("80 g of a substance has a half-life of 6 days. How much is left after 18 days?", "10 g", [("20 g", "18/6 = 3 halvings: 80 → 40 → 20 → 10."), ("26.7 g", "Halving 3 times isn't dividing by 3."), ("0 g", "Halving never reaches 0.")],
     "80(1/2)^(18/6) = 80/8 = 10.")),
   ("Logistic growth", "f(x) = c/(1 + a·e^(−rx)): growth that starts fast like an exponential, then levels off at a ceiling c (the carrying capacity, a horizontal asymptote).", "c/(1 + a) is the starting value",
    ("P(t) = 5000/(1 + 24e^(−0.6t)) models how many people have heard a rumor. What is the most it can reach?", "5000 people", [("200 people", "That's P(0) = 5000/25, the start."), ("24 people", "24 only sets the starting point."), ("It grows without limit", "Logistic growth levels off at c.")],
     "As t grows, e^(−0.6t) → 0, so P → 5000.")),
  ]),
  ("Interest", "Interest earns interest. The more often it's added, the more you end with.", [
   ("Compound interest", "A = P(1 + r/n)^(nt): P is the deposit, r the yearly rate (decimal), n how many times a year it compounds, t the years.", "Monthly: n = 12; quarterly: n = 4",
    ("$2,000 at 6% compounded monthly for 5 years grows to:", "$2,697.70", [("$2,676.45", "That compounds once a year; monthly means n = 12."), ("$2,600.00", "That's simple interest, with no compounding."), ("$65,975.38", "Divide the rate by 12: 0.06/12 = 0.005.")],
     "2000(1.005)^60 ≈ 2,697.70.")),
   ("Continuous compounding", "A = Pe^(rt): interest added every instant. It gives slightly more than any fixed number of periods.", "$1,000 at 5% for 2 years: 1000e^(0.1)",
    ("$3,000 at 4% compounded continuously for 10 years grows to:", "$4,475.47", [("$4,440.73", "That's compounded yearly; continuous uses e."), ("$163,794.45", "4% = 0.04, so rt = 0.4."), ("$3,122.43", "Multiply r by t = 10: e^(0.4).")],
     "3000e^(0.4) ≈ 4,475.47.")),
   ("Which compounding gives more", "More compounding periods a year give a bigger balance and continuous gives the most, but each extra period adds less.", "Annual < quarterly < monthly < daily < continuous",
    ("Same deposit, rate and time. Which way of compounding earns the most?", "Continuously", [("Annually", "Fewest periods: the least."), ("Daily", "Close, but continuous is slightly more."), ("They're all equal", "More compounding adds interest on interest.")],
     "Continuous is the limit as n grows.")),
  ]),
 ]),
 ("Logarithms (not on the midterm)", "A logarithm answers \"what exponent?\". log_2 8 = 3 because 2^3 = 8. Logs undo exponentials, so they're how you solve for an exponent.", [
  ("What a log is (not on the midterm)", "Every log statement is an exponent statement in disguise.", [
   ("Logarithm", "log_b x = y means b^y = x: the exponent you need on b to get x.", "log_2 32 = 5 because 2^5 = 32",
    ("Rewrite 2^5 = 32 in log form.", "log_2 32 = 5", [("log_2 5 = 32", "The log equals the exponent, 5."), ("log_5 32 = 2", "The base stays 2."), ("log_32 2 = 5", "The base of the power is the base of the log.")],
     "base 2, exponent 5, result 32.")),
   ("Common log", "log x with no base written means base 10: log 1000 = 3 because 10^3 = 1000.", "log 0.1 = −1",
    ("Evaluate log 0.01.", "−2", [("2", "0.01 = 10^−2: the exponent is negative."), ("0.01", "The log is the exponent, not the number."), ("−100", "Find the exponent on 10 that gives 0.01.")],
     "10^−2 = 0.01.")),
   ("Natural log", "ln x means log base e: ln e^3 = 3, and ln 1 = 0.", "ln x = 2 → x = e^2",
    ("Solve ln x = 2.", "x = e^2", [("x = 2e", "ln x = 2 means e^2 = x."), ("x = 10^2", "ln is base e, not 10."), ("x = ln 2", "Undo ln with e, not with ln.")],
     "e^2 ≈ 7.39.")),
   ("Evaluating logs", "Write the input as a power of the base, then read off the exponent: log_3 81 = 4 because 3^4 = 81.", "log_5 (1/25) = −2",
    ("Evaluate log_4 (1/16).", "−2", [("2", "1/16 = 4^−2: the exponent is negative."), ("−4", "4^−4 = 1/256."), ("1/2", "4^(1/2) = 2, not 1/16.")],
     "4^−2 = 1/16.")),
   ("Change of base formula", "log_b x = log x / log b (or ln x / ln b). It lets a calculator with only log and ln work out any base.", "log_3 20 = log 20/log 3 ≈ 2.73",
    ("Which equals log_5 20?", "log 20 / log 5", [("log 5 / log 20", "The input goes on top."), ("log 4", "20/5 inside a log isn't how it works."), ("log 20 − 5", "Divide the logs; don't subtract 5.")],
     "log_5 20 = log 20/log 5 ≈ 1.86.")),
  ]),
  ("Log graphs (not on the midterm)", "y = log_b x is the inverse of y = b^x.", [
   ("Domain of a log", "You can only take the log of a positive number, so log(x − h) needs x − h > 0. The graph has a vertical asymptote at x = h.", "log(x − 2): x > 2",
    ("What is the domain of f(x) = log(x + 4) − 1?", "(−4, ∞)", [("[−4, ∞)", "log 0 is undefined: −4 is out."), ("(4, ∞)", "x + 4 > 0 gives x > −4."), ("(−∞, ∞)", "Logs need positive inputs.")],
     "x + 4 > 0.")),
   ("Log graphs", "y = log_b x is b^x reflected across y = x. It passes through (1, 0) and (b, 1), with a vertical asymptote at x = 0.", "log_2 x: (1, 0), (2, 1), (4, 2)",
    ("Which point is on y = log_3 x?", "(9, 2)", [("(2, 9)", "That's on 3^x."), ("(0, 1)", "log_3 0 is undefined; (1, 0) is on it."), ("(3, 0)", "log_3 3 = 1.")],
     "3^2 = 9, so log_3 9 = 2.")),
  ]),
 ]),
 ("Log Properties (not on the midterm)", "Logs are exponents, so the exponent rules turn into log rules: multiplying adds, dividing subtracts, powers multiply.", [
  ("Expanding and condensing (not on the midterm)", "The three rules work in both directions.", [
   ("Product property", "log_b(MN) = log_b M + log_b N. Why: multiplying powers adds exponents, and logs are exponents.", "log 6 = log 2 + log 3",
    ("Expand log_2(8x).", "3 + log_2 x", [("8 + log_2 x", "log_2 8 = 3."), ("3 · log_2 x", "Products become sums, not products."), ("log_2 8 · log_2 x", "The log of a product is a sum.")],
     "log_2 8 + log_2 x = 3 + log_2 x.")),
   ("Quotient property", "log_b(M/N) = log_b M − log_b N, because dividing powers subtracts exponents.", "ln(x/5) = ln x − ln 5",
    ("Write ln 12 − ln 3 as one log.", "ln 4", [("ln 9", "Subtracting logs divides: 12/3."), ("ln 12 / ln 3", "That's change of base, not this rule."), ("ln 36", "That's adding.")],
     "ln(12/3).")),
   ("Power property", "log_b(M^p) = p·log_b M: an exponent inside comes out front as a multiplier.", "log x^5 = 5 log x",
    ("Expand log(x^3/y).", "3 log x − log y", [("log 3x − log y", "The exponent comes out in front: 3 log x."), ("(log x)^3 − log y", "Only the exponent of x moves, as a multiplier."), ("3 log x + log y", "Dividing subtracts.")],
     "log x^3 − log y = 3 log x − log y.")),
   ("Condensing logs", "Run the properties backward: turn coefficients into exponents first, then combine sums into products and differences into quotients.", "2 ln a + ln b = ln(a^2b)",
    ("Condense 2 log x + log 5 − log y.", "log(5x^2/y)", [("log(10x/y)", "2 becomes an exponent on x, not a factor."), ("log(5x^2y)", "Minus means divide by y."), ("log(2x + 5 − y)", "Logs of sums don't combine this way.")],
     "log x^2 + log 5 − log y = log(5x^2/y).")),
  ]),
  ("Special values (not on the midterm)", "A log and a power of the same base undo each other.", [
   ("Log of 1 and of the base", "log_b 1 = 0 (because b^0 = 1) and log_b b = 1 (because b^1 = b).", "log_9 1 = 0; ln e = 1",
    ("Evaluate log_7 7 + ln 1.", "1", [("7", "log_7 7 = 1."), ("2", "ln 1 = 0, not 1."), ("0", "log_7 7 = 1.")],
     "1 + 0.")),
   ("Inverse properties", "log_b(b^x) = x, and b raised to the power log_b x is x: a base and a log of the same base undo each other.", "log 10^7 = 7; ln e^4 = 4",
    ("Simplify ln(e^7) + log(10^4).", "11", [("10,007", "log(10^4) = 4, not 10^4."), ("28", "Add, don't multiply: 7 + 4."), ("7e + 4", "ln and e undo each other: ln(e^7) = 7.")],
     "7 + 4 = 11.")),
  ]),
 ]),
 ("Solving Exponential and Log Equations (not on the midterm)", "To solve for an exponent, match bases or take a log. To solve a log equation, rewrite it as an exponential. Always check answers in log equations.", [
  ("Exponential equations (not on the midterm)", "Isolate the power first, then match bases or take logs.", [
   ("Common base method", "If both sides can be written with the same base, set the exponents equal: b^m = b^n means m = n.", "9^x = 27 → 3^(2x) = 3^3 → x = 3/2",
    ("Solve 4^(x + 1) = 8^x.", "x = 2", [("x = 1", "Rewrite both in base 2: 2x + 2 = 3x."), ("x = −2", "2x + 2 = 3x gives x = 2."), ("x = 1/2", "Change both bases before setting exponents equal.")],
     "2^(2x + 2) = 2^(3x) → 2x + 2 = 3x.")),
   ("Solving with logs", "When the bases don't match, take log (or ln) of both sides and bring the exponent down with the power property.", "5^x = 30 → x = log 30/log 5",
    ("Solve 5^x = 30.", "x ≈ 2.11", [("x = 6", "5^6 is far bigger than 30; divide logs, not numbers."), ("x ≈ 0.47", "That's log 5/log 30, upside down."), ("x ≈ 1.48", "That's log 30 alone; divide by log 5.")],
     "x = log 30/log 5 ≈ 2.113.")),
   ("Isolate first", "Before taking logs, get the exponential alone: undo any added constant, then divide off any coefficient.", "2·3^x + 1 = 19 → 3^x = 9",
    ("Solve 3e^(2x) − 5 = 19.", "x ≈ 1.04", [("x ≈ 2.08", "That's ln 8; divide by 2."), ("x ≈ 1.59", "Divide by 3 too: e^(2x) = 8, not 24."), ("x ≈ 0.77", "Add 5 to both sides, don't subtract.")],
     "e^(2x) = 8 → 2x = ln 8 → x ≈ 1.04.")),
   ("Doubling time", "To find when an amount doubles, set a·b^t = 2a, cancel a, and solve b^t = 2 with logs.", "1.05^t = 2 → t = ln 2/ln 1.05",
    ("At 5% growth per year, about how long until an amount doubles?", "About 14.2 years", [("About 20 years", "100/5 = 20 ignores compounding."), ("About 0.07 years", "That's ln 1.05/ln 2, upside down."), ("About 13.9 years", "That's continuous growth, ln 2/0.05.")],
     "t = ln 2/ln 1.05 ≈ 14.2.")),
  ]),
  ("Log equations (not on the midterm)", "Turn the log equation into an exponential one, then check.", [
   ("Solving log equations", "Isolate the log, then rewrite in exponential form: log_b(stuff) = c becomes stuff = b^c.", "log_3 x = 4 → x = 81",
    ("Solve log_2(3x − 1) = 3.", "x = 3", [("x = 7/3", "2^3 = 8, not 6."), ("x = 2", "3x − 1 = 8 → 3x = 9."), ("x = 10/3", "The base is 2: 2^3 = 8, not 3^2.")],
     "3x − 1 = 8 → x = 3.")),
   ("One-to-one property of logs", "If log_b M = log_b N, then M = N: drop the logs and solve.", "ln(2x) = ln 10 → x = 5",
    ("Solve ln(x + 6) = ln(2x − 1).", "x = 7", [("x = 5", "6 + 1 = 2x − x gives 7."), ("x = −7", "x + 6 = 2x − 1 → 7 = x."), ("No solution", "x = 7 makes both insides 13 > 0, so it works.")],
     "x + 6 = 2x − 1.")),
   ("Extraneous log solutions", "Check every answer in the original equation: one that makes any log's input zero or negative must be thrown out.", "x = −2 in log(x) is rejected",
    ("Solve log x + log(x − 3) = 1.", "x = 5", [("x = 5 or x = −2", "−2 gives log(−2): undefined."), ("x = −2", "The log of a negative isn't defined."), ("x = 13/2", "Adding logs multiplies: log(x(x − 3)) = 1.")],
     "x(x − 3) = 10 → (x − 5)(x + 2) = 0; reject −2.")),
  ]),
  ("Modeling (not on the midterm)", "Pick the model from the shape of the data.", [
   ("Choosing a regression model", "Match the data's shape: steady multiplying growth → exponential; growth that levels off at a ceiling → logistic; quick rise then slow endless climb → logarithmic; a·x^b curve → power.", "Ceiling → logistic",
    ("Sales rise quickly at first, then level off near 10,000 and stay there. Which model fits best?", "Logistic", [("Exponential", "Growing exponentials never level off."), ("Logarithmic", "Logs keep rising slowly with no ceiling."), ("Linear", "The rate of change isn't constant.")],
     "A ceiling (carrying capacity) means logistic.")),
  ]),
 ]),
]

GUIDE = {
 "flows": [
  {"id": "W1", "deck": 1, "title": "Worked example: graph f(x) = 2^(x − 1) + 3", "steps": ["Parent 2^x points: (−1, 1/2), (0, 1), (1, 2); asymptote y = 0", "Right 1: (0, 1/2), (1, 1), (2, 2)", "Up 3: (0, 3.5), (1, 4), (2, 5); asymptote y = 3", "Domain (−∞, ∞); range (3, ∞)", "Increasing everywhere (b = 2 > 1)"]},
  {"id": "W2", "deck": 2, "title": "Worked example: $5,000 at 4.5% compounded quarterly for 8 years", "steps": ["A = P(1 + r/n)^(nt)", "P = 5000, r = 0.045, n = 4, t = 8", "r/n = 0.01125; nt = 32", "A = 5000(1.01125)^32", "A ≈ $7,152.26"]},
  {"id": "W3", "deck": 2, "title": "Worked example: half-life", "steps": ["200 mg, half-life 8 hours; how much after 1 day?", "y = 200(1/2)^(t/8)", "t = 24 hours → 24/8 = 3 half-lives", "200(1/2)^3 = 200/8", "25 mg"]},
  {"id": "W4", "deck": 3, "title": "Worked example: evaluate log_8 4", "steps": ["Set it equal to y: 8^y = 4", "Write both as powers of 2: 2^(3y) = 2^2", "3y = 2", "y = 2/3"]},
  {"id": "W5", "deck": 4, "title": "Worked example: expand ln(x^2√y/z^3)", "steps": ["Quotient: ln(x^2√y) − ln z^3", "Product: ln x^2 + ln y^(1/2) − ln z^3", "Power: 2 ln x + (1/2) ln y − 3 ln z"]},
  {"id": "W6", "deck": 5, "title": "Worked example: solve 2^(x + 3) = 7", "steps": ["Take ln of both sides: (x + 3) ln 2 = ln 7", "x + 3 = ln 7/ln 2 ≈ 2.807", "x ≈ −0.19"]},
  {"id": "W7", "deck": 5, "title": "Worked example: solve log_3 x + log_3(x − 8) = 2", "steps": ["Product rule: log_3(x(x − 8)) = 2", "Exponential form: x(x − 8) = 3^2 = 9", "x^2 − 8x − 9 = 0 → (x − 9)(x + 1) = 0", "Check: x = −1 gives log_3(−1), reject", "x = 9"]},
 ],
 "tables": [
  {"title": "Exponential models", "deck": 2, "rows": [["Model", "Formula"], ["Growth", "y = a(1 + r)^t"], ["Decay", "y = a(1 − r)^t"], ["Half-life h", "y = a(1/2)^(t/h)"], ["Compound interest", "A = P(1 + r/n)^(nt)"], ["Continuous", "A = Pe^(rt)"], ["Logistic", "f(x) = c/(1 + ae^(−rx))"]]},
  {"title": "Exponential vs log graphs", "deck": 3, "rows": [["", "y = b^x", "y = log_b x"], ["Domain", "all reals", "(0, ∞)"], ["Range", "(0, ∞)", "all reals"], ["Asymptote", "y = 0", "x = 0"], ["Key points", "(0, 1), (1, b)", "(1, 0), (b, 1)"]]},
  {"title": "Log properties", "deck": 4, "rows": [["Rule", "Formula"], ["Product", "log_b(MN) = log_b M + log_b N"], ["Quotient", "log_b(M/N) = log_b M − log_b N"], ["Power", "log_b(M^p) = p log_b M"], ["Change of base", "log_b x = log x/log b"], ["Special", "log_b 1 = 0, log_b b = 1"], ["Inverse", "log_b(b^x) = x; b to the power log_b x is x"]]},
 ],
 "cheat": [
  {"title": "Exponentials", "kind": "list", "items": ["a·b^x: b > 1 growth, 0 < b < 1 decay", "Asymptote y = k for a·b^(x − h) + k", "Passes through (0, a) before shifts", "e ≈ 2.718"]},
  {"title": "Models", "kind": "list", "items": ["Growth a(1 + r)^t; decay a(1 − r)^t", "Half-life a(1/2)^(t/h)", "A = P(1 + r/n)^(nt); A = Pe^(rt)", "Logistic c/(1 + ae^(−rx)): ceiling c"]},
  {"title": "Logs", "kind": "list", "items": ["log_b x = y ⇔ b^y = x", "log = base 10; ln = base e", "Change of base: log x/log b", "Domain: inside > 0"]},
  {"title": "Solving", "kind": "list", "items": ["Same base → set exponents equal", "Else isolate, then take ln of both sides", "Log equation → exponential form", "Check log answers: no log of 0 or negatives"]},
 ],
}

SETS = [("Practice Set A", [
 ("Exponential graphs", "f(x) = 3·2^(x + 1) − 4. What is its range?", "(−4, ∞)", [("(0, ∞)", "− 4 moves the asymptote to y = −4."), ("[−4, ∞)", "y = −4 is never reached."), ("(−∞, −4)", "a = 3 > 0 keeps the graph above the asymptote.")],
  "Asymptote y = −4; graph above it."),
 ("Exponential graphs", "f(x) = −(1/2)·4^x + 3. As x → ∞, f(x) → ?", "−∞", [("3", "That's the limit as x → −∞."), ("∞", "−1/2 flips the growing curve downward."), ("0, leveling off", "4^x grows without bound.")],
  "4^x → ∞, times −1/2 → −∞."),
 ("Growth", "A school's enrollment is 1,240 and grows 2.5% per year. About how many students in 6 years?", "About 1,438", [("About 1,426", "That adds 2.5% of 1,240 each year; growth compounds."), ("About 1,065", "Growth uses 1.025, not 0.975."), ("About 4,730", "2.5% = 0.025: factor 1.025, not 1.25.")],
  "1240(1.025)^6 ≈ 1,438."),
 ("Decay", "A fund of $520,000 gives away 15% of what's left each year. About how much is left after 6 years?", "About $196,118", [("About $52,000", "15% each year of the current amount, not a straight line."), ("About $5.92", "Keep 85%: use 0.85, not 0.15."), ("About $1,202,792", "Decay uses 0.85, not 1.15.")],
  "520000(0.85)^6 ≈ 196,118."),
 ("Interest", "$6,200 at 5% compounded 4 times a year for 9 years?", "$9,696.45", [("$9,618.23", "That's annual compounding."), ("$8,990.00", "That's simple interest."), ("$35,909.26", "Divide the rate by 4: 0.0125.")],
  "6200(1.0125)^36."),
 ("Interest", "$2,400 at 3.5% compounded continuously for 15 years?", "$4,057.10", [("$4,020.84", "That's annual compounding; continuous uses e."), ("$2,485.48", "rt = 0.035·15 = 0.525."), ("$3,660.00", "That's simple interest.")],
  "2400e^(0.525)."),
 ("Logs", "Evaluate log_9 27.", "3/2", [("3", "9^3 = 729."), ("1/3", "9^(1/3) isn't 27."), ("2/3", "Base 3: 3^(2y) = 3^3, so y = 3/2.")],
  "9^y = 27 → 3^(2y) = 3^3."),
 ("Logs", "Use change of base: log_7 50 ≈ ?", "2.01", [("0.50", "That's log 7/log 50, upside down."), ("7.14", "50/7 isn't the log."), ("1.70", "That's log 50 alone.")],
  "log 50/log 7 ≈ 1.699/0.845."),
 ("Log properties", "Expand ln(x√y/e^2).", "ln x + (1/2) ln y − 2", [("ln x + 2 ln y − 2", "√y = y^(1/2): the 1/2 comes out."), ("ln x · (1/2) ln y − 2", "A product becomes a sum."), ("ln x + (1/2) ln y + 2", "Dividing by e^2 subtracts ln e^2 = 2.")],
  "ln x + ln y^(1/2) − ln e^2."),
 ("Log properties", "Condense 3 ln 2 + ln x − (1/2) ln 16.", "ln(2x)", [("ln(8x − 4)", "Logs of a difference don't subtract inside."), ("ln(6x/8)", "3 ln 2 = ln 2^3 = ln 8, and (1/2) ln 16 = ln 4."), ("ln(8x/16)", "The 1/2 is a square root: 16^(1/2) = 4.")],
  "ln 8 + ln x − ln 4 = ln(8x/4)."),
 ("Exponential equations", "Solve 27^(x − 1) = 9^(2x).", "x = −3", [("x = 3", "3(x − 1) = 4x → −3 = x."), ("x = 1", "27 = 3^3 and 9 = 3^2: 3x − 3 = 4x."), ("x = −3/7", "3x − 3 = 4x, not 3x − 3 = −4x.")],
  "3^(3x − 3) = 3^(4x)."),
 ("Exponential equations", "Solve 4·3^x − 7 = 29.", "x = 2", [("x ≈ 2.42", "Add 7 before dividing by 4: 3^x = 9."), ("x ≈ 3.26", "Divide by 4 too: 3^x = 9, not 36."), ("x = 3", "3^3 = 27, not 9.")],
  "4·3^x = 36 → 3^x = 9."),
 ("Log equations", "Solve log_4(x + 2) + log_4(x − 4) = 2.", "x = 6", [("x = 6 or x = −4", "−4 gives log_4(−2): reject it."), ("x = 8", "(x + 2)(x − 4) = 16 → x^2 − 2x − 24 = 0."), ("x = 7", "Combine first: log_4((x + 2)(x − 4)).")],
  "(x − 6)(x + 4) = 0; only 6 works."),
 ("Applications", "A culture of 300 bacteria grows continuously at 12% per hour. About when will it reach 2,000?", "About 15.8 hours", [("About 55.6 hours", "That's 2000/300 ÷ 0.12, without logs."), ("About 16.7 hours", "That uses 1.12^t, not continuous growth."), ("About 0.06 hours", "That's 0.12/ln(20/3), upside down.")],
  "300e^(0.12t) = 2000 → t = ln(20/3)/0.12 ≈ 15.8."),
])]

WORK = [
 ("W1", "Exponential graphs", "f(x) = −2^(x − 3) + 4.", [("a", "Asymptote", "y = 4.", ["y=4", "y = 4"]), ("b", "Range", "(−∞, 4).", ["(-∞,4)", "(−∞, 4)", "(-inf,4)"]), ("c", "y-intercept", "f(0) = −2^(−3) + 4 = −1/8 + 4 = 31/8: (0, 31/8).", None), ("d", "x-intercept", "2^(x − 3) = 4 = 2^2 → x = 5: (5, 0).", ["5", "(5,0)", "(5, 0)"])]),
 ("W2", "Interest", "You deposit $3,500 at 4.2% for 10 years.", [("a", "Compounded monthly", "3500(1 + 0.042/12)^120 ≈ $5,322.96.", None), ("b", "Compounded continuously", "3500e^(0.42) ≈ $5,326.87.", None), ("c", "How much more does continuous earn?", "About $3.91.", None)]),
 ("W3", "Half-life", "A 120-gram sample has a half-life of 5 days.", [("a", "Write the model", "y = 120(1/2)^(t/5).", None), ("b", "Amount after 20 days", "20/5 = 4 half-lives: 120/16 = 7.5 g.", ["7.5", "7.5 g"])]),
 ("W4", "Logs", "Write each in the other form, then evaluate.", [("a", "log_6 216", "6^y = 216 = 6^3 → 3.", ["3"]), ("b", "log_2 (1/32)", "2^y = 2^−5 → −5.", ["-5", "−5"]), ("c", "ln √e", "e^(1/2) → 1/2.", ["1/2", "0.5"])]),
 ("W5", "Exponential equations", "Solve exactly, then round to 3 decimals.", [("a", "6^(2x) = 41", "2x ln 6 = ln 41 → x = ln 41/(2 ln 6) ≈ 1.036.", ["1.036"]), ("b", "5e^(x/2) + 1 = 31", "e^(x/2) = 6 → x = 2 ln 6 ≈ 3.584.", ["3.584"])]),
 ("W6", "Log equations", "Solve and check.", [("a", "log(x + 9) − log x = 1", "log((x + 9)/x) = 1 → x + 9 = 10x → x = 1.", ["1", "x=1", "x = 1"]), ("b", "ln(x^2 − 7) = ln(6x)", "x^2 − 6x − 7 = 0 → (x − 7)(x + 1) = 0; x = −1 makes ln(−6), reject. x = 7.", ["7", "x=7", "x = 7"])]),
]

WATCH = """# Watch out

- (deck 1) The asymptote moves only with the outside + k. A shift inside moves the graph left or right, not the asymptote.
- (deck 2) Rate vs factor: 4% growth is 1.04, 4% decay is 0.96. Not 1.4, not 0.04.
- (deck 2) Compound interest: divide r by n AND multiply t by n.
- (deck 2) Half-life exponent is t/h (time over half-life), not h/t.
- (deck 3) ln means base e; log with no base means base 10.
- (deck 4) log(a + b) is NOT log a + log b. The product rule is for log(ab).
- (deck 4) log a / log b is change of base, not log(a/b).
- (deck 5) Isolate the exponential before taking logs: 3e^x + 2 = 20 → e^x = 6 first.
- (deck 5) Check log answers: an answer that puts 0 or a negative inside a log is extraneous.
"""
from bank_u4 import BANK, MOCK, BANK_DECK  # noqa: E402
