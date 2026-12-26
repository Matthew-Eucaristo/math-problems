# How many colors make the recoloring diameter stable?

Let $G$ be a simple graph on $n\ge1$ vertices with maximum matching size $\nu$. A move changes one vertex of a proper coloring and keeps it proper. Colors have names, and a palette of size $k$ may include unused colors. Write $L=n+\nu$. The stability threshold $k(G)$ is the first palette size from which the diameter always equals $L$. An empty or disconnected recoloring graph does not qualify.

[Cames van Batenburg, Section 6](https://arxiv.org/pdf/2612.41364v1#page=7) asks about individual graphs. Here is an exact, exponential method, with a sharp bound in terms of order and a formula for all pairwise distances when $k>n$.

- Every **noncomplete** graph has $k(G)\le n$. Stars on at least three vertices attain equality.
- For the complete graph, $k(G)=n+1$.
- A single calculation on partitions of two copies of the vertex set determines $k(G)$ exactly. For instance, the four-vertex path has threshold three and the four-vertex star has threshold four.

The [source theorem](https://arxiv.org/pdf/2612.41364v1#page=1) gives the sharp degree bound $\max(\Delta+2,2\Delta-1)$ for positive maximum degree. One can take the smaller of the two bounds. The present method does not determine the optimum over all planar graphs of bounded maximum degree.

## First compute distances with a spare color

For proper colorings $\alpha,\beta$ let $U$ be the vertices that change. On $U$ draw $u\to v$ if $uv$ is an edge and $\beta(u)=\alpha(v)$. This is the [color-shift digraph of Cambie, Cames van Batenburg and Cranston, Definition 4](https://arxiv.org/pdf/2204.07928v3#page=4), with unchanged vertices omitted. Let $f(D)$ be the least number of vertices meeting every directed cycle of this digraph $D$, including cycles of length two.

**Distance formula.** For $k\ge n+1$,
$$\operatorname{dist}(\alpha,\beta)=|U|+f(D).$$

The vertices changed just once cannot contain a directed cycle. Along every arc between such vertices the head has to move before the tail. Thus the vertices of $U$ changed at least twice meet all cycles. This proves the lower bound for every palette size.

For the reverse bound process the strongly connected components of $D$ in reverse topological order. When processing one component $C$, any external neighbor blocking a final color has already moved. An external neighbor that already moved cannot block the initial color of an unprocessed vertex, by the same arc order. Unchanged neighbors cause neither type of conflict by properness. A singleton can move directly.

Suppose $t=|C|>1$. Every vertex has both an incoming and an outgoing arc in $C$, so the initial and final color sets in $C$ coincide. Let their size be $r$. Draw one directed edge $\alpha(v)\to\beta(v)$ on these $r$ colors for each $v\in C$. Consecutive vertices along an arc of $D[C]$ give consecutive edges in the color graph. Its underlying graph is therefore connected. Keep the $r-1$ edges of a spanning tree. The corresponding vertices cannot contain a directed cycle, since such a cycle would give a closed trail of distinct tree edges. Hence
$$f(D[C])\le t-r+1.$$

Outside $C$ at most $n-t$ colors are in use. Thus at least $k-(n-t)-r\ge t-r+1$ colors are absent both outside and from the two color sets in $C$. Give distinct such temporary colors to a minimum set meeting the cycles. Move the remaining vertices to their goals in reverse topological order, then move the temporary vertices to their goals. All moves are legal. Cycles lie in single components, so the costs add to the formula.

**Why this is at most $L$.** We show $f(D)\le\nu$ directly. Pick a color $c$ appearing on $U$, and take $S$ to consist of the vertices there with initial or final color $c$. The two classes are independent and disjoint. By König's theorem a vertex cover $W$ of $G[S]$ of size $\nu(G[S])$ exists. Once $W$ is removed, every remaining vertex of $S$ has no incoming arcs or no outgoing arcs, since all its possible blockers in one direction were in $S$. Recurse on $U\setminus S$. The matchings used in the disjoint parts form a matching in $G$.

## Why exactly n colors suffice on every noncomplete graph

We prove the upper bound $L$ by induction on $n$. If we make the two endpoints agree on a nonempty set $S$ in at most $|S|+\nu(G[S])$ moves in total, freeze $S$ and exclude its final colors everywhere else. In each application below the two remaining colorings use none of the excluded colors. We either have more colors than remaining vertices, or the remaining graph is noncomplete with equally many colors. Apply the preceding formula or induction. Reversing moves made from the second endpoint gives the required walk, since
$$\nu(G[S])+\nu(G-S)\le\nu(G).$$
If no vertices remain, no further steps are needed.

### Different sets of colors

After exchanging endpoints if needed, some color $c$ occurs only in $\alpha$. Put $S=\alpha^{-1}(c)$. In $\beta$ give all of $S$ color $c$, possible since $S$ is independent. Freezing it succeeds if $|S|\ge2$ or $G-S$ is noncomplete.

The exceptional case has $S=\{x\}$ and the other $n-1$ vertices form a clique. Here $\alpha$ is injective. The clique uses exactly the same $n-1$ colors in both colorings. In $\beta$, vertex $x$ shares its color with a nonneighbor $y$ of the clique.

The changes on the clique are a permutation of its colors. If $y$ is fixed, give $x$ its final color immediately. Its old color is now free. Otherwise give $y$ the initial color of $x$, legal since $xy$ is missing. This frees the old color of $y$. Use the free color to rotate every other nontrivial cycle, spending one extra move per cycle. Then finish the cycle containing $y$ by following predecessors into the vacated color, ending at $y$. Finally give $x$ its target if still needed. Each nontrivial cycle pays for one extra move by a disjoint clique edge.

### The same set with repeated colors

Let the common set have size $r<n$. Pick a color $c$ appearing at least twice initially. Write $A=\alpha^{-1}(c)$, $B=\beta^{-1}(c)$, $S=A\cup B$. The intersection consists of isolated vertices of $G[S]$, with the rest bipartite. Take a minimum vertex cover $W$ of size $w=\nu(G[S])$.

We can properly color $W$ with at most $\min(2,w)$ colors absent at both endpoints. If $n-r\ge2$ this follows from bipartiteness. If $n-r=1$ each color occurs at most twice on each side. When $w=2$, both sides must have size two and be disjoint, so take the independent cover $A$. The cases $w\le1$ need at most one fresh color.

Use that coloring on $W$ at both endpoints. Then give all of $S\setminus W$ color $c$. The latter vertices form an independent set, and each already has color $c$ on at least one side. The cost is at most $2w+|S|-w$. We exclude at most $1+\min(2,w)$ colors, strictly fewer than $|S|$. Indeed when $|S|=2$ the set is independent, when $|S|=3$ we have $w\le1$, and larger sets lose at most three colors. There is a spare color for the remaining graph.

### Both endpoints use all n colors

Both are bijections. Write the permutation in cycles so that each vertex wants the initial color of its successor. With a free color a cycle of length $s\ge2$ costs $s+1$ moves. Park its first vertex in the free color, move its predecessors in reverse cyclic order into their goals and finish the first vertex. The free color is restored.

If any nontrivial cycle has a consecutive nonedge, move the tail of that nonedge directly to its successor's color. This opens a free color. Use it for all cycles whose consecutive pairs are edges, then finish the opened cycle by following predecessors. Any further cycle with a consecutive nonedge can be resolved directly in the same way. Each extra move is paid for by an edge of a separate cycle.

Otherwise every nontrivial cycle has all its consecutive edges. Take any missing edge $xy$. In the next cases, whenever a color first becomes free, use it to process all nontrivial cycles disjoint from $x,y$ before continuing.

1. **Both fixed.** Temporarily give $x$ the color of $y$, then restore it. The two moves fit within the two unused vertex allowances.
2. **Different cycles, at least one moving.** For each of their nontrivial cycles in turn, park its distinguished vertex in the *current* color of the other nonneighbor. Rotate its predecessors and finish that vertex. Sharing is legal throughout because the other vertex stays still during this rotation. Each cycle uses one extra move.
3. **The same nontrivial cycle.** Park $x$ in the color of $y$. Follow predecessors of $x$ until $y$ has received its final color. Now park $x$ in the **new** color of $y$, releasing the old color of $y$. Continue through the remaining predecessors and finish $x$. This costs two extra moves. Since $x,y$ are not consecutive, the cycle has length at least four and contains two disjoint edges.

These matching charges concern disjoint cycles. This proves the upper bound in every case, including order two.

## Lower bounds and sharpness

For $k\ge n$ start with distinct colors and swap colors across a maximum matching. Make every unmatched vertex change too. With two or more unmatched vertices, derange their colors. If there is just one unmatched vertex and $k>n$, use a fresh color. If $k=n$ and the graph is noncomplete, arrange that the unmatched vertex is nonuniversal. Indeed if the unmatched vertex is universal, take a matched nonuniversal vertex and replace its matching edge by joining its partner to the universal vertex. The newly unmatched vertex can take the final color of a nonneighbor. The endpoints are proper and each matched pair forces an extra move. This proves the lower bound $L$. Complete graphs at $k=n$ have no legal moves, giving their stated threshold, including the single vertex.

For a star with $p=n-1\ge2$ leaves use $p$ colors. The center changes from 1 to 2. The leaves start with every color from 2 through $p$, using 2 twice, and all want 1. If the center moves only once, both leaves starting at 2 must move twice or more. If it moves at least twice, a leaf must move before the center can make its first move, and that leaf cannot yet take 1. Either way $n+1$ moves do not suffice. This gives the sharp noncomplete example, also noted in the source.

## An exact algorithm for an individual graph

It remains to test palette sizes at most $n$. Define a state by a partition of two copies of $V(G)$ into at most $n$ blocks. Each block is a color class across the initial and target copies together. Require each copy to be proper. Simultaneous color renaming loses no information. Let $r(P)$ be the block count.

For each state $P$ compute the minimum palette size $h_j(P)$ allowing a walk of length **at most** $j$. Use $n+1$ as a sentinel for anything exceeding $n$, including impossibility. Initialize $h_0(P)=r(P)$ if the copies agree pointwise and the sentinel otherwise. A move shifts a vertex in the first copy to an existing different block or to a fresh block, respecting properness. Delete empty blocks. Let $b$ be $r(P)$ for an existing block and $r(P)+1$ for a fresh one. The latter applies even if the old block disappears, since the colors before and after the move must differ. Discard moves with $b>n$. Then
$$h_{j+1}(P)=\min\left(h_j(P),\ \min_{P\to Q}\max(b,h_j(Q))\right).$$
Necessity follows from the first step. For sufficiency rename the suffix colors so that its start and target agree with the joint partition after the first move. This prescribed injection on used colors extends inside any palette of the indicated size. A color that vanished can be reused.

For each $k\le n$ retain states with $r(P)\le k$. Diameter $L$ means that this set is nonempty, all retained states satisfy $h_L(P)\le k$ and at least one has $h_{L-1}(P)>k$. The answer is one plus the largest failing $k$, or one if none fail. This checks for diameters that are too small as well as too large. It assumes no monotonicity of exact equality. There are at most $B_{2n}$ states, a Bell number, each with at most $n^2$ choices per round. This is an exact finite algorithm intended for small graphs.

## Reproduction

Run `python3 -I -B verify.py`. To compute a single example, run `from verify import threshold` in Python in this folder and evaluate `threshold(4, [(0,1), (1,2), (2,3)])`. Vertices are zero-based and each edge is supplied once.

[The code](verify.py) compares both diameter tests with full labeled breadth-first search up to color symmetry of the start, on every graph up to isomorphism through four vertices for palettes 1 through $n+1$. It also tests every five-vertex graph up to isomorphism at five and six colors. In total this covers 147 graph and palette cases and checks 1,977,363 ordered distances at $n+1$ colors. An explicit implementation of the bijection case checks 50,300 permutation tours, including all permutations on six through eight vertices with one edge missing. The proofs are written, with no formal verification or claim of computational efficiency.
