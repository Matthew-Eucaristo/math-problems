# The limit of cell weights on triangular cylinders

[Hocquard, §9, question 12](https://arxiv.org/pdf/2612.32412v3#page=129) asks for odd-height acquisition numbers and a hand proof of the height-five lower bound. A token stack may merge into a neighboring stack at least as large. Each cell starts with one token. Let $m\ge2$ be the circumference. A cylinder of height $h$ has $m$ cells of each orientation per row.

**The best translation-invariant cell-weight bounds in heights five and seven, allowing negative weights and using all planar footprints, are $15m/11$ and $31m/17$ respectively.** For $m\ge8$ even arbitrary cell weights on the cylinder cannot improve them. Hence a purely additive cell-weight proof of the known height-five slope $7/5$ is impossible. For height seven this gives a concrete lower bound $\lceil31m/17\rceil$, improving the volume bound. The exact height-seven slope and the requested hand proof are still open here.

## Lower bounds

A footprint is a set of cells whose initial tokens can be merged into one stack. Final footprints partition the board. Index cells as $(a,b,0)$ and $(a,b,1)$ for upward and downward. The first is adjacent to the second and its translates by $(-1,0)$ and $(0,-1)$. Give cells the following weights in row order.

| Height | Upward | Downward | Maximum per stack |
| --- | --- | --- | --- |
| 5 | 9, 4, 4, −2, 0 | 0, −2, 4, 4, 9 | 22 |
| 7 | 13, 8, 8, 3, 3, −4, 0 | 0, −4, 3, 3, 8, 8, 13 | 34 |

The first row of this table is the certificate already given on p. 115 of the paper. Total weights are $30m$ and $62m$. Dividing by the last column gives the claims.

Here is a finite proof of the stack bounds. A degree-three root receives at most three times and at most doubles each time, hence its size is at most eight. Lift its fusion tree to the infinite strip. Distinct vertices stay distinct since they project to distinct cells. For each size $k$ and root $z$, list all footprints recursively. The size-one list is the singleton. For the last merge, choose a neighbor $w$ and $1\le j\le\lfloor k/2\rfloor$. Combine any disjoint footprints rooted at $z,w$ of sizes $k-j,j$. This rule is both necessary and sufficient by performing the two constructions before merging. Translate each result into the strip in every available row. The accompanying exhaustive check gives 193 and 301 distinct vectors of row counts and the maxima in the table.

## Why no cell weights can do better

For $m\ge8$ every listed planar shape projects injectively, since it spans at most seven horizontal steps along its tree. It remains constructible. Average any feasible weight assignment over all column translations. This preserves both its total and its cap per footprint, so row weights suffice.

A row profile records the upward then downward count in each successive row. For example, the height-five profile 0000002222 consists of two of each orientation in each of the last two rows. The following short lists give a multiset of feasible profiles, with multiplicities.

| Height 5 | Copies | Height 7 | Copies |
| --- | ---: | --- | ---: |
| 0000000112 | 4 | 00000000000132 | 2 |
| 0000002222 | 6 | 00000000002212 | 6 |
| 0000012122 | 12 | 00000000002222 | 3 |
| 0000221200 | 4 | 00000000012122 | 6 |
| 0000221210 | 4 | 00000000221210 | 4 |
| 0121220000 | 8 | 00000022220000 | 4 |
| 2110000000 | 3 | 00000121220000 | 6 |
| 2122000000 | 6 | 00002212100000 | 6 |
| 2212100000 | 12 | 00002222000000 | 4 |
| 2310000000 | 1 | 01212200000000 | 4 |
| | | 21220000000000 | 6 |
| | | 22121000000000 | 6 |
| | | 22220000000000 | 3 |
| | | 23100000000000 | 2 |

The first multiset has 60 members and covers every coordinate 44 times. The second has 62 members and covers every coordinate 34 times. Adding the corresponding inequalities, each with cap one, bounds the sum of the row weights by $60/44$ or $62/34$. Multiplication by $m$ proves optimality for additive weights. The multisets do not assert the existence of compatible placements.

## Checks

Run `lean -DwarningAsError=true Weights.lean` for the two linear implications over integers. Rational certificates follow by scaling and the same positive combinations work over the reals. Run `python3 -I verify.py` for the independent footprint generation, profile membership, weights and coverage counts. Projection and averaging are written arguments.
