# From six symbols to stacks with three or four rows

**Q341.** For the thin bases in [Alm and Miller, Tables 1 and 3](https://arxiv.org/pdf/2611.19635v1#page=3), the two heights coincide. In the range $7\le b\le12$ they are
$$
N(3,b)=N(4,b)=\left\lfloor\frac{6\binom b2}{b-6}\right\rfloor.
$$

| Columns $b$ | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|
| Maximum layers | 126 | 84 | 72 | 67 | 66 | 66 |

The first entry was constructed in the paper. These are instances of [Problem 3](https://arxiv.org/pdf/2611.19635v1#page=14). The two-dimensional color problem used below has prior work by [Fenner, Gasarch, Glover and Purewal, Theorem 3.6](https://arxiv.org/pdf/1005.3750v2#page=16). Their construction gives $\lfloor r/(b-r)\rfloor\binom b2$. Keeping the rounding until the end matters, for example at $r=6,b=10$. We give a direct proof of the sharper formula here, without a priority claim.

## Read a column as one of six symbols

For a binary column of height three choose a same-color row pair and record that pair and its color. There are six symbols. In a box-free stack the resulting array of words cannot have the same symbol on all four corners of any rectangle. Such a rectangle would identify a row pair and a color shared by two columns on each of two layers.

Conversely, use each symbol to write the chosen color on its two rows and the opposite color on the remaining row **and on row four**. The only same-color pairs are now the specified pair and the pair formed by its remaining row and row four. Each of these two colored pairs identifies the original symbol. A box would therefore force a repeated-symbol rectangle. Deleting row four also works. This proves the equivalence, including $N(3,b)=N(4,b)$ for every $b$ (with unbounded height allowed).

## Build the words by distributing pairs

More generally let $r<b\le2r$ and $t=b-r$. Each length-$b$ word on $r$ symbols consumes at least $t$ pairs of positions with identical symbols, since $\binom k2\ge k-1$ for each multiplicity $k$. There are $r\binom b2$ available pairs with a specified symbol. Thus the height is at most $h=\lfloor r\binom b2/t\rfloor$.

We construct $h$ words, with exactly $t$ disjoint pairs in each.

1. Take $r$ copies of the complete graph on the $b$ positions. Partition the edges of each copy into $b-1$ matchings for even $b$, or $b$ for odd $b$, by a round-robin schedule. For odd $m$ the pairs $i+j,i-j$ modulo $m$ for $1\le j\le(m-1)/2$ form one round for each $i$. Every pair has a unique midpoint. For even $b$ use $m=b-1$ and pair the extra point with $i$. Since $t\le\lfloor b/2\rfloor$ the total number of matchings is at most $h$. Add empty matchings up to $h$.
2. While two sizes differ by at least two, take their alternating union. Its components are paths and even cycles, counting parallel edges as a two-cycle. Some path has one more edge from the larger matching. Interchange membership along that path. The sum of squared sizes decreases, so we finish with sizes differing by at most one. Each is at least $t$ since the total is at least $ht$. Trim each to exactly $t$.
3. Make a bipartite graph joining a word to the position pairs in its matching. Degrees are $t$ on the left and at most $r$ on the right. Give its edges a proper $r$-coloring. To see this directly, add edges one by one. Given missing colors $a,b$ at the left and right endpoints respectively, use the common color if equal. Otherwise swap $a,b$ along the two-color component of the left endpoint. It cannot contain the right endpoint, as a path from left to right has odd length, would start in $b$ and end in $b$, which is missing there. Now use $b$.
4. In each word put the assigned symbol at both ends of each position pair. Fill the $b-2t=r-t$ singleton positions with the distinct unused symbols. Each repeated pair has a different symbol in every word that uses it. This is the desired rectangle-free array.

[verify.py](verify.py) implements all four steps for $2\le r\le10$, then tests the lifted four-row colorings for $r=6$ by comparing every two layers and rows. The three-row stacks are restrictions of those same grids.
