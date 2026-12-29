# Forty-two layers from seven triples

**Q340.** For a $7\times7$ base the largest box-free height in two colors is **42**. This fills an unstarred upper bound in [Alm and Miller, Table 3](https://arxiv.org/pdf/2611.19635v1#page=5), one case of [Problem 3](https://arxiv.org/pdf/2611.19635v1#page=14).

## One layer

Label rows and columns by $0,\ldots,6$ and do arithmetic modulo 7. In row $i$ write ones in columns $i,i+1,i+3$ and zeros elsewhere. The first three rows look like this.

```text
1 1 0 1 0 0 0
0 1 1 0 1 0 0
0 0 1 1 0 1 0
```

Each pair of rows shares exactly one 1, because the six ordered differences of distinct members of $\{0,1,3\}$ give the six nonzero residues. These are the lines of the Fano plane in cyclic form. The union of two lines has size five. Thus two rows have **one common 1 and two common zeros**, so their only single-color rectangle is a zero rectangle. For example rows 0 and 1 give columns 5 and 6.

## Move each pair exactly once

Make 21 layers by moving every column $j$ to $uj+v$ for
$$
u\in\{1,2,4\},\qquad v\in\{0,1,\ldots,6\}.
$$
For each fixed row pair, its pair of zero columns visits every unordered pair exactly once. Indeed, given a target pair, the ratio of the target difference to the original difference can be taken in either sign by ordering the target. Exactly one sign lies in $\{1,2,4\}$, which fixes $u$, and then $v$ is unique.

Append the 21 color reversals. For each pair of rows and columns there is now exactly one all-zero layer on those corners and exactly one all-one layer. A monochromatic box would need two layers of the same kind. This proves existence.

## Why even one more is impossible

Each column contributes at least $\binom32+\binom42=9$ same-color pairs, hence there are at least 63 occurrences across 42 choices of row pair and color. A choice occurring $k$ times produces $\binom{k}{2}\ge k-1$ rectangles. Thus every layer has at least 21 monochromatic rectangles, as in the paper. Since the $2\binom72^2=882$ possible colored positions cannot repeat, there are at most $882/21=42$ layers.

Run [verify.py](verify.py) to build the grid and check both exact coverage and all 379,701 boxes, using only the Python standard library. Pass `--print-grid` to print the entire coloring.
