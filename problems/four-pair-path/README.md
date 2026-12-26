# Four pairs force three layers of colors

**Partial answer to Q124.** In [Question 3, pp. 18–19](https://arxiv.org/pdf/2612.31388v1#page=18), Fath-Tabar and Alikhani ask when equality of linear chromatic number and treedepth survives a lexicographic substitution in the specified formula. Here is a family where the formula holds.

Let $G$ have treedepth four and contain a simple path on eight vertices. Replace every vertex by $m\ge1$ independent vertices, joining consecutive fibers completely along each base edge. Then
$$\chi_{\mathrm{lin}}(G\circ\overline{K}_m)=3m+1.$$
In particular this holds on each base path $P_n$ with $8\le n\le15$. Taking $m=1$ recovers $\chi_{\mathrm{lin}}(G)=4$, so these bases satisfy the premise of the question.

A coloring is **linear** if every nonempty simple path has some color occurring exactly once. Paths may have chords. The proof uses a weaker necessary condition. On every path at least one color occurs an odd number of times. This weaker condition alone already forces the lower bound.

## Start with eight bags

Take the eight consecutive fibers of the chosen path. Ignore any additional edges. A lower bound here holds even if the fibers have internal edges, since deleting edges only removes paths. On a path base an optimal coloring looks like this for $m=2$.

| Position | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| Block | A | A | B | B | C | C | D | D |
| First copy | 0 | 1 | 0 | 3 | 0 | 1 | 0 | 5 |
| Second copy | 0 | 2 | 0 | 4 | 0 | 2 | 0 | 6 |

The repeated palette in block C saves colors. Why can't D repeat B as well? Taking the first copy in every bag would give the path $0,1,0,3,0,1,0,3$. No color occurs once. The same obstruction works even when we must take several copies in each bag to see it.

## Turn paths into binary vectors

Suppose there are $k$ colors. Use one binary coordinate per color and add modulo two. Match the $m$ vertices of each odd bag bijectively to the $m$ vertices in the next bag. For each matched edge record the sum of its two color unit vectors. For each of A, B, C and D take the span of its $m$ edge vectors, using the same letter for the span.

**Interval rule.** Select any consecutive run of blocks, and a nonempty subset of matched edges in each selected block. Read each edge left to right, taking the edges within a block in any order. Consecutive edges in a block connect because the two bags are completely joined. Across a block boundary we go from an even bag to the next odd bag. No vertex repeats. The sum of the selected vectors therefore records exactly the color parities on a simple path and cannot be zero.

The one-block rule makes each list of $m$ vectors independent. Thus each span has dimension $m$. Every nonzero vector in a span comes from a nonempty subset. The interval rule forbids a zero sum of nonzero vectors on any consecutive run of blocks.

## One triple must be independent

Within A, B, C a nontrivial zero sum can only use A and C with B skipped. Every other nonempty support is an interval. Such a relation requires a common nonzero vector $x\in A\cap C$. Similarly, failure of independence in B, C, D requires $0\ne y\in B\cap D$.

If both failures occur, choose $x,y,x,y$ in order. Their sum is zero on the full interval, a contradiction. Hence either the first three or the last three spaces form a direct sum. Their combined dimension is $3m$. Each edge contributes two color occurrences, so every vector lies in the even-weight subspace of dimension $k-1$. This proves $k\ge 3m+1$.

The same reasoning works for unequal bag sizes. If the four pairs admit matchings of sizes $a,b,c,d>0$, the lower bound becomes $1+b+c+\min(a,d)$.

## Matching upper bound and limits

[Theorem 4.11, pp. 7–8](https://arxiv.org/pdf/2612.31388v1#page=7) gives the upper bound. To see it directly, choose a rooted elimination forest of height four for $G$, with each base edge joining an ancestor and descendant. Use $m$ distinct colors per depth at depths one to three, reusing each palette across nodes at the same depth, and one last color at depth four. Along a path the shallowest base node is unique. All nodes on the path have the same ancestor at that minimum depth, since adjacent nodes are comparable. Each visited copy there has its own color on the path, except at depth four where the path must be a singleton.

For paths of order up to 15, repeated midpoint deletion gives height at most four. The lower bound at $m=1$ forces height at least four from order eight onward. The path $P_8$ is outside the sufficient condition in [Corollary 4.12](https://arxiv.org/pdf/2612.31388v1#page=8). Any subgraph of a path whose connected induced subgraphs of order at least two have a dominating edge has components of order at most four, hence depth at most three.

For arbitrary nonempty $H$ of order $m$ the argument only gives $3m+1$ as a lower bound here. It does not supply the additional $\chi_{\mathrm{lin}}(H)-1$ colors when $H$ has edges. The general question remains open in this note. No claim of priority is made.

## Replay

- `lean -DwarningAsError=true Blocks.lean` with Lean 4.37.1 checks [two abstract lemmas](Blocks.lean). The hypotheses encode the two three-block gap conditions and the four-block exclusion. The construction from a graph, dimension count and upper bound are written arguments.
- `python3 -I -B verify.py` runs [an independent finite check](verify.py). It enumerates binary spaces of dimension one in ambient dimensions two and three, and of dimension two in dimensions four through six. Fixing the first two spaces as coordinate blocks is valid since their intersection is trivial and a combined basis extends to an ambient basis. The test uses all interval sums, then checks the resulting ranks. It also constructs the matched paths for the displayed coloring pattern with $m=1,2,3,4$.
- From the repository root, `python3 -I -B scripts/crosschecks/path_fibers.py` independently enumerates all 5,048 path supports for $m=2$ and tests the full singleton condition. It excludes six colors and checks the seven-color example. None of the enumerations is needed for the general proof.
