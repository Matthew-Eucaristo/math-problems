# A completion criterion for exact extremal entropy

Reza Rastegar’s final question in [*A Quadratic Bound for Stanley–Wilf Limits and Weighted Enumeration of Pattern-Avoiding Matrices*, §7, PDF p. 23](https://arxiv.org/pdf/2612.41305v1#page=23) asks for conditions under which counting exact maximizers gives the entropy obtained as the weight tends to infinity.

**Sufficient condition.** Suppose every inclusion-maximal π-avoiding n by n zero-one matrix has the maximum possible number of ones, for all sufficiently large n. Then the exponential rate of exact maximizers exists and equals the high-weight limit in the question. The conclusion also passes to any pattern with the same weight enumerators. This criterion does not decide arbitrary patterns.

## Counting deletions from completions

Write f(n) for the maximum number of ones, Eₙ for the number of maximizers and c for the limit of f(n)/n. By the hypothesis every avoiding matrix can be extended to a maximizer by repeatedly adding ones while possible. For any w > 0 the weight enumerator Zₙ(w), assigning weight w per one, satisfies

```text
Eₙ w^f(n) ≤ Zₙ(w) ≤ Eₙ (1+w)^f(n).
```

Indeed the lower bound counts only the maxima. For the upper bound count every submatrix obtained by deleting any subset of the ones of each maximizer. This counts all avoiding matrices and permits overcounting. In particular those within d ones of the maximum require at most Eₙ times the sum of binom(f(n),j) over 0 ≤ j ≤ d.

Take logarithms, divide by n and use the paper's pressure p(w) = lim n⁻¹ log Zₙ(w). This sandwiches the lower and upper limits of n⁻¹ log Eₙ between

```text
p(w) − c log(1+w)      and      p(w) − c log w.
```

The gap c log(1+1/w) goes to zero, proving existence and the claimed equality. Equality of weight enumerators transfers everything in the conclusion, since f(n) is the degree and Eₙ the leading coefficient.

## Checking the hypothesis for increasing patterns

Here is an elementary demonstration for π = 12…k. The paper cites earlier work on these extremal matrices on [p. 5](https://arxiv.org/pdf/2612.41305v1#page=5). This example illustrates the criterion and makes no claim of priority for the monotone case.

Put r = k−1. A chain of ones increases strictly in both coordinates. Consider a maximal avoiding matrix and a cell (i,j). Write P for the maximum chain length in the strictly northwest rectangle and S for that in the strictly southeast rectangle. Empty rectangles have length zero. Write P′ for the height of the northwest rectangle enlarged to include row i and column j.

* P ≤ P′ ≤ P+1 because a chain can use at most one cell on the two newly added sides. Also P′+S ≤ r by concatenation.
* At an occupied cell, append that cell to get P′ = P+1.
* At an empty cell, maximality forces P+1+S ≥ r+1, since adding the cell must create a forbidden chain. Thus P+S = r and P′ = P.

Consequently along each northwest-to-southeast diagonal, prefix height equals the number of occupied cells so far, by induction from the boundary. The reverse statement holds by rotating the matrix by 180 degrees. If any cell on a diagonal is empty, P+S = r there shows the diagonal contains exactly r ones. A full diagonal has length at most r. Every diagonal therefore attains the upper bound given by the minimum of its length and r. For n ≥ r the sum is r(2n−r). Every maximal matrix is maximum, as required.

Run `python3 -I -B verify.py` to check all square binary matrices through side four for each increasing pattern of length 2 through n. This independently tests single-cell maximality and the binomial counting bound. Run `lean -DwarningAsError=true Diagonal.lean` with Lean 4.37.1 to check the two numerical implications for the corner and diagonal arguments. The entropy proof and chain interpretation are given above.
