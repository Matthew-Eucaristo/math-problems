# The first failure of the layer bound with three rows

**Q343.** For **three rows** the first finite layer bound that cannot be attained is at 17 columns. Thus $(3,17)$ is also the lexicographically first such pair when $a\le b$, ordering by $a$ and then $b$. This answers the first-failure part of [Alm and Miller, Problem 3](https://arxiv.org/pdf/2611.19635v1#page=14) under that ordering and gives one refinement requested in Problem 5. Minimizing the larger dimension or the area is a different question.

| Columns | 13 | 14 | 15 | 16 | 17 |
|---|---|---|---|---|---|
| Integer layer bound | 58 | 54 | 52 | 51 | 51 |
| Height proved here | 58 | 54 | 52 | 51 | at most 50 |

## Get the exact denominator first

In a binary column with three cells choose a same-color pair of rows and its color. This gives one of six symbols. A word of length $b$ with multiplicities $k_1,\ldots,k_6$ forces at least $\sum_i\binom{k_i}{2}$ single-color rectangles. Equality is possible by making the third cell of each column the opposite color. Moving one occurrence from a larger to a smaller class whenever their sizes differ by at least two minimizes the sum. Thus for $b=6q+t$ with $0\le t<6$,
$$
 \rho(3,b)=6\binom q2+tq,\qquad
 H_b=\left\lfloor\frac{6\binom b2}{\rho(3,b)}\right\rfloor
$$
when $\rho(3,b)>0$. Here $H_b$ is precisely the integer layer bound. For $a=1,2$ or for three rows and $b\le6$, there are layers without any monochromatic rectangle and hence no finite bound.

## Why height 51 fails at 17

A stack of height 51 would require $51\cdot16=816$ distinct pairs of positions with specified symbols, exactly $6\binom{17}{2}$. Each layer would attain equality. Consequently each symbol occurs either twice or three times in every layer. Fix one symbol. It would have to account for **all 136 position pairs**. But each of the 51 layers contributes either one or three pairs. A sum of 51 odd numbers cannot equal 136.

This argument applies regardless of how a same-color pair was selected in a constant column. A repetition of a specified symbol at a pair of positions would already be a forbidden box. The obstruction is also visible through the per-color rectangle-free set bounds of [Fenner et al., Section 2](https://arxiv.org/pdf/1005.3750v2#page=4).

## Why 17 is first

[The matching construction for widths 7–12](../thin-stacks/README.md) reaches all earlier finite bounds through 12. The four blocks in [words.txt](words.txt) give the remaining constructions in increasing order of width. A line is a layer. Use symbols in this order, with row indices starting at zero.

| Symbol | Same-color rows | Color | Three cells from top |
|---|---|---|---|
| 0 | 0, 1 | 0 | 001 |
| 1 | 0, 1 | 1 | 110 |
| 2 | 0, 2 | 0 | 010 |
| 3 | 0, 2 | 1 | 101 |
| 4 | 1, 2 | 0 | 100 |
| 5 | 1, 2 | 1 | 011 |

The width 13 and 14 words came from swaps within layers. For widths 15 and 16 we grouped columns in triples or pairs respectively, rotating within each group and shifting the symbols in parallel. This reduced the search to finding disjoint sets of position pairs. No assumption about possible symmetries is needed to validate the words.

Save [verify.py](verify.py) and [words.txt](words.txt) together. The checker first counts occurrences of colored position pairs. It then reads the actual bits of the lifted arrays and tests every pair of layers and rows for two common columns of the same color. It does the latter for four rows by appending the opposite of the majority color. As in Q341 this also certifies the three-row restriction and yields identical heights with four rows.
