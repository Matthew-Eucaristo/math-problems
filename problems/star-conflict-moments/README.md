# The sharp scale for disjoint row stars

[Cardin, Collins and Nagatsu, arXiv:2612.13224v1, open questions on p. 22](https://arxiv.org/pdf/2612.13224v1#page=22) ask for incidence conditions under which the first nonzero coefficient remains accurate as a conflicting support grows.

## Answer

In a uniform $N$ by $N$ permutation matrix $P$, choose $b$ distinct rows. In row $i$ take a set $C_i$ of $d_i\ge 2$ columns. Require the sets $C_i$ to be pairwise disjoint. All entries have exponent one. Write $m=\sum_i d_i$ and

$$
M=\mathbb E\prod_i\prod_{y\in C_i}(P_{iy}-1/N),\qquad
L=(-1/N)^m\prod_i(1-d_i).
$$

Then **$M/L\to1$ exactly when $b^2/N\to0$**, uniformly over the sizes. The row stars can grow arbitrarily subject to fitting on the board. For example, one star can use all $N$ columns and give equality. Splitting those same $N$ cells into $N/2$ disjoint pairs for even $N$ destroys the approximation.

In fact, for $F(k)=N^k/(N)_k$, where $(N)_k$ is the falling factorial,

$$
F(b)\ \le\ M/L\ \le\ F(2b).
$$

Disjointness gives $2b\le N$. With fixed incidence both bounds tend to one, so $L$ is indeed the first surviving term. This answers the request for an incidence condition. Other conflict graphs, matching supports with mixed powers and the separate block-size question remain outside this result.

## Why the bounds work

Let $H_i$ indicate that the permutation hits $C_i$ in row $i$. The product in that row is $(-1/N)^{d_i}(1-NH_i)$. For any $k$ rows, the expectation of the product of $NH_i/d_i$ is $F(k)$. One can pick the target columns in $\prod_i d_i$ ways, all distinct, then complete the permutation. In Lean the same count follows by swapping an unassigned row with the next row in every possible way.

With $\Delta f(k)=f(k+1)-f(k)$ and $E=1+\Delta$, a row of size $d$ contributes the operator

$$
B_d=\frac{dE-1}{d-1}=E+\frac{\Delta}{d-1}.
$$

Applying all these operators to $F$ at zero gives exactly $M/L$. The signs in the original expansion cancel, so a termwise absolute bound there would lose information.

All forward differences of $F$ are nonnegative on the available range. Start with $(N-k)\Delta F(k)=k F(k)$. Subtract successive equations to obtain, for $j\ge 1$,

$$
(N-k)\Delta^{j+1}F(k)=k\Delta^j F(k)+j\Delta^{j-1}F(k+2).
$$

Induct on the order of the difference. Every $B_d$ preserves this property, and on such sequences $E f\le B_d f\le E^2 f$ since $E^2-B_d=(1-1/(d-1))\Delta+\Delta^2$. Iteration proves the sandwich.

Writing $A(k)=k(k-1)/2$, the recurrence for $F$ also gives

$$
A(b)\le N(M/L-1),\qquad (N-A(2b))M/L\le N.
$$

The first inequality forces $b^2/N\to0$ if the relative error vanishes. The second bounds the ratio above by $1/(1-2b^2/N)$ once $2b^2<N$. Together they give the two directions.

## Verification

`Stars.threshold` starts from the mean over all permutations of the products of centered cells. It includes the limit in both directions. `Stars.sandwich` and `Stars.error` give the finite bounds. Run with the repository's Lean 4.33.1 environment.

```sh
(cd problems/f3-forest-edge-indifference && lake env lean -DwarningAsError=true ../star-conflict-moments/Stars.lean)
python3 problems/star-conflict-moments/verify.py
```

The independent check enumerates all permutations for each of 66 size profiles through order eight and compares exact fractions. It also checks the two bounds on 163 distinct larger profiles.
