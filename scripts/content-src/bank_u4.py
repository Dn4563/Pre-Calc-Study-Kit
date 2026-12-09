"""Unit 4 midterm bank (15; the mock draws 10 multiple choice). The class Midterm Review's Unit 4 items (76-85) stop at
exponential graphs, growth and decay, and compound and continuous interest. David confirmed (Dec 9) that the midterm
covers only Decks 1-2 (Exponential Functions; Growth, Decay and Interest): logs are not on it. Every bank topic is
tagged with its deck below (the engine's midterm "decks" setting keeps only Decks 1-2). Numbers are our own; answers
are checked below."""
from math import exp, isclose

BANK = [
 ("Growth", "A gym has 850 members and grows 4% per year. About how many members after 6 years?", "About 1,076", [("About 1,054", "That adds 4% of 850 each year; growth compounds."), ("About 665", "0.96 is decay; growth uses 1.04."), ("About 6,400 members", "4% = 0.04: the factor is 1.04, not 1.4.")],
  "850(1.04)^6 ≈ 1,075.5."),
 ("Decay", "A lake has 3,200 fish and the population drops 7% a year. About how many after 5 years?", "About 2,226 fish", [("About 2,080 fish", "7% of the current amount each year, not of 3,200."), ("About 4,488 fish", "Decay uses 0.93, not 1.07."), ("Fewer than 1 fish", "Keep 93%: use 0.93, not 0.07.")],
  "3200(0.93)^5 ≈ 2,226."),
 ("Half-life", "A 400 mg dose has a half-life of 6 hours. About how much is left after 15 hours?", "About 70.7 mg", [("160 mg", "Halving 2.5 times isn't dividing by 2.5."), ("About 303.1 mg", "The exponent is t/h = 15/6, not 6/15."), ("About 50 mg", "15 hours is 2.5 half-lives, not 3.")],
  "400(1/2)^(15/6) ≈ 70.7."),
 ("Interest", "$6,500 is invested at 5% compounded quarterly for 9 years. How much interest does it earn?", "$3,665.63", [("$10,165.63", "That's the balance; subtract the $6,500 deposit."), ("$3,583.63", "That's annual compounding; quarterly means n = 4."), ("$2,925.00", "That's simple interest.")],
  "6500(1.0125)^36 ≈ 10,165.63; minus 6,500."),
 ("Interest", "$1,800 at 6.5% compounded continuously for 12 years grows to:", "$3,926.65", [("$3,832.37", "That's annual compounding; continuous uses e."), ("$1,920.89", "Multiply r by t: e^(0.065·12) = e^(0.78)."), ("$1.35 × 10^37", "6.5% = 0.065, so rt = 0.78, not 78.")],
  "1800e^(0.78) ≈ 3,926.65."),
 ("Interest", "$950 at 3% compounded monthly for 20 years grows to:", "$1,729.72", [("$1,715.81", "That's annual compounding."), ("$1,520.00", "That's simple interest."), ("$1,144,610.00", "Divide the rate by 12: 0.03/12 = 0.0025.")],
  "950(1.0025)^240 ≈ 1,729.72."),
 ("Growth and decay", "y = 240(0.82)^t. Growth or decay, and at what rate?", "Decay, 18% per period", [("Decay, 82% per period", "It keeps 82%, so it loses 18%."), ("Growth, 82% per period", "0.82 < 1 means decay."), ("Decay, 0.18% per period", "0.18 as a decimal is 18%.")],
  "1 − 0.82 = 0.18."),
 ("Exponential graphs", "f(x) = 3·2^(x − 1) + 1. Which is true?", "Range (1, ∞); asymptote y = 1", [("Range (0, ∞); asymptote y = 0", "The + 1 lifts the asymptote to y = 1."), ("Range [1, ∞); asymptote y = 1", "The asymptote value 1 is never reached."), ("Range (3, ∞); asymptote y = 3 (from the 3)", "3 is a stretch; the + 1 sets the asymptote.")],
  "k = 1, a = 3 > 0: above y = 1."),
 ("Exponential graphs", "f(x) = −(1/2)·3^(x + 1) + 2. What are its y-intercept and range?", "(0, 1/2); range (−∞, 2)", [("(0, −5/2); range (−∞, 2)", "At x = 0 the exponent is 0 + 1 = 1: 3^1 = 3."), ("(0, 1/2); range (2, ∞)", "The minus flips it below the asymptote y = 2."), ("(0, 1/2); range (−∞, 2]", "y = 2 is an asymptote: never reached.")],
  "f(0) = −(1/2)(3) + 2 = 1/2. Flipped below the asymptote y = 2: range (−∞, 2)."),
 ("Exponential graphs", "f(x) = −(1/2)·3^x + 2. Where is it increasing or decreasing?", "Decreasing on (−∞, ∞)", [("Increasing on (−∞, ∞)", "−1/2 flips the growth curve, so it falls."), ("Increasing on (0, ∞)", "It never changes direction."), ("Decreasing, then increasing", "Exponentials never turn around.")],
  "3^x rises; −1/2 times it falls everywhere."),
 ("Exponential graphs", "f(x) = 2(1/2)^(x − 3) − 4. As x → −∞, what does f(x) do, and what is the asymptote?", "∞; asymptote y = −4", [("−4; asymptote y = −4", "It levels at −4 only as x → ∞; to the left it grows."), ("0; asymptote y = 0", "The − 4 moves the asymptote to y = −4."), ("−∞; asymptote y = −4", "2·(a huge positive) is positive: f → +∞.")],
  "(1/2)^(x − 3) = 2^(3 − x) → ∞ as x → −∞. Asymptote y = −4 (on the right)."),
 ("Transformations", "g(x) = −2^(x + 4) − 1 compared with 2^x:", "Reflect over x-axis, left 4, down 1", [("Reflect over y-axis, left 4, down 1", "The minus is outside the power: x-axis."), ("Reflect over x-axis, right 4, down 1", "x + 4 inside moves left."), ("Left 4, down 1", "The minus in front flips it over the x-axis.")],
  "−(2^(x + 4)) − 1."),
 ("Interest", "$4,000 for 10 years at 5%. About how much more does continuous compounding give than annual?", "About $79.30", [("About $0", "Continuous adds interest on interest every instant."), ("About $6,594.88", "That's the continuous balance, not the difference."), ("About $2,594.88", "That's the continuous interest, not the difference.")],
  "4000e^(0.5) − 4000(1.05)^10 ≈ 6,594.88 − 6,515.58."),
 ("Logistic growth", "P(t) = 900/(1 + 8e^(−0.4t)). What is the starting value P(0)?", "100", [("900", "That's the ceiling, as t grows."), ("112.5", "900/8 forgets the 1: 1 + 8 = 9."), ("8", "8 is a constant in the formula, not a value.")],
  "900/(1 + 8) = 100."),
 ("Growth", "A population of 2,500 grows continuously at 2% per year. About how many after 15 years?", "About 3,375", [("About 3,365", "That's yearly growth, 1.02^15; continuous uses e."), ("About 2,551", "Multiply r by t: e^(0.3)."), ("About 2.67 × 10^16", "2% = 0.02, so rt = 0.3, not 30.")],
  "2500e^(0.3) ≈ 3,374.6."),
]

