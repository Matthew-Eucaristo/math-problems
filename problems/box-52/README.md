# A box-free 5 × 7 × 52 grid

**Q339.** The exact answer is **$N(5,7)=52$**. This is a counterexample to the conjecture $N(5,7)=50$ in [Alm and Miller, Section 6, pp. 7–8](https://arxiv.org/pdf/2611.19635v1#page=8). The authors give [a 50-layer certificate](https://github.com/algorithmachine/box-free-colorings/blob/main/5x7x50_exact_zero_certificate.txt). Our construction attains their counting bound. It settles this instance of [Problem 3](https://arxiv.org/pdf/2611.19635v1#page=13).

A box uses two different rows, two different columns and two different layers. All eight corners must have one color to violate the rule. Inside each layer, mark each single-color rectangle by its row pair, column pair and color. **A forbidden box is exactly a repeated mark.**

## Why 53 is impossible

There are $2\binom52\binom72=420$ marks. Each column in a layer contributes at least $\binom22+\binom32=4$ same-color pairs of rows. Distribute the resulting 28 or more occurrences over the 20 choices of row pair and color. If a choice occurs in $k$ columns, it gives $\binom{k}{2}\ge k-1$ marks. Summing gives at least $28-20=8$ marks per layer. This is the paper's layer bound, and $53\cdot8>420$.

## Four symmetries applied to fourteen layers

[All 52 layers](layers.txt) are printed in order, each as five lines of seven bits. Here is a shorter prescription. Index rows and columns from zero. An integer in a seed gives one column, with its least significant bit at the top. For example the first two columns use masks $7$ and $11$, giving $11100$ and $11010$ when read top to bottom. They give a color-one rectangle on rows 0 and 1.

```text
 7 11 18 17  5 10 28
 6  9 11  7 18 17 28
 3 22  5 10 20 13 25
 3 12 26 18 25  6 21
12 18 11 28 17  7 22
 6  5 24 21 12 19 11
 7 22 17  9 10 28  5
11 17 22 24  6 21 13
 7 17 13 10 22 28 19
11 12  6  5 24 18 21
 5 13 22 17 28 10 11
 9  7 19  6 17 26 28
10 20 19  6 13 24  3
 7 12 25 10 18 22 17
```

For each line take the distinct images under $1,B,A,AB$. Apply these commuting operations.

* $A$ swaps rows $(0,1),(2,3)$ and columns $(0,1),(2,3),(4,5)$.
* $B$ swaps rows $(0,1)$ and columns $(0,1)$, then switches both colors.

The first two seeds are fixed by $A$. The orbit sizes give $2+2+12\cdot4=52$ layers. These seeds were found by searching for disjoint sets of marks under the two operations. Only the certificate is needed to check the result.

For each layer, run over the ten row pairs. For each color list the columns where both rows have that color. Mark **all** pairs of columns in that list. Each layer gives eight marks and no mark occurs twice. The four unused marks are exactly both colors at each of the following two positions.

| Rows | Columns |
|---|---|
| 0, 1 | 4, 5 |
| 2, 3 | 0, 1 |

[verify.py](verify.py) performs that check, compares the expansion with [layers.txt](layers.txt) when present, and separately tests the eight corners of all 278,460 boxes. Run with Python 3.10+ and assertions enabled. The search algorithm and its random seed are irrelevant to both verifications.

## Why a simple color swap would fail

One might try taking 26 layers and adding their color reversals. In that case even the marks **without** color must be disjoint among the 26 layers. For a row pair $i,j$, let $H_{ij}$ count the cells where the two rows disagree, over all columns of all 26 layers. For each layer and color let $k$ count matching columns of that color as above. Put $E_{ij}=\sum(\binom{k}{2}-k+1)\ge0$, summed over these 52 choices. The number of rectangles at this row pair is
$$
R_{ij}=26(7-2)-H_{ij}+E_{ij}.
$$
Let $D_{ij}=21-R_{ij}\ge0$ be the unused positions. By the same column count as before, $\sum_{i<j}(R_{ij}-E_{ij})\ge26\cdot8$, hence $\sum_{i<j}(D_{ij}+E_{ij})\le2$.

But $D_{ij}+E_{ij}\equiv1+H_{ij}\pmod 2$. Split the five rows by the parity of their total number of ones. At least $\binom22+\binom32=4$ pairs are in the same class, so have even $H_{ij}$ and odd $D_{ij}+E_{ij}$. This is impossible. The row and column permutations in $B$ let the construction avoid that obstruction.
