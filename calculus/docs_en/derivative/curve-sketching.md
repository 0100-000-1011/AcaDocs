# Curve sketching

> Theme: Derivatives and Differentials · Applications of derivatives

## A systematic procedure for curve sketching

Assembling all the tools above (monotonicity, extrema, convexity, inflection points, asymptotes) gives a sketch of the graph. The standard steps:

1. **Domain**: find where $f$ is defined and mark discontinuities;
2. **Intercepts**: solve $f(x)=0$ and compute $f(0)$;
3. **Symmetry**: check whether $f$ is odd, even or periodic;
4. **Asymptotes**: horizontal, vertical and slant (see [infinity and asymptotes](../limits/infinity-asymptote.md));
5. **First derivative**: zeros and non-existence points of $f'$, giving monotonicity intervals and extrema;
6. **Second derivative**: zeros and non-existence points of $f''$, giving convexity intervals and inflection points;
7. **Synthesis**: plot all this information on a number line and join it into a smooth curve.

## An example

Sketch $f(x)=\frac{x^2}{x^2-1}$:

- Domain $x\ne\pm1$; $x=\pm1$ are vertical asymptotes;
- Even function;
- Horizontal asymptote $y=1$ ($f\to1$ as $x\to\infty$);
- $f'=\frac{-2x}{(x^2-1)^2}$ changes sign at $x=0$ (positive $\to$ negative), so $x=0$ is a maximum with $f(0)=0$;
- Analyse $f''$ for convexity and inflection points.

Putting this together gives a graph with a single peak in the middle, separated by the vertical asymptotes from the branches that approach $y=1$ at both ends.

## A technical detail

Lecture p26–30 discusses sketching directly from $f''$ instead of using Thm 1.2.10. When the sign of $f'$ is hard to read off directly, one can first sketch $f'$ from the sign of $f''$, then recover $f$ from $f'$ — this "graph of derivative $\to$ graph of function" recursion is a practical sketching technique.

!!! note "Lecture reference"
    L13 §2.6.4–§2.6.5: inflection points (p3–12), sketching procedure (p13), Example 1.2.46 (p16–23).
