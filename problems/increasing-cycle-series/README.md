# Counting 123-avoiders whose cycles increase

[Ayman Sulaiman Al Adawi's A403164](https://oeis.org/A403164), dated
3 December 2026, asks for the ordinary generating function of permutations
avoiding 123 in one-line notation, with each cycle increasing when started
at its smallest entry. We obtain the proposed formula, with a refinement
by the number of three-cycles.

For example, the cycle $(1\,2\,3)$ contributes the word 231 and is
allowed. Its inverse has word 312, which also avoids 123, but its cycle
fails the increasing requirement. At size three the count is four.

## Three cases suffice

Use $x$ to mark points. Write $z=x^2$ and
$C=C(z)=(1-\sqrt{1-4z})/(2z)$, so $C=1+zC^2$. Put $t=zC/(1-x)$.
The contributions are

| Three-cycles | Generating function | Counts for sizes 6, 7, 8 |
|---|---|---|
| None | $(1+2x)/\sqrt{1-4z}-xC$ | 20, 35, 70 |
| One | $x^3 C(1+t)/((1-x)^2(1-t))$ | 12, 28, 54 |
| Two | $x^6 C^3/((1-x)^2(1-2zC))$ | 1, 2, 8 |

The OEIS entry already observes that no increasing cycle has length
at least four, since its first three positions give an increasing triple
of images. With no three-cycle, we count the 123-avoiding involutions.
Their classical count is $\binom{n}{\lfloor n/2\rfloor}$ by
Simion and Schmidt, [Restricted permutations, Proposition 3](https://doi.org/10.1016/S0195-6698(85)80052-4).
One can also sum the two-column standard tableau counts by the
Robinson–Schensted correspondence. Separating even and odd sizes gives
the first row.

For cycles $(a,b,c)$ and $(a',b',c')$ with $a<a'$, we must have
$b>b'$, since otherwise the images at $a,a',b'$ increase. Next
$c<c'$, since otherwise the images at $a',b',b$ increase. Thus the
six points occur in order $a,a',b',b,c,c'$. With three such cycles
in order of their first points, their last points also increase, and
the images at these last points increase. This is impossible.
[Obstruction.lean](Obstruction.lean) proves these two assertions.

## A useful block of a permutation

Let $F(p,r,d)$ count 123-avoiders of length $p+r+d$ such that

* the smallest $p$ values appear in decreasing order,
* the last $r$ positions have decreasing values, and
* those positions contain none of the smallest $p$ values.

Then $\sum_{d\ge0} F(p,r,d)z^d=C^{p+r+1}$. To see why, take $r>0$
and delete the final value, say $p+j+1$. The $p+j$ smaller values must
be decreasing, as any ascent on them would end in a 123 with the deleted
value. Earlier members of the final run are larger than it, so $0\le j\le d$.
Conversely reinsert the final value at that rank and raise the existing
values at least that large by one. This gives the exact recurrence

$$F(p,r,d)=\sum_{j=0}^d F(p+j,r-1,d-j).$$

Reverse-complementing the inverse (reflecting the plot across the
anti-diagonal) exchanges $p,r$. The case $p=r=0$ is the classical Catalan
enumeration of 123-avoiders. Induct on $d$, then on $p+r$ at fixed $d$,
exchanging the roles if $r=0$. The proposed series satisfies the
recurrence because $\sum_{j\ge0} z^j C^{p+j+r}=C^{p+r+1}$. This proves
the block formula.

## Where the remaining points can go

Plot a permutation as pairs (position, value). A 123 is a chain of
three points strictly increasing in both coordinates. Remove the cycle
points on both axes and label the resulting open intervals from 0 upwards.
A cell $ij$ has position in interval $i$ and value in interval $j$.
The remaining plot is symmetric because the remaining cycles are fixed
points and transpositions.

Here are the two grids. A dot rules out a cell, a D forces a decreasing
sequence in the cell, and a star is the central cell of the block counted
by $F$, or its transpose. Zero-based ranks are used for the skeletons.

```text
one cycle    two cycles
  0123         0123456
0 ..D*       0 .....D*
1 .D.D       1 ...D..D
2 D.D.       2 ..D....
3 *D..       3 .D...D.
             4 ....D..
             5 D..D...
             6 *D.....
```

For clarity, here is a reproducible derivation and a check that these
conditions suffice.

1. Draw the fixed plot with image ranks 120 or 325401. Give rank $i$
   coordinate $2i+1$ on each axis. A gap $i$ has coordinate $2i$.
   Delete a cell if its point or the transposed point forms an increasing
   chain with two fixed points. In each surviving cell comparable to a
   fixed point, two increasing entries would form a chain with that
   point. These are exactly the D cells.
2. A chain using one fixed point and two distinct remaining cells is
   possible only for one cycle, in cells 20 and 31 on either side of
   the last fixed point. Both cells cannot be occupied together.
3. A chain with no fixed point has to lie in the outer block or its
   transpose. For one cycle that block consists of cells 02, 03, 13.
   For two cycles it consists of 05, 06, 16. Indeed, three different
   cells in weakly increasing row and column order give exactly these
   lists or their transposes. Repeated cells must be stars, and only
   cells of the same block can be comparable to a star.

These small grid comparisons are fully enumerated by the function
`cells` in [verify.py](verify.py). On either axis it permits equal gap
indices, since two different coordinates may lie in the same gap.
It never permits reusing a fixed coordinate. Thus it checks a superset
of all possible chain patterns. Every exclusion in the first two steps
uses strict comparisons with the fixed points. In particular an entry
in 20 and one in 31 necessarily produce the forbidden chain.

## Reading the grids

For one cycle let $p,d,r$ be the occupancies of 02, 03, 13 respectively.
By symmetry and step 2, $pr=0$. Reading just these three cells in order
of position and relabeling their values gives the block counted by $F$.
The smallest $p$ values lie in 02 and the last $r$ positions lie in 13.
After transposing this block, the remaining points belong to the two
diagonal cells 11 and 22. Each must reverse its available positions,
which uniquely specifies its involution, including a possible fixed point.

Suppose first $r=0$. For $v$ additional diagonal points in interval 2,
choose the locations of the $p$ transposed entries there in
$\binom{v+p}{p}$ ways. Interval 1 has arbitrary diagonal size. Thus the
two intervals give $(1-x)^{-p-2}$. For $p=0$ exchange the roles.
The term $p=r=0$ occurs once, and every positive size of the nonempty
side contributes twice. Counting each transposition with $z$ gives

$$
\frac{x^3 C}{(1-x)^2}\left(1+2\sum_{p\ge1} t^p\right).
$$

For two cycles use $p,d,r$ for 05, 06, 16, with no further exclusion.
Let $m,n$ be the sizes of 13 and 35. Intervals 2 and 4 have independent
diagonal reversals. In intervals 1, 3 and 5 respectively, choose which
positions participate in each of the two incident cells. This gives

$$
\binom{r+m}{m}\binom{m+n}{m}\binom{n+p}{n}.
$$

Once chosen, decreasing order uniquely pairs the positions of 13 and 31,
and those of 35 and 53. The relative order of the outer block determines
all its entries and their transposes, with no further choices. This also
constructs the inverse of the decomposition.

Sum over $d$ first to obtain $C^{p+r+1}$. Summing over $p,r$ with their
two binomials gives $C(1-zC)^{-m-n-2}=C^{m+n+3}$. The remaining sum
over $m,n$ contributes $\sum_{k\ge0}(2zC)^k$ after removing $C^3$.
Including the six fixed cycle points and the two diagonal intervals
gives the last row of the table.

## The resulting identity

Adding the three rows gives

$$
\sum_{n\ge0}a(n)x^n=
\frac{(1+3x-2x^2-7x^3)/\sqrt{1-4x^2}-(1+x+2x^2-3x^3)}
     {2x(1-x)^2}.
$$

To check the simplification put $y=xC$. Then $C=1+y^2$,
$x=y/(1+y^2)$ and $\sqrt{1-4x^2}=(1-y^2)/(1+y^2)$.
The polynomial comparison after clearing denominators is in `algebra`.
The numerator at the apparent pole at zero vanishes, and the series
starts with 1 for the empty permutation.

## Reproduce the checks

Run `python3 -I -B verify.py` and `lean -DwarningAsError=true Obstruction.lean`
with Lean 4.37.1. The Python program enumerates all restricted blocks
through size eight, counts the three cases independently through size
twelve, checks all 35 published initial terms, and verifies the finite
grid and polynomial identities. The generating-function argument is
written in prose. The Lean lemmas establish the obstruction only.

The conjecture and initial terms come from [OEIS A403164, pinned export](https://github.com/oeis/oeisdata/blob/faa633fea89877e0ae9f325dad0f9609bc33431e/seq/A403/A403164.seq),
© OEIS Foundation and contributors. This adaptation is available under
[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
