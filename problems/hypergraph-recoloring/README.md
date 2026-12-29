# How many moves does a hypergraph need once colors are plentiful?

A move changes one vertex. An edge may use two or more colors, but it can never be all one color. Which pairs of legal colorings are furthest apart, and when does adding another color cease to affect this maximum?

This is [Question 18 of Wouter Cames van Batenburg](https://arxiv.org/pdf/2611.17022v1#page=12). We use the conventions of §7. The hypergraph $H$ has $n$ vertices, every edge has size at least two and a palette of $k$ named colors may have unused colors. An empty or disconnected recoloring graph fails the finite diameter test. For $n=0$ there is one coloring for every $k\ge0$, giving diameter and threshold zero. Assume $n>0$ below.

**Result.** There is a finite optimization on the two endpoint colorings that gives the stable diameter $D(H)$, and a second calculation on partitions that gives the exact threshold $k(H)$. We obtain
$$n\le D(H)\le\lfloor 3n/2\rfloor,\qquad k(H)\le n+1.$$
The threshold equals $n+1$ exactly when **every pair of vertices is itself an edge**. For the remaining hypergraphs the bound $n$ is sharp. The upper bound on the diameter is sharp even with all edges of any one prescribed size. Complete uniform hypergraphs have a closed formula for both parameters below.

The methods are exponential. They extend the [graph distance and threshold arguments](../recoloring-threshold/README.md), which used color shifts and cycle rotations. The graph case has stable diameter $n$ plus the matching number, as recalled in the source. With larger edges, even a vertex whose color is the same at both ends can be essential to a shortest route.

## An eight-move example

There are two rows of three vertices, A and B, and two more vertices called anchors. Each of the 18 triples formed by one vertex from each row and either anchor is an edge.

| Stage | A | B | Anchors |
| --- | --- | --- | --- |
| Start | 000 | 111 | 01 |
| Move one anchor | 000 | 111 | 21 |
| Move B one at a time | 000 | 000 | 21 |
| Move A one at a time | 111 | 000 | 21 |
| Restore the anchor | 111 | 000 | 01 |

If the anchors stay put, a vertex in A and a vertex in B cannot both go directly to their goals. Whichever moves first would make a single-color triple with one anchor. So at least one whole row must move twice, costing at least nine moves in all. Moving an anchor costs two extra steps, and the table achieves eight. This explains the different prices in the optimization.

## Price the vertices set aside

For proper endpoints $\alpha,\beta$, let $d$ be their Hamming distance. Call the $d$ vertices where they differ moving, the others stationary. Set aside a subset $T$, paying one for each moving vertex in it and two for each stationary one. Delete $T$ **and every edge meeting it**. On the remaining vertices try to switch each moving vertex directly to its goal exactly once, in some legal order. Let $\tau$ be the least cost permitting such an order.

For every $k\ge n+1$ the distance is exactly
$$d+\tau.$$
For the lower bound, take any walk and let $T$ contain the moving vertices changed more than once and all stationary vertices touched. The remaining walk projects to a legal direct order. A touched stationary vertex must move at least twice. This proves the lower bound at every palette size.

For the construction, draw an arc $\alpha(v)\to\beta(v)$ for each moving vertex on the set of colors. Keep parallel arcs. Partition the colors into strongly connected components, including isolated colors. For each component $C$ take the vertices with **both** colors in $C$ and only edges contained in this set. Let $p$ count its colors, $e$ its internal arcs, $s$ its stationary vertices, and $\tau_C$ its local optimum. Restricting any global solution gives $\tau\ge\sum_C\tau_C$.

Two bounds explain how to find enough temporary colors.
$$\tau_C\le \min(\lfloor e/2\rfloor,e-p+1).$$
Indeed, if the remaining arcs are acyclic, move them in order from sinks toward sources. When an arc arrives at a color, all its departures are complete, so that color class stays inside its final class during arrivals. Only the enlarged class could produce a new monochromatic edge. Deleting the backward arcs of a total order or its reverse costs at most $\lfloor e/2\rfloor$ for the better choice. Keeping just a spanning tree of the underlying connected multigraph proves the other bound. A singleton component has $e=0$.

Process the components from sinks to sources in their acyclic quotient.

1. Move arcs leaving $C$ for previously finished components straight to their goals. Each destination class is a subset of its target class. Incoming arcs from other components are still at their sources. No outside vertex now uses a color in $C$.
2. At most $n-e-s$ colors are used outside. At least $k-(n-e-s)-p\ge e+s+1-p$ unused colors lie outside $C$. Give distinct such colors to the vertices of an optimal local $T$. Their number is at most $\tau_C$.
3. Use the local direct order. No edge meeting a temporarily colored vertex can be monochromatic, and no outside vertex shares a current component color. Finally restore each temporary vertex to its target. Every receiving class is now a subset of the final class.

This uses exactly $d+\sum_C\tau_C$ moves. Both inequalities are therefore equalities, and the construction gives a shortest walk.

## Maximize on just n plus one colors

Compute $D$ by maximizing $d+\tau$ over proper endpoint pairs on $n+1$ colors. To see why this works at every larger palette, take a pair there. Keep just the internal vertices of components with $\tau_C>0$ and give those components disjoint sets of color names. Each uses $p\le e$ colors. Give the remaining $m$ vertices distinct private colors and cyclically permute them in the target. For $m=1$ use a fresh target color, and for $m=0$ do nothing.

The endpoints remain proper. All discarded vertices now contribute a move, and the retained components still enforce their local prices by restriction. This pair uses at most $n+1$ colors and does at least as well. The distance formula also preserves every old witness in larger palettes. This proves stability. Taking all vertices private gives $D\ge n$, and the half-arc bound gives $D\le\lfloor 3n/2\rfloor$.

## When n colors already suffice

Write $G$ for the simple graph consisting of the two-element edges of $H$, and $\nu$ for its matching number. If $G$ is complete, at $n$ colors every coloring is frozen. For $n=1$ the diameter there is zero, still below $D$. Suppose henceforth $G$ is incomplete.

**Lower bound at n colors.** First, $n+\nu$ moves can be forced. Start injectively, swap the colors of a maximum matching and derange the unmatched vertices when there are at least two. If just one is left, arrange that it has a nonneighbor. If it was universal, replace the matching edge of a nonuniversal vertex by joining that vertex's partner to the universal vertex. Give the newly unmatched vertex the final color of a nonneighbor. At most one pair shares a color, and it is a nonedge. All vertices change and each matched pair forces one extra move.

Compress a maximizing pair as above. If it still uses $n+1$ colors, then $m=1$, and every retained component has $s=0$ and $p=e$. Such a strongly connected component is a directed simple cycle, with price at most one. A positive price requires a two-element edge among its vertices. Indeed, with no such edge, move one arc directly and follow its predecessors into the freed colors. At most two vertices ever share a color. Each retained component therefore provides a disjoint edge of $G$, and $D\le n+\nu$. The preceding witness suffices in this case too.

**Upper bound at n colors.** We use induction on order. The rotations in the [graph proof](../recoloring-threshold/README.md) will be used only with color classes of size at most two, where all larger edges are automatically safe.

*Different sets of used colors.* Exchange endpoints if needed so color $c$ occurs only in $\alpha$, on a set $S$. Give $S$ color $c$ in $\beta$ in $|S|$ steps, and freeze it. Outside $S$ neither coloring now uses $c$. With $H-S$ denoting deletion of vertices and incident edges, we have
$$D(H)\ge D(H-S)+|S|$$
by extending a maximizing pair using fresh private colors, different at the two ends. The spare-color formula applies to $H-S$ if $|S|\ge2$. For a singleton apply induction unless the rest forms a clique in $G$. Walks outside extend safely and the preliminary moves can be reversed.

In the exception $S=\{x\}$, the clique uses the same $n-1$ colors in both endpoints. Vertex $x$ ends sharing the color of a nonneighbor $y$ in the clique. If $y$ stays fixed, give $x$ its goal immediately. Otherwise park $y$ in the initial color of $x$. Either way a color is now free. Rotate each other nontrivial permutation cycle of the clique using that color. If $y$ moved, finish its cycle by following predecessors into the vacancy, finish $y$, then give $x$ its goal. At most $x,y$ share a color. Each nontrivial cycle costs one extra move, covered by a separate clique edge. Thus $n+\nu\le D$ steps suffice.

*Same used colors, with repetitions.* Repeat the component construction. There is always an unused color outside the common support between components. So one temporary color is available even when $e=p$. For a nonsingleton with $e>p$ there are at least $e+s-p$ spare colors outside the component. A shortage can only occur when $s=0$ and a minimum set has size and price $e-p+1$. Choose two arcs with a common source. Removing both leaves the underlying graph connected, since every other color still has a path to that source ending at its first visit. Keep a spanning tree in the remainder. Its complement is an optimal set containing both chosen arcs. Give these two the same temporary color and the rest distinct temporary colors. The two shared their initial color, so they do not form an edge. This saves the one missing color.

*Both endpoints bijective.* Write cycles so each vertex wants its successor's initial color. With a free color, park one vertex, follow its predecessors into the vacancy and finish the parked vertex. A nontrivial cycle costs its length plus one. If any cycle has a consecutive nonedge, move its tail directly onto its successor's color. This opens a vacancy. Process the cycles whose consecutive pairs are all edges using that vacancy, then finish the opened cycle by following predecessors. All other cycles with a consecutive nonedge can be handled directly in the same way. Each extra move uses a separate matching edge.

Otherwise pick a nonedge $xy$. At the first vacancy process all moving cycles disjoint from $x,y$ as above.

- If both are fixed, give $x$ the color of $y$ and later restore it. Two unused vertex allowances pay for this.
- If they belong to different cycles, handle each of their nontrivial cycles in turn. Park its distinguished vertex in the current color of the other, rotate and finish. The other stays still throughout this rotation.
- In a common nontrivial cycle, park $x$ in the color of $y$. Rotate predecessors until $y$ takes its goal. Move $x$ to the new color of $y$, freeing the old one, and continue until $x$ can finish. This cycle costs two extra moves. Its length is at least four since $x,y$ are nonconsecutive, so two disjoint edges pay for them.

These walks never make a triple. All shared pairs are nonedges. The cost is at most $n+\nu$, proving the upper bound and completing induction. Stars of order at least three attain threshold $n$ by the [star witness](../recoloring-threshold/README.md).

## Compute the exact first palette

The [implementation](verify.py) enumerates partitions of two copies of the vertex set into color classes, proper on each copy. Simultaneous renaming suffices. For the maximum above allow up to $n+1$ blocks. For smaller palettes use the following dynamic program, as in the graph proof.

For a state $P$ with $r(P)\le n$ blocks, let $h_j(P)$ be the minimum palette of size at most $n$ allowing at most $j$ steps, or infinity if impossible. Initially take $r(P)$ if the two copies agree and infinity otherwise. Shift one vertex of the first copy to a different existing block or a fresh block, maintaining properness. Remove empty blocks to form $Q$. The move needs $b=r(P)$ colors or, for a fresh block, $r(P)+1$ even if an old block disappears. Drop moves with $b>n$. Then
$$h_{j+1}(P)=\min\left(h_j(P),\min_{P\to Q}\max(b,h_j(Q))\right).$$
A suffix walk can be renamed to agree with both copies of $Q$ in any palette of the indicated size. Conversely any first step has this cost.

For each $1\le k\le n$ take states with $r(P)\le k$. The diameter equals $D$ exactly if these exist, all have $h_D(P)\le k$ and some have $h_{D-1}(P)>k$. Return one plus the largest failing $k$, including zero among failures. This test detects diameters on either side of $D$ and requires no monotonicity assumption.

## Complete uniform hypergraphs

Take all $r$-subsets as edges, $r\ge2$. A color has capacity $b=r-1$. Write $n=2bt+s$ with $0\le s<2b$. Then
$$D=n+t,\qquad k(H)=2t+1+\mathbf 1_{\{s>0\}}.$$

To see this, assume $kb>n$. In the arc graph on colors, count the weak components containing an arc and having **every** color initially full. Call this count $c$. Such a component is also full at the end, since no token enters or leaves. It needs an extra move because no direct move can start. In fact the distance is $d+c$.

In a full component the arcs balance, so take an Euler circuit. Move the token of its first arc temporarily to a free slot outside. Perform the remaining arcs in reverse order, each using the vacancy left by the preceding move, then finish the first token. The outside slot is returned.

For a nonfull component add a dummy node. For each color add as many arcs from that color to the dummy as it has empty slots initially, and as many from the dummy to that color as it has empty slots finally. Outdegree and indegree now agree by conservation of tokens. Cut an Euler circuit at the dummy. Each resulting trail of real arcs ends at a reserved initial vacancy. Process its arcs backwards, transferring the vacancy to the start. A zero-length trail uses no move. All required initial vacancies can be reserved separately, and tokens still to be moved remain at their original sources. This proves the formula.

Each counted full component containing a stationary vertex can charge its extra move to that vertex. Each other counted component has at least $2b$ moving vertices. Hence the distance is at most $n+t$. Swap $t$ separate pairs of full colors to attain it. For $s>0$, distribute the remaining vertices over two new colors within capacity and interchange those two colors. This works at the displayed threshold and above.

One palette smaller, if $s=0$ or $s\ge b$ the capacity is at most $n$, giving frozen colorings or no coloring. For $0<s<b$ we have $2t+1$ colors and $c\le t$. Equality in $d+c\le n+t$ would require every vertex to move and $t$ full components, each using two colors. The remaining $s$ vertices cannot change within the single color left. This proves minimality, also for $t=0$.

## Sharp diameter at any edge size

Take two sides of size $m\ge2r-3$ and all $r$-subsets meeting both sides. Swap the two side colors. Suppose a direct order after deletion retains $x,y$ vertices in the two sides. If either count vanishes, at most $m$ remain. Otherwise suppose the second side moves first and let $u>0$ of it have moved just before the first move on the first side. We have $x+u\le r-1$ because this mixed class would otherwise contain an edge. We also need $y-u\le r-2$ to allow the first move on the first side. Thus $x+y\le2r-3\le m$. At least $m$ extra moves are forced and the general upper bound gives $D=3m$. This works without any two-element edge for $r\ge3$.

## Reproduction and scope

Run `python3 -IB verify.py` and `python3 -IB independent.py` in this folder. For instance `parameters(4, [(0, 1), (0, 2, 3)])` returns `(5, 3)`. The function `walk(a, b, edges, k)` returns every coloring on an optimal path when $k>n$.

The [independent search](independent.py) constructs labeled recoloring graphs, then uses breadth-first search with start color symmetry. Through four vertices it covers 126 labeled edge families after deleting redundant supersets, 614 family and palette cases, and 173,749 shortest walks up to simultaneous color renaming at $n+1$. It also checks 29 boundary cases of the uniform formula. These are finite tests of the written arguments. No formal verification or priority claim is intended.
