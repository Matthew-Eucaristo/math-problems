# Seven-vertex degree-monotone paths have limiting density 32/23

**Q381 · partial answer to [Ranđelović, Problem 15](https://arxiv.org/pdf/2612.26514v1#page=12).** A graph is saturated here if it has no path on seven distinct vertices with nondecreasing degrees, but has one after any missing edge is added. Recompute degrees after the insertion. Let $h(n,7)$ be the minimum number of edges of such a graph on $n$ vertices.

We propose
$$
 h(n,7)\ge\left\lfloor\frac{32n}{23}\right\rfloor\quad(n\ge7),\qquad
 h(23a,7)=32a\quad(a\ge1),\qquad
 \lim_{n\to\infty}\frac{h(n,7)}n=\frac{32}{23}.
$$
This settles the case $k=7$ of the limit question if the proof holds. The question for arbitrary fixed $k$ remains open here. The paper and [Davoodi, Theorem 1.1](https://arxiv.org/pdf/2612.23384v1#page=2) already determine the limits for five and six.

The construction has three degree-four hubs, twelve degree-three vertices in four paths, and eight degree-two vertices. The lower bound counts what extra edges are needed if we replace some of the three-vertex paths by cheaper configurations. The difficulty is a degree-three vertex with two single low neighbors. Inserting edges at those neighbors forces other parts of the graph to supply long paths.

## 1. A block attaining the bound

Write the following string around a 20-cycle, one character per vertex.

`ABA..ACA..BBC..BCC..`

Add three vertices $A,B,C$. Join each letter position to the corresponding new vertex. Each dot retains degree two. Each letter has degree three, each hub four. This gives $20+3$ vertices and $20+12$ edges. An increasing path can use at most two dots, three consecutive letters and one hub, for order at most six.

[verify.py](verify.py) checks that each of the 221 missing edges produces a seven-vertex path. It also tests all 23 choices of a vertex $v$ and finds an increasing six-vertex path ending at $v$ when only its degree label is raised by one. Use `python3 -IB verify.py --paths` to print the witnesses.

For a new edge joining different copies, take its endpoint of smaller original degree, either one in case of a tie. Use the six-vertex path ending there and append the other endpoint. This proves the assertion for disjoint copies.

For a general order $n\ge6$, write $n=23a+j$ with $6\le j\le28$. Add to $a$ blocks the join of a five-clique and an independent set on $j-5$ vertices. Inside the join an increasing path has order at most six. For $j=6$ it is a clique. For $j>6$ an increasing path can use at most one independent vertex before entering the clique. Joining two independent vertices raises both degrees to six, so both can precede the five clique vertices. Any cross edge from a block works by the same endpoint argument since all degrees in the join are at least five. This is [Davoodi's Lemma 5.1](https://arxiv.org/pdf/2612.23384v1#page=7) applied to the block above. The resulting count is
$$
 32a+5j-15=32n/23+O(1).
$$

## 2. The accounting identity

Use [Q380, Sections 2 and 3](../monotone-six/README.md) at $q=6$. Here are the consequences we need. The low vertices are a possible leaf, single degree-two vertices joining distinct high vertices, and adjacent pairs of degree-two vertices. Each endpoint of a pair touches one high vertex. A high vertex is **cubic** at degree three and **upper** at degree at least four. A local maximum has no strictly higher neighbor.

There is an upper vertex. Every cubic vertex has an upper neighbor. Its component among cubic vertices is a path, possibly just one vertex, or a cycle. If it touches a low pair, the component is a three-vertex path. Its two ends each own one pair endpoint. Call this a special path. These assertions use the finite cubic-component lemma in Q380, checked there by two different enumerations.

Write $m=n+s$ for the number of edges, $c$ for the number of cubic vertices, $h$ for the upper count and $K=\sum_{v\,\text{upper}}(d(v)-4)$. Write $a,b,c+z$ for the numbers of upper-upper, cubic-cubic and upper-cubic edges respectively, and $r$ for the number of special paths. Let $\ell$ indicate a leaf and $w$ a low pair returning to an upper vertex. They cannot both occur. Either event forces a unique local maximum among high vertices, incident to that leaf or pair. Every other low pair has cubic owners.

The identities of Q380 have no regular triangles here. They give
$$
 2s=c+2h+K-\ell,\qquad n=3s-K-a-z-b+r+2\ell+w .
$$
Let $u$ count incidences of upper vertices with single degree-two vertices. Counting at the upper vertices gives $4h+K=2a+c+z+u+\ell+2w$. Substitution yields
$$
 23m-32n=8K+7a+8z+9(b-r)-3c-u-17\ell-11w. \tag{1}
$$
We will bound the right hand side below by $-22$. The terms have a convenient interpretation. Each cubic vertex costs 3. A single costs 1 for each of its upper neighbors. The four positive terms in (1) pay these costs. We keep track of any shortfall explicitly.

## 3. Which singles remain to be paid for?

Call a cubic vertex **free** if it has exactly one upper neighbor and no cubic neighbor. Its other two neighbors are singles. Each of these two incidences is assigned half of its cost, $3/2$.

* A special path contributes $9(2-1)=9$, exactly paying its three cubic costs. It has no single neighbors.
* A cubic vertex isolated among the cubics with at least two upper neighbors has at least 8 from $8z$. This pays its cost of 3 and up to $3/2$ at the other end of its at most one single.
* Every other nontrivial cubic component of order $p$ contributes at least $9(p-1)-3p\ge3$ after paying its own vertices. It has at most two single incidences, since each vertex needs an upper neighbor. This pays up to $3/2$ for each other end.

When neither end has an outstanding cost, spend nothing. The remaining singles have just three possible types.

| High neighbors of the single | Cost |
|---|---:|
| Two free vertices | 3 |
| One free and one upper | $5/2$ |
| Two upper vertices | 2 |

For an upper vertex $v$, let $I_v$ be the longest increasing path order ending there, and $T_v$ the longest starting there. Paths starting there stay among upper vertices. Call $v$ active when $T_v\ge3$.

### How an insertion constrains these costs

**Two free neighbors.** Let a single $x$ have free neighbors $i,j$, with upper neighbors $A_i,A_j$ respectively. Insert an edge from $x$ to any upper local maximum $y$. Raising $y$ enables no old step and makes $y$ terminal. A path using the new edge ends too soon. Before entering $x$ through $i$, for example, only the other single at $i$ could precede $i$. The only new old-edge steps enter $x$ from $i$ or $j$. Hence a successful path must contain
$$
 i,\ x,\ j,\ A_j
$$
or its counterpart with $i,j$ exchanged. At most one vertex precedes $i$. At least three vertices are needed starting at $A_j$. This continuation worked before the insertion too.

So at least one of the two upper neighbors is active. If one is active and has a strictly higher neighbor, assign it all 3 units. Otherwise both must be active local maxima. Indeed, choosing the only active one as $y$ would destroy its continuation. Assign $3/2$ to each in this case. Each free vertex can therefore cause at most 6 units at an active upper neighbor with a higher neighbor, or 3 units at an active local maximum.

**Free and upper.** Suppose $x$ touches a free vertex $i$ and an upper vertex $v$. If there is a different upper local maximum $y$, join $x$ to $y$. The only possible long new route passes through $i,x,v$, with at most one predecessor. Consequently $T_v\ge4$. Assign $5/2$ to $v$, also when $v$ is the only upper local maximum.

**Two upper neighbors.** Such a single touches every upper local maximum. Otherwise joining it to a missing one enables no new old-edge step and the insertion fails. Fix a global maximum $Z$ and assign the 2 units there.

**Free neighbors of a nonmaximum.** If a free vertex $i$ touches an upper vertex $A$ other than a unique global maximum, join $i$ to a global maximum different from $A$. The only way to reach order seven is to enter $i$, now of degree four, from $A$. Both other old neighbors of $i$ are singles. Hence $d(A)=4$ and $I_A\ge5$. In particular if $A$ has a strictly higher neighbor, no increasing path of order three starting at $A$ can take a strict first step. Such a path would extend the five-vertex prefix by two new vertices, both of degree greater than four. A unique global maximum itself is never active.

## 4. Paying the upper-vertex costs

Each edge joining upper vertices supplies 7 units from (1). Assign the full value to the degree-four side when only one end has degree four. Split it equally on edges with both ends of degree at least five. Treat edges inside the degree-four graph together, component by component.

### Degrees at least five

At a vertex of degree $d\ge5$, let $t$ count its neighbors of degree at least five and $j$ its neighbors of degree four. Use $j/2$ units to help those degree-four neighbors, half each. No active vertex here can have a free neighbor by the preceding argument. All remaining assigned costs use single incidences.

Away from the chosen global maximum $Z$, when $t=0$ there can be no such cost, since a free-upper charge would require a continuation. For $t\ge1$ the bound
$$
 j/2+(5/2)(d-t-j)\le8(d-4)+(7/2)t
$$
holds already at $d=5,t=1,j=0$, and increasing any variable in its allowed range preserves it.

At $Z$ use the same upper estimate even when $t=0$, reserving $\ell+2w$ incidences for the leaf or returning pair. The shortfall is at most
$$
 \max\{0,(5/2)(d-\ell-2w)-8(d-4)\}.
$$
This is at most $9/2$ ordinarily, 2 with a leaf, and zero with a returning pair.

### Components on the degree-four vertices

First consider maximum degree four with at most two upper vertices. There is no active upper vertex, so the first type costs nothing. At most eight upper slots remain, costing at most $5/2$ apiece. If a leaf or a returning pair exists, there is only one upper vertex. Every outstanding single then joins this vertex to a free vertex. With $f$ free neighbors it can have at most $\min(3-f,2f)\le2$ such singles. The shortfall is at most 5 in that case.

In the remaining cases a degree-four vertex is never charged for a two-upper single. If the maximum degree is four, there are at least three local maxima, too many to touch one single. Otherwise all such charges go to $Z$ of larger degree. Also every degree-four vertex charged for a free-upper single needs $T_v\ge4$.

Take a connected component on $p$ degree-four vertices with $e$ internal edges and $B$ edges to larger degrees. Denote the internal degree of $v$ by $t_v$ and its number of larger neighbors by $B_v$. There are $4-t_v-B_v$ remaining slots. Each can cost at most 3 if $B_v=0$, at most 6 otherwise. Inactive vertices cost nothing.

For $p=1$ with $B=0$ there is no cost. With $B>0$, a free neighbor cannot cause a charge because any continuation has a strict first step. The remaining charges are at most $(5/2)(4-B)$. This is covered by $7B$ and the extra half per edge set aside above.

For $p\ge2$ we have $t_v\ge1$. An upper bound on the cost is
$$
 3(4p-2e-B)+3\sum_{v:B_v>0}(4-t_v-B_v).
$$
Since the sum is at most $2B$, subtracting this estimate from $7(e+B)$ leaves at least $13e-12p+4B$. This suffices whenever there is a cycle.

Suppose the component is a tree. A local maximum internal to this tree is deficient. A six-vertex increasing path ending there would approach through at most one branch of the degree-four tree. Once it reaches degree four it stays at degree four, so an unused neighbor could extend it. When the global maximum exceeds four, no such deficient local maximum is possible by insertion to that maximum. When the maximum is four, there can be at most one tree component with an internal vertex, since deficient local maxima are pairwise adjacent. In this last case $B=0$ and the possible shortfall is $13-p\le10$. Two-vertex trees with $B=0$ have no active vertices.

It remains to treat trees with $B>0$. All internal vertices have larger neighbors.

* If $B=1$, the tree is a star centered at the vertex with a larger neighbor, with $2\le p\le4$. Each leaf in the tree is a local maximum and ends a path of order six. This path must come through the center, since otherwise it could extend to the center. Thus the center ends a path of order five. It cannot start a three-vertex path with a strict first step, and a step to a leaf ends there. Only the leaves can cost anything, at most $9(p-1)\le7p$.
* If $B\ge2$, the previous bound on the amount left is $p-13+4B$. When $p\ge3$ it improves by at least 3 since an internal vertex has $t_v\ge2$ and $B_v>0$. This suffices except possibly at $p=B=2$.
* For $p=B=2$, sending both upward edges from one vertex leaves costs at most $6+9$. With one upward edge at each vertex, four slots at 6 would cost 24 against 21 available. But if all four slots meet free vertices, paths ending at either degree-four vertex have order at most four, contradicting $I_v\ge5$. At least one slot costs at most $5/2$, saving enough.

### Total shortfall

If the maximum degree is at least five, the degree-four components are covered in full. Including $17\ell+11w$ from (1), the shortfall is at most $\max(9/2,2+17,11)=19$. At maximum degree four, the small cases cost at most $\max(20,5+17)=22$ including those terms. With at least three upper vertices there is at most the single shortfall of 10.

Hence $23m-32n\ge-22$. Integrality gives the asserted floor. The block now proves equality at every multiple of 23, and the bounded remainder construction gives the limit.

## 5. Consequence and verification

[Problem 4 of Caro, Lauri and Zarb](https://arxiv.org/pdf/1409.5213v1#page=11) asks about eventual monotonicity in path order. For the step from six to seven, [Q380](../monotone-six/README.md) gives $h(n,6)\le(5n+13)/4$ for $n\ge8$. The lower bound here gives $h(n,6)\le h(n,7)$ for $n\ge30$ directly, and the residue table gives the same comparison for $20\le n<30$. This comparison is a consequence of the two results.

The subcubic lemma used in Section 2 has a separate replay in [Q380](../monotone-six/README.md). Run that note's Python or C++ program as well as `python3 -IB verify.py` here. The latter checks the block, endpoint property and sample arithmetic including every small exceptional case of the budget comparisons. The general inequalities are proved above.

An independent [reachable-set program](independent.py) builds the block by a separate edge list. Run `python3 -IB independent.py`. It tests 19,316 missing edges over the block, two copies, every padding graph and its union with one block. Both Python programs use only the standard library. These are exact checks supporting a proposed proof, without a claim of formal verification or priority.
