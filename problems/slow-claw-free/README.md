# Slow coloring costs exactly the chromatic sum on claw-free graphs

**Theorem.** For every finite simple claw-free graph, Painter can guarantee a total bill at most $b$ precisely when the graph admits a proper coloring by positive integers of sum at most $b$. Consequently the slow-coloring value equals the chromatic sum.

This gives affirmative answers to [Mahoney and Rose, *Slow Coloring of Ferrers Rook Graphs*, Conjectures 3.10–3.12, p. 16](https://arxiv.org/pdf/2612.32287v1#page=16). The argument applies to every shape of rook board. In particular it handles the irregular shapes left after playing on a rectangle.

## From a coloring to a budget

In the [game](https://arxiv.org/pdf/2612.32287v1#page=1), Lister marks a nonempty set $M$ of the uncolored vertices and earns $|M|$. Painter colors an independent subset of $M$ with a fresh color. A nonempty response suffices. Passing would pay a positive amount to face the same position. The total score is minimized by Painter and maximized by Lister.

Lister can mark everything every turn. A vertex colored in round $i$ is then charged $i$ times. The resulting coloring is proper, so the bill is at least the minimum color sum $\Sigma(G)$. This is the lower bound in [Mahoney, Puleo and West, Theorem 2.2](https://arxiv.org/pdf/1507.06513v2#page=6).

For the upper bound, take any proper coloring. Regard its color classes as a schedule $C_1,\ldots,C_d$ of independent sets with cost

$$
F=\sum_{t=1}^d t\,|C_t|.
$$

Here the subscripts are prospective time slots. After Lister chooses $M$, we will move marked vertices one slot earlier at a time. Those that reach slot zero are colored immediately. The remaining slots will be a valid schedule for the next round.

## Why two slots suffice at each step

Begin with an empty set $P$ beyond the last slot. Process $t=d,d-1,\ldots,1$. At the start of a step, $P$ is a marked independent set that has reached slot $t$ from later slots, disjoint from the untouched class $C_t$. These two sets may conflict with each other.

Consider the graph induced by their union. It is bipartite. No vertex can have three neighbors across the bipartition, as those three independent neighbors and their common neighbor would induce a claw $K_{1,3}$. Every connected component is therefore an isolated vertex, a path or an even cycle. Its two sides differ in size by at most one.

In each component let $A$ denote the side in $C_t$ and $B$ the side in $P$. Take one side for the next earlier slot, as follows.

| Condition | Advance to $t-1$ | Leave at $t$ |
| --- | --- | --- |
| All of $A$ is marked and $\lvert A\rvert>\lvert B\rvert$ | $A$ | $B$ |
| Otherwise | $B$ | $A$ |

If some vertex of $A$ is unmarked, at most $|A|-1\le |B|$ of its vertices are marked. Thus in every case we advance **at least as many vertices as the number of marks in $A$**. They need not be the very same vertices. Components are disjoint and nonadjacent, so the two new slots are independent. The advancing union becomes the new $P$, and the other union is the finalized class $D_t$.

Each move of a vertex by one slot saves one unit. If $P_t$ is the set advanced at step $t$, the new schedule satisfies

$$
F-\sum_{t=1}^d t\,|D_t|
=\sum_{t=1}^d |P_t|
\ge\sum_{t=1}^d |M\cap C_t|=|M|.
$$

The set $P_1$ in slot zero is nonempty. The first processed class containing a mark advances something, and in subsequent steps the number advanced never decreases, since in each component we take at least $|B|$. Color $P_1$ now. The remaining schedule costs at most $F-|M|$. Repeating with that schedule pays for all later moves. Starting with a minimum-sum coloring proves the theorem.

### Example on two rows

Start with $(A1,B2)$, $(A2,B3)$ and $(A3,B1)$, costing $2+4+6=12$. Mark $A1,A2,A3,B2$.

| Slot processed | Advance | Leave |
| --- | --- | --- |
| 3 | A3 | B1 |
| 2 | A3 | A2, B3 |
| 1 | A3, B2 | A1 |

In slot 2 the two conflicts meet at A3. B3 is unmarked, so A3 continues. Painter colors A3 and B2. The remaining plan costs $1+4+3=8$, leaving exactly four units to pay for the marks.

## The three consequences

- **Conjecture 3.12.** A rook graph has one vertex per occupied cell, adjacent exactly along a common row or column. Every neighborhood is covered by two cliques, so it is claw-free. The theorem covers every Ferrers diagram and in fact every finite set of cells. It also applies to all line graphs by using the two endpoints of each edge.
- **Conjecture 3.10.** In an $m$ by $n$ rectangle with $m\le n$, each row requires $n$ distinct positive colors, giving the lower bound $mn(n+1)/2$. For $n>0$, index from zero. Put cell $(i,(i+t)\bmod n)$ in slot $t+1$ for $0\le i<m$ and $0\le t<n$. Each slot contains different columns, each row sees every column once, and the bound is attained. The empty case has cost zero.
- **Conjecture 3.11.** For any $m$-vertex graph $H$, the product $H\square K_n$ retains the row cliques. Its edges are a subset of those of the rook rectangle. Painter may follow the same strategy, while the row lower bound is unchanged. This works for every graph between the row cliques and the rook rectangle. No claw-free assumption on $H$ is needed.

The claw-free condition also gives a hereditary characterization. Equality holds on **every induced subgraph** precisely for claw-free graphs. On the claw itself the sum is five, by putting all leaves first. Lister can mark the center and two leaves for three points. Taking the center leaves three vertices and taking any subset of the marked leaves leaves at least an edge. Marking everything thereafter guarantees at least three more points.

## What the code checks

Run `lean -DwarningAsError=true Strategy.lean` with Lean 4.37.1 and `python3 -I -B verify.py` with Python 3.10 or later. No Mathlib or Python packages are required.

The Lean model uses duplicate-free lists for the live vertices. Permutation witnesses require each move and each schedule to account for the vertices exactly once. `Affordable` quantifies over all markings and permits a smaller budget after a legal reply. `Colorable` uses a list of independent slots, charging each vertex once per slot up to its own. A positive-integer coloring and such a schedule translate into each other by grouping equal colors, retaining any empty intervening slots.

- `SlowColor.exactBudget` proves the equivalence for symmetric claw-free adjacency at every budget, including the empty graph. The universal lower bound is `SlowColor.lister`.
- `SlowColor.board` proves it for any board. `SlowColor.fullRook` and `SlowColor.cartesian` give the two rectangle thresholds with the factor two cleared. The cell list has $mn$ distinct entries inside the box. An arbitrary numbering of the vertices of $H$ gives the first coordinates. The relation on natural numbers may be extended by false outside that numbering.
- The Lean proof of `split` uses a second argument. When a vertex of $P$ is adjacent to an unmarked vertex of $C_t$, reserve it for advancement and disable its neighbors in $C_t$. This sacrifices at most one mark, because one neighbor is already unmarked. Recurse on the smaller $P$. If no such conflict remains, advance the marked part of $C_t$ and leave all of $P$ with the unmarked part. This version can leave slot zero empty. In that case `painter` restarts with the strictly cheaper schedule on the same vertices, without playing a turn.
- Python instead uses the path and cycle rule above. It checks all 33,868 labeled simple graphs through six vertices, including the empty graph. It computes the game by minimax and the chromatic sum by independently enumerating set partitions, placing larger classes first. They agree on all 16,113 claw-free cases. It tests 38,654 individual markings on degree-sorted labelings and 72 seeded rectangle games. The converse using the claw is a written observation.

The three answers share one argument. This note does not establish priority.