# Which deck each bank topic belongs to (Deck 1: Exponential Functions; Deck 2: Growth, Decay and Interest).
BANK_DECK = {"Exponential graphs": 1, "Transformations": 1, "Growth": 2, "Decay": 2, "Growth and decay": 2, "Half-life": 2,
             "Interest": 2, "Logistic growth": 2}

MOCK = [
 ("Log equations", "Solve log_2(x + 6) − log_2 x = 2.", "x = 2", [("x = −2", "x + 6 = 4x → 3x = 6 → x = 2."), ("x = 6", "2 is the exponent: (x + 6)/x = 2^2 = 4."), ("No solution", "x = 2 checks: log_2 8 − log_2 2 = 3 − 1 = 2.")],
  "log_2((x + 6)/x) = 2 → (x + 6)/x = 4 → x = 2. Check: both logs are defined."),
 ("Logs", "Evaluate log_4 32 − log_9 (1/3).", "3", [("2", "log_9(1/3) = −1/2; subtracting it adds 1/2."), ("5/2", "Subtract the second log too."), ("17/2", "log_4 32 is the exponent: 4^(5/2) = 32, not 32/4.")],
  "4^(5/2) = 32 and 9^(−1/2) = 1/3: 5/2 − (−1/2) = 3."),
 ("Log properties", "Expand log_3(9x^2).", "2 + 2 log_3 x", [("9 + 2 log_3 x", "log_3 9 = 2."), ("2 + log_3 2x", "x^2's exponent comes out front: 2 log_3 x."), ("4 log_3 x", "A product adds: log_3 9 + 2 log_3 x.")],
  "log_3 9 + log_3 x^2."),
 ("Log graphs", "What is the domain of f(x) = log(5 − x)?", "(−∞, 5)", [("(5, ∞)", "5 − x > 0 means x < 5."), ("(−∞, 5]", "log 0 is undefined."), ("(−5, ∞)", "Solve 5 − x > 0.")],
  "5 − x > 0 → x < 5."),
 ("Exponential equations", "Solve 2^(3x) = 16^(x − 1).", "x = 4", [("x = −4", "3x = 4x − 4 → x = 4."), ("x = 1", "16^(x − 1) = 2^(4(x − 1)) = 2^(4x − 4), not 2^(4x − 1)."), ("x = −1", "Distribute the 4 to both terms.")],
  "3x = 4x − 4."),
 ("Exponential equations", "Solve e^x = 12.", "x = ln 12 ≈ 2.48", [("x = 12/e ≈ 4.41", "Undo e with ln, not by dividing."), ("x = log 12 ≈ 1.08", "Base e needs ln, not log."), ("x = e^12", "That's 12 the other way around.")],
  "ln both sides."),
 ("Log equations", "Solve log_5 x + log_5(x + 4) = 1.", "x = 1", [("x = 1 or x = −5", "−5 gives log_5(−5): reject it."), ("x = −5", "The log of a negative isn't defined."), ("x = 1/2", "Adding logs multiplies: x(x + 4) = 5.")],
  "x^2 + 4x − 5 = 0 → (x + 5)(x − 1) = 0; keep 1."),
 ("Interest", "$1,500 at 6% compounded monthly for 8 years grows to:", "$2,421.21", [("$2,390.77", "That's annual compounding."), ("$2,220.00", "That's simple interest."), ("$1,505.00", "Raise to the power nt = 96.")],
  "1500(1.005)^96 ≈ 2,421.21."),
 ("Half-life", "A sample drops from 640 g to 80 g in 18 hours. What is its half-life?", "6 hours", [("9 hours", "640 → 320 → 160 → 80 is 3 halvings, not 2."), ("2.25 hours", "That divides 18 by 8; divide by the 3 halvings."), ("3 hours", "18 ÷ 3 halvings = 6.")],
  "80/640 = 1/8 = (1/2)^3: 3 half-lives in 18 hours, so 6 hours each."),
 ("Logistic growth", "P(t) = 1200/(1 + 5e^(−0.3t)). About when does P reach 600, half the ceiling?", "t ≈ 5.4", [("t ≈ −5.4", "−0.3t = ln(1/5) = −1.61, so t is positive."), ("t ≈ 2.3", "Set e^(−0.3t) = 1/5, not 1/2."), ("t ≈ 16.7", "Take ln: t = ln 5/0.3, not 5/0.3.")],
  "1 + 5e^(−0.3t) = 2 → e^(−0.3t) = 1/5 → t = ln 5/0.3 ≈ 5.36."),
]

for a, b in [(850 * 1.04**6, 1075.5), (3200 * .93**5, 2226.2), (400 * .5**2.5, 70.71), (6500 * (1 + .05/4)**36 - 6500, 3665.63),
             (1800 * exp(.78), 3926.65), (950 * (1 + .03/12)**240, 1729.72), (4000 * exp(.5) - 4000 * 1.05**10, 79.31),
             (2500 * exp(.3), 3374.65), (1500 * 1.005**96, 2421.21), (900 / 9, 100), (1200 / 6, 200), (640 / 16, 40)]:
    assert isclose(a, b, abs_tol=0.06), (a, b)
