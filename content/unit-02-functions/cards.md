# Deck 1: Functions

> A function is a rule that gives exactly one output for each input. Almost everything in this unit is a way of describing a function: where it lives (domain and range), where it crosses the axes, where it rises and falls, and what happens at its ends.

## Relations and functions

> A relation is any set of (input, output) pairs. It's a function only if no input repeats with a different output.

| Term | Definition | Hook |
|---|---|---|
| Function | A relation where each input (x) has exactly one output (y). Outputs may repeat; inputs may not get two different outputs. | {(1, 4), (2, 4), (3, 5)} is one; {(1, 4), (1, 5)} is not |
| Vertical line test | A graph is a function if no vertical line crosses it more than once. Why: a vertical line is one x-value, and two crossings would mean two outputs for that x. | A circle fails; a parabola y = x² passes |
| Domain | All the inputs (x-values) a function can use. Watch for two restrictions: a denominator can't be 0, and an even root (√) can't have a negative inside. | f(x) = √(x − 3): domain x ≥ 3, or [3, ∞) |
| Range | All the outputs (y-values) a function actually produces. Read it from the graph, bottom to top. | f(x) = x² + 1: range y ≥ 1, or [1, ∞) |
| Function notation | f(x) names the output of f at input x. To evaluate f(a), replace every x with a, in parentheses. f(x) does not mean f times x. | f(x) = x² − 3x: f(−2) = (−2)² − 3(−2) = 4 + 6 = 10 |
| Evaluating with an expression | f(a + h) means put the whole expression a + h in for x. Use parentheses, then expand. | f(x) = x²: f(x + 1) = (x + 1)² = x² + 2x + 1, not x² + 1 |

## Key features of a graph

> These are the features you'll be asked to read off every graph.

| Term | Definition | Hook |
|---|---|---|
| x-intercept (zero) | A point where the graph crosses or touches the x-axis, so y = 0. The x-values are the zeros of the function: solve f(x) = 0. | f(x) = x² − 9 has zeros x = ±3: points (−3, 0) and (3, 0) |
| y-intercept | Where the graph crosses the y-axis, so x = 0. Find it by computing f(0). A function has at most one. | f(x) = 2x² − 7: y-intercept (0, −7) |
| Relative maximum | A point higher than every nearby point on the graph: a hilltop. The graph changes from increasing to decreasing there. The value is the y-coordinate. | y = −x² + 4 has a relative max of 4 at x = 0 |
| Relative minimum | A point lower than every nearby point: a valley. The graph changes from decreasing to increasing there. | y = (x − 1)² − 3 has a relative min of −3 at x = 1 |
| Point of inflection | A point where the graph changes how it bends: from curving up (like a cup) to curving down, or the reverse. | y = x³ has a point of inflection at (0, 0) |
| Increasing and decreasing intervals | The x-intervals where the graph rises (increasing) or falls (decreasing), read left to right. Write them with x-values and parentheses: endpoints where it turns are not included. | y = x²: decreasing (−∞, 0), increasing (0, ∞) |

# Deck 2: Continuity, Ends and Symmetry

> Continuity asks whether you can draw the graph without lifting your pencil. End behavior asks where the graph heads far left and far right. Symmetry asks whether the graph is a mirror image of itself.

## Continuity

> A function is continuous at x = c when the graph has no break there: f(c) exists, the graph approaches one height from both sides, and that height is f(c).

| Term | Definition | Hook |
|---|---|---|
| Removable discontinuity (hole) | A single missing point: the graph approaches one height from both sides but the point is missing or moved. In a fraction, it comes from a factor that cancels. | f(x) = (x² − 4)/(x − 2) = x + 2 with a hole at (2, 4) |
| Jump discontinuity | The graph approaches one height from the left and a different height from the right. Typical of piecewise functions and the greatest integer function. | f(x) = 1 for x < 0 and 3 for x ≥ 0 jumps at x = 0 |
| Infinite discontinuity | The graph shoots up or down without bound near x = c: a vertical asymptote. In a fraction it comes from a denominator factor that does NOT cancel. | f(x) = 1/(x + 3): infinite discontinuity at x = −3 |
| Interval of continuity | The x-intervals where the graph has no breaks. Polynomials are continuous on (−∞, ∞). Break the line at every discontinuity. | 1/x is continuous on (−∞, 0) ∪ (0, ∞) |

## End behavior

