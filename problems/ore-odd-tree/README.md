# Moving two branches to prescribe the odd vertices

**Proposed answer to [Wang and Wu, Question 4.2](https://arxiv.org/pdf/2612.41223v1#page=12). Yes.** Let $G$ be a finite simple undirected graph on $n\ge2$ vertices. Suppose every nonedge $xy$ between distinct vertices satisfies

$$d_G(x)+d_G(y)\ge n+1.$$

For every nonempty even-sized $S\subseteq V(G)$ there is a spanning tree with degrees $1$ or $3$ on $S$ and degree $2$ everywhere else.

Here is the useful move. A leaf that sees an omitted vertex would be a good place to grow the tree. If all attempts to grow there fail, find a degree-three vertex that sees no omitted vertex. Move both its child subtrees to the leaf. The two vertices exchange their degrees, so the prescription still holds. The number of leaves seeing an omitted vertex goes down by one. The counting argument below finds a place to make this move.

## What the proof uses

Call a tree **admissible** if it contains at least two vertices, covers $W=V(G)\setminus S$, and satisfies the required degrees at every vertex it contains. We use [Wang and Wu, Proposition 2.4, pp. 5–7](https://arxiv.org/pdf/2612.41223v1#page=5) for the starting tree. Their [Theorem 1.2](https://arxiv.org/pdf/2612.41223v1#page=2) additionally assumes the degree sum on all pairs in $S$. The starting construction only needs it on nonedges, as detailed below. For $n=2$ the hypothesis forces an edge and the result is immediate.

The extension argument needs even less. **Given any admissible tree, it suffices to impose the degree sum on nonadjacent pairs inside $S$.** In particular, this weaker condition suffices if there is a path with two distinct ends in $S$ and internal vertex set exactly $W$.

We use the rooted insertion from [Lemma 2.1](https://arxiv.org/pdf/2612.41223v1#page=3) and the counts underlying [Lemma 3.1 and (7)](https://arxiv.org/pdf/2612.41223v1#page=8). The two-child transfer below bypasses the adjacent-pair estimate (9). For context, [Zheng and Wu, p. 17](https://arxiv.org/pdf/2503.17676v1#page=17) already report a result of Liu and Wu on an all-odd spanning tree for even order. Here we require a subcubic tree and allow arbitrary prescribed $S$.

## 1. Try to add two leaves

Write $R=V(G)\setminus V(T)$ and $r=|R|$. Since every tree has an even number of odd-degree vertices and $|S|$ is even, $r$ is even. Assume $r\ge2$. Define $d_X(v)=|N_G(v)\cap X|$ for any vertex set $X$. For an omitted vertex $y$ put

$$B_y=N_G(y)\cap V(T),\qquad b_y=\sum_{v\in B_y}(2-d_T(v)).$$

With $L$ the leaves and $C$ the degree-three vertices, $b_y=d_L(y)-d_C(y)$.

To add $y$ and increase the old degree of $a\in S\cap V(T)$ by one, use $ay$ if present. Otherwise root the tree at $a$. If some $v\in B_y$ has a child $w$ adjacent to $a$, replace $vw$ by $aw$ and add $vy$. The detached subtree at $w$ rejoins the root. Only $a$ gains degree among the old vertices.

If this fails, $ay$ is a nonedge. The children of all vertices of $B_y$ are distinct, all miss $a$, and there are

$$|D_y|=\sum_{v\in B_y}(d_T(v)-1)=d_G(y)-d_R(y)-b_y$$

of them. They and the vertices of $T$ adjacent to $a$ in $G$ occupy disjoint places among the $n-r-1$ non-root vertices. Thus

$$d_R(a)+d_R(y)+b_y\ge r+2. \qquad (1)$$

Here we used the degree sum **only on the nonedge $ay$**. The calculation also holds at an intermediate tree with a leaf already inserted, using its current omitted set and degrees.

Call a leaf linked if it has an omitted neighbor. Try the following extensions.

* If a leaf sees two omitted vertices, attach both there.
* If no leaf is linked, pick any leaf and add any two distinct omitted vertices successively there by the insertion rule. For the first, the left side of (1) is at most $r-1$ because $b_y\le0$. For the second, the root still has no omitted neighbor, and only the new leaf can contribute positively. With $r'=r-1$ the left side is at most $(r'-1)+1$. Both insertions succeed.
* Otherwise each linked leaf $a$ sees exactly one omitted vertex $z$. Try inserting any $y\in R\setminus\{z\}$ at $a$ first, then attach $z$ directly. Try every such choice.

Suppose all attempts fail. Every $y\in R$ must have a leaf neighbor. Indeed, if one has none, choose any linked leaf $a$. Its neighbor $z$ differs from $y$, and the left side of (1) is at most $1+(r-1)+0$. Now each $y$ can be tested at a leaf linked to a different omitted vertex. Hence

$$b_y\ge r+1-d_R(y)\ge 2\qquad(y\in R). \qquad (2)$$

## 2. Count two kinds of unavailable vertices

Let $C_0$ consist of vertices in $C$ with no neighbor in $R$. Since $|L|=|C|+2$ and each leaf meets at most one vertex of $R$,

$$\sum_{x\in R} b_x
\le |L|-(|C|-|C_0|)=|C_0|+2.$$

Fix any linked leaf $a$, its omitted neighbor $z$, and any $y\in R\setminus\{z\}$. By (2) we have $|C_0|\ge b_y+b_z-2\ge b_y$.

Root at $a$ again. The root has exactly $d_G(a)-1$ neighbors in the tree's vertex set. The number of non-root vertices it misses **outside** $D_y$ is

$$
\begin{aligned}
 n-r-d_G(a)-|D_y|
 &=n-r-d_G(a)-d_G(y)+d_R(y)+b_y\\
 &\le b_y+d_R(y)-r-1\\
 &\le b_y-2 .
\end{aligned}
$$

For each $c\in C_0$, take its two children. These pairs are disjoint. Every one of their vertices lies outside $D_y$ since it has a unique parent and $c\notin B_y$. If every pair had a member missing $a$, there would be at least $|C_0|\ge b_y$ misses outside $D_y$. This contradicts the bound $b_y-2$. In fact at least two pairs are fully adjacent to $a$.

## 3. Transfer and finish

Choose such a pair $p,q$ with parent $c$. Replace $cp,cq$ by $ap,aq$. The root is outside both detached subtrees, so this reconnects three components into a tree. Neither new edge was a tree edge. Only $a$ and $c$ change degrees, from $1$ to $3$ and from $3$ to $1$, respectively. Both lie in $S$.

The omitted set stays fixed. We lose the linked leaf $a$ and gain an unlinked leaf $c$. Repeat. With each move either $r$ goes down by two or $r$ stays fixed and the number of linked leaves goes down by one. This proves termination at a spanning tree. The extension never needs to compare degrees of adjacent vertices, even when $R$ is a clique.

The proof gives a polynomial algorithm. For example, there are $O(n^2)$ iterations including transfers. A straightforward scan tests $O(n^2)$ pairs per iteration with a rooted traversal for each. This suffices without optimizing the running time.

## Why the cited starting construction applies

Here is a guide to checking the dependency under the weaker hypothesis.

1. [Lemma 2.2, p. 4](https://arxiv.org/pdf/2612.41223v1#page=4) reduces a path cover of $G[W]$ by concatenations and edge exchanges. At termination ends on different paths are nonadjacent. Only such ends are compared to derive (2) of the paper. For $t\ge2$ paths, the two sets of neighbors in $S$ have intersection of size at least $t+1$.
2. For a single path, Lemma 2.3 attaches two distinct vertices of $S$, changing the path if needed. The connectivity argument compares vertices in different components after deletion. Both cycle closures use the degree bound only when the ends are nonadjacent. In the auxiliary closure both ends are old vertices of $W$. For empty $W$ one edge suffices.
3. For several paths, Proposition 2.4 joins three marked ends from different components through one vertex of $S$ whenever possible. With two or three components left, it uses pair connectors and fills the remaining marks with distinct leaves. These choices use the path-end bounds, set counts and actual edges. A connector still of degree two is raised to three by Lemma 2.1, whose only degree comparison is on a nonedge. This completes the dependency check. The authors also identify the first use on an adjacent pair in [`4.2](https://arxiv.org/pdf/2612.41223v1#page=12).

## A transfer you can trace

Use vertices $0,\ldots,12$. Make a tree from the path $4,5,6,7,8,9,10$, with leaves $0,1$ at $4$ and $2,3$ at $10$. Mark the leaves, both ends of the path, and $11,12$ as $S$.

In the ambient graph join $11$ to $0,1,6,7,8,12$ and $12$ to $2,3,6,7,8,11$. Among $0,\ldots,10$ use every edge except those from $\{0,1\}$ to $\{7,8,9\}$ and from $\{2,3\}$ to $\{5,6,7\}$. Every nonedge has degree sum at least $14$, but the adjacent pair $11,12$ has sum $12$.

Root at $0$ and try to insert $12$. Its neighbors' children are $7,8,9$, precisely the three old vertices missed by $0$. All four linked leaves have this obstruction by symmetry. Move children $1,5$ from $4$ to $0$. Now replace edge $\{0,1\}$ by $\{2,1\}$, join $0$ to $11$ and join $2$ to $12$. This gives the requested tree.

## Reproduction and scope

Run `python3 -I -B verify.py` with Python 3.10 or later. The [constructor](verify.py) accepts a simple undirected adjacency dictionary on `range(n)` and a set `S`. Its function `solve(G, S)` returns a tree. The checker peels leaves after each move, then independently encodes and decodes the final tree by a Prüfer word. Vertices of $S$ must occur zero or twice, and all others once.

* Through order eight the program tests 19,624 graph and set pairs, including 1,261 outside Theorem 1.2. It takes one representative per graph isomorphism class and **every** nonempty even subset on each representative. It generates complements by vertex addition, retaining endpoint degree sums at most $n-3$ on each edge. This bound is hereditary with the final $n$ fixed. Refining vertex colors and minimizing over within-class orders removes isomorphic copies.
* A separate search subdivides the five edges of a tree with four leaves and two branch vertices. It assigns the four leaves in pairs to two omitted vertices and varies the omitted neighborhoods of up to five subdivision vertices. It deletes all edges that would allow a one-edge insertion at a linked leaf. Among 97,995 assignments it tests 881 surviving graphs with the required tree and degree sums. Of these, 737 have a deficient adjacent omitted pair. Every run uses a transfer and finishes. These are test configurations, with possible isomorphisms.
* The order-13 example, connector correction, two successive insertions at an unlinked leaf and 360 seeded instances through order 46 are also checked.

Run `lean -DwarningAsError=true Transfer.lean` with Lean 4.37.1. The [six declarations](Transfer.lean) check the incidence inequalities, the choice of a rerouting edge or a complete pair of children given the rooted partition and counts, and the decrease in linked leaves given the exchange. The passage from graphs to this partition, validity of the tree operations, starting construction and general theorem remain written mathematics. This proposal needs independent mathematical review.
