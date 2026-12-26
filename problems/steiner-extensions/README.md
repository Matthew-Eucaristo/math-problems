# Testing a fixed Steiner doubling by binary choices

[Gionfriddo and Voloshin, Problem 1](https://arxiv.org/pdf/2612.30869v1#page=9) asks which 1-factorizations preserve the lower chromatic number. [Problem 3](https://arxiv.org/pdf/2612.30869v1#page=10) asks when doubling fills the gaps in the feasible color counts. We give necessary and sufficient tests for a **given** factorization. There can be exponentially many tests. The old admissible colorings are input to the tests and can themselves be expensive to list.

## Reducing a palette to two choices per vertex

Let $X$ be the old points of a Steiner triple system. In a doubling there are $N=|X|+1$ new points $Y$. Each old point $x$ indexes a perfect matching $F_x$ on $Y$. Together the matchings use every pair exactly once. For $uv\in F_x$, insert the triple $\{x,u,v\}$. Each triple must have exactly two colors.

Fix an admissible old coloring with classes of sizes $a_1,\ldots,a_k$. Label $uv$ by the color $L(u,v)$ of its unique matching index. Each vertex sees exactly $a_i$ edges labeled $i$.

**Test.** For each $i$ and each set $T\subseteq Y$ of size $a_i+1$, perform the following steps.

1. Discard $T$ if an internal edge has label $i$. Otherwise fix the color $i$ throughout $T$.
2. For each $u\notin T$ form the set of labels on edges to $T$ after removing label $i$. It is nonempty because there are only $a_i$ edges labeled $i$ at $u$. If the set is $\{j\}$ allow $i,j$ at $u$. If it contains multiple labels allow only $i$.
3. Introduce one Boolean variable per vertex to choose from its two options. A forced color occupies both options. For each edge $uv$ forbid every choice pair for which the two colors and $L(u,v)$ fail to have exactly two distinct values. Each forbidden pair is one clause with two literals. Accept if the resulting 2-SAT instance is satisfiable.

An old coloring extends using its own palette **if and only if** at least one instance accepts. Thus a factorization preserves the minimum **if and only if** this happens for at least one minimum old coloring.

### Proof

For any successful extension let $b_i$ count new vertices of color $i$. Since $\sum b_i=N$ and $\sum a_i=N-1$, some $b_i>a_i$. Pick $a_i+1$ of those vertices as $T$. An internal edge of label $i$ would give a monochromatic triple. For an edge to $T$ of label $j\ne i$, the outside color must belong to $\{i,j\}$. Intersecting these constraints gives exactly the restrictions in step 2, before considering edges labeled $i$. Those remaining constraints and every other edge are enforced in step 3. The actual extension is a satisfying assignment. Conversely a satisfying assignment passes every triple test and uses no new color. Restricting any coloring with the old minimum number of colors must use all of them on $X$, which proves the last assertion.

The test uses at most $\sum_i\binom N{a_i+1}$ instances, each with $O(N^2)$ clauses. The standard implication-graph test checks each instance in linear time in its size. A vertex and its negation in the same strongly connected component forbid a solution. Otherwise assign a literal true when its component comes later than its opposite in a topological order. An implication and its contrapositive then preclude any violation.

### A small example

Let the old triple have colors $1,1,2$. The new graph is $K_4$. An anchor of three points for color 1 contains a label-1 edge, since the two label-1 factors form a four-cycle. The other possibility is two points of color 2 on a label-1 edge. Each of their two label-2 partners must have color 1. Those partners are joined by the opposite label-1 edge, making a monochromatic triple. Hence two colors cannot survive. In contrast, the [2,047-point example](../steiner-2047/README.md) preserves the ten-color minimum of its old vector system.

## Exactly when every gap disappears

Let $S$ be the old feasible set and $E\subseteq S$ the counts for which at least one old coloring passes the test. Then the new feasible set is

$$S'=(S+1)\cup E.$$

Indeed every old coloring admits a common fresh color on $Y$. Two distinct fresh colors are impossible, since the edge joining their vertices carries an old label. These two observations are the inclusions in Theorem 1 of the source. The test determines precisely which other counts survive.

Consequently **all gaps disappear if and only if** for every missing integer $t$ strictly between $\min S$ and $\max S$, the value $t+1$ belongs to $E$. Necessity follows since $t+1$ is missing from the shifted set but lies between its endpoints. For sufficiency these are all the holes of the shifted interval. A surviving minimum merely adds its immediate predecessor. In particular a run of two missing counts cannot be repaired by one doubling. Isolated holes require testing only the color counts immediately above them.

## Independent check

Run `python3 -I -B verify.py`. [The checker](verify.py) compares implication reachability against direct color assignment on 133 labelings of round-robin factorizations, including 32 positive cases. These small tests allow arbitrary old label counts to exercise the extension step in isolation, without assuming they all arise on actual Steiner systems. A separate loop tests the interval criterion for 6,560 pairs $(S,E)$ on eight consecutive integers.