> What f(x) does as x → ∞ (far right) and x → −∞ (far left). For a polynomial, the leading term (highest power) decides it.

| Term | Definition | Hook |
|---|---|---|
| End behavior | The direction a graph heads at its far ends, written with limits: as x → ∞, f(x) → ∞ means the right end goes up. | f(x) = x²: both ends up; f(x) = x³: left down, right up |
| Even-degree end behavior | An even-degree leading term sends both ends the same way: both up if the leading coefficient is positive, both down if it's negative. Why: x², x⁴ are positive for big positive and big negative x. | f(x) = −x⁴ + 5x: both ends down |
| Odd-degree end behavior | An odd-degree leading term sends the ends opposite ways: left down and right up if the leading coefficient is positive, left up and right down if negative. | f(x) = 2x⁵ − x: left down, right up |

## Symmetry

> Two kinds matter: mirror symmetry across the y-axis (even functions) and 180° turn symmetry about the origin (odd functions).

| Term | Definition | Hook |
|---|---|---|
| Even function | f(−x) = f(x) for every x: the graph is symmetric about the y-axis. Test it by plugging in −x and simplifying. | f(x) = x⁴ − 3x²: f(−x) = x⁴ − 3x², so even |
| Odd function | f(−x) = −f(x) for every x: the graph is symmetric about the origin (spin it 180° and it looks the same). | f(x) = x³ − 4x: f(−x) = −x³ + 4x = −f(x), so odd |
| Neither even nor odd | Most functions are neither: f(−x) equals neither f(x) nor −f(x). A polynomial with both even and odd powers (counting a constant as even) is neither. | f(x) = x² + x is neither |

## Average rate of change

> How fast a function changes on average between two points: the slope of the line connecting them.

| Term | Definition | Hook |
|---|---|---|
| Average rate of change | (f(b) − f(a))/(b − a) on the interval [a, b]: the change in y over the change in x, the slope of the secant line. | f(x) = x² on [1, 3]: (9 − 1)/(3 − 1) = 4 |

# Deck 3: Parent Functions and Transformations

> Every graph in this unit is a parent function moved, flipped or stretched. Learn the eight parents' shapes, then read the transformations from g(x) = a·f(b(x − h)) + k.

## The parent functions

> Each card is one parent: its shape, a key point, its domain and range.

| Term | Definition | Hook |
|---|---|---|
| Linear parent f(x) = x | A straight line through the origin with slope 1. Domain and range: all reals. | Points (−1, −1), (0, 0), (1, 1) |
| Absolute value parent f(x) = ∣x∣ | A V shape with its vertex at the origin, slopes 1 and −1. Domain all reals; range [0, ∞). | Points (−2, 2), (0, 0), (2, 2) |
| Quadratic parent f(x) = x² | A U-shaped parabola, vertex at the origin, symmetric about the y-axis. Domain all reals; range [0, ∞). | Points (±1, 1), (±2, 4) |
| Cubic parent f(x) = x³ | An S-shaped curve through the origin, rising left to right, flat for a moment at (0, 0). Domain and range all reals; odd. | Points (−2, −8), (−1, −1), (1, 1), (2, 8) |
| Square root parent f(x) = √x | Half of a sideways parabola starting at the origin and rising slowly to the right. Domain [0, ∞); range [0, ∞). | Points (0, 0), (1, 1), (4, 2), (9, 3) |
| Cube root parent f(x) = ∛x | A sideways S through the origin. Unlike √x it works for negatives. Domain and range all reals; odd. | Points (−8, −2), (−1, −1), (1, 1), (8, 2) |
| Reciprocal parent f(x) = 1/x | Two curved branches in quadrants I and III, with asymptotes x = 0 and y = 0. Domain and range: all reals except 0. | Points (1, 1), (2, 1/2), (−1, −1) |
| Greatest integer parent f(x) = ⟦x⟧ | Rounds every input DOWN to the nearest integer, so the graph is a staircase of steps 1 unit long, closed on the left, open on the right. Domain all reals; range all integers. | ⟦2.7⟧ = 2, ⟦−1.2⟧ = −2, ⟦3⟧ = 3 |

## Transformations

> In g(x) = a·f(b(x − h)) + k: h moves right, k moves up, a stretches or flips vertically, b squeezes or flips horizontally.

| Term | Definition | Hook |
|---|---|---|
| Vertical shift | f(x) + k moves the graph up k units (down if k is negative). Every output changes by k. | x² + 3 is x² up 3 |
| Horizontal shift | f(x − h) moves the graph RIGHT h units; f(x + h) moves it LEFT. It feels backwards because you need a bigger x to get the same input: x − 2 = 0 at x = 2. | (x − 3)² is x² moved right 3 |
| Reflection across the x-axis | −f(x) flips the graph upside down: every output changes sign. | −x² opens down |
| Reflection across the y-axis | f(−x) flips the graph left to right: every input changes sign. | √(−x) is √x mirrored to the left |
| Vertical stretch or compression | a·f(x) multiplies every output by a. If ∣a∣ > 1 the graph stretches taller; if 0 < ∣a∣ < 1 it compresses (flattens). | 3x² is narrower; (1/3)x² is wider |
| Horizontal stretch or compression | f(bx) squeezes the graph horizontally by a factor of 1/b when ∣b∣ > 1, and stretches it when 0 < ∣b∣ < 1. It's the reciprocal of what you'd guess, like horizontal shifts. | √(3x) is √x squeezed horizontally by 1/3 |
| Order of transformations | Read g(x) = a·f(b(x − h)) + k as: horizontal changes (b, then h), then vertical changes (a, then k). Factor out b first so the shift is h. | √(2x − 6) = √(2(x − 3)): compress by 1/2, then right 3 (not right 6) |

## Piecewise functions

> A piecewise function uses different rules on different parts of the domain.

| Term | Definition | Hook |
|---|---|---|
| Piecewise function | A function made of pieces, each with its own rule and its own interval. To evaluate, find which interval the input is in and use only that rule. | f(x) = x² if x < 0; 2x + 1 if x ≥ 0: f(−3) = 9, f(2) = 5 |
| Graphing a piecewise function | Graph each rule only over its interval. At each boundary use a closed dot if that x is included (≤, ≥) and an open dot if not (<, >). | x < 2 ends with an open dot at x = 2 |

# Deck 4: Combining and Inverting Functions

> Functions can be added, subtracted, multiplied and divided like numbers, plugged into each other (composition), and run backwards (inverses).

## Operations and composition

> (f + g)(x) = f(x) + g(x), and so on. Composition is different: the output of one becomes the input of the other.

| Term | Definition | Hook |
|---|---|---|
| Function operations | (f + g)(x) = f(x) + g(x); (f − g)(x) = f(x) − g(x); (fg)(x) = f(x)·g(x); (f/g)(x) = f(x)/g(x) with g(x) ≠ 0. For subtraction, put the whole g(x) in parentheses. | f = x + 2, g = x²: (f − g)(x) = x + 2 − x² |
| Composition | (f ∘ g)(x) = f(g(x)): first apply g, then put that whole output into f. Work inside out. Order matters: f(g(x)) usually differs from g(f(x)). | f = x², g = x + 1: f(g(x)) = (x + 1)²; g(f(x)) = x² + 1 |
| Composing expressions | To find f(g(x)) as an expression, replace every x in f with the whole g(x), in parentheses, then simplify. | f = 4x − 1, g = x²: f(g(x)) = 4x² − 1; g(f(x)) = (4x − 1)² |

## Inverses

> An inverse undoes a function: if f takes 2 to 7, f⁻¹ takes 7 back to 2.

| Term | Definition | Hook |
|---|---|---|
| Inverse function | f⁻¹ reverses f: it swaps every input and output, so f⁻¹(f(x)) = x. The −1 is not an exponent: f⁻¹(x) is not 1/f(x). | f(x) = x + 5 → f⁻¹(x) = x − 5 |
| Finding an inverse | Write y = f(x), swap x and y, then solve for y. That y is f⁻¹(x). | y = 2x − 3 → x = 2y − 3 → y = (x + 3)/2 |
| Graph of an inverse | The graph of f⁻¹ is the graph of f reflected across the line y = x. Every point (a, b) becomes (b, a). | (2, 8) on x³ → (8, 2) on ∛x |
| One-to-one function | A function where no output repeats: every horizontal line hits the graph at most once (horizontal line test). Only these functions have inverses that are functions. | x³ is one-to-one; x² is not (f(2) = f(−2)) |
| Verifying inverses | f and g are inverses exactly when f(g(x)) = x AND g(f(x)) = x. Compose both ways. | f = 3x, g = x/3: f(g(x)) = 3(x/3) = x ✓ |
