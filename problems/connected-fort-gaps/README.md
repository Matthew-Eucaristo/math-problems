# Connect the components without changing either gap

**Q335 and Q336.** Both answers are yes. In [Mojallal, Questions 6.1 and 6.2](https://arxiv.org/pdf/2612.08785v1#page=17) the large differences in Section 5 come from taking disjoint unions. We can connect the entire union at a cost of exactly one in **each** of the four parameters.

A fort is a nonempty set $F$ such that no vertex outside $F$ has exactly one neighbor in $F$. Write $\mathrm{ft}$ for the maximum number of pairwise disjoint forts, $Z^*$ for the maximum total nonnegative weight of forts with load at most one at every vertex, and $Z$ for the fewest vertices meeting all forts. This last number equals the zero forcing number. A force cannot enter an untouched fort, and the vertices left unfilled at a stall form a fort. Finally $M$ is maximum nullity over real symmetric matrices with nonzero off-diagonal entries exactly on the edges, with unrestricted diagonal.

## A hub and two leaves

Let $B$ be any nonempty finite simple graph without isolated vertices. Add one vertex $h$ adjacent to **every** old vertex, then two leaves $x,y$ adjacent only to $h$. Call this connected graph $C(B)$.

Every old fort has at least two vertices, since every singleton has an outside neighbor. Thus every old fort remains a fort even at the new hub. The pair $\{x,y\}$ is also a fort.

Conversely, a fort containing $h$ must contain both leaves, as an omitted leaf would see exactly one neighbor inside. A fort avoiding $h$ with a nonempty trace on $B$ has a fort as that trace, by testing every outside old vertex. A fort consisting only of leaves must contain both. Consequently the inclusion-minimal forts are precisely the old minimal forts and one new disjoint pair.

For hitting, only minimal forts matter. For packing we can shrink each fort to a minimal one, adding weights if necessary without increasing any load. The new pair costs one hit and permits exactly one extra unit in either packing. Hence $\mathrm{ft}, Z^*, Z$ all increase by one.

## Nullity also increases by one

In a matrix on $C(B)$ first restrict the kernel vectors to the subspace with hub coordinate zero. This costs at most one dimension. The old coordinates must now be in the kernel of the principal block on $B$.

* If either leaf diagonal is nonzero, that leaf coordinate vanishes on this subspace. The hub equation determines the remaining leaf coordinate because its coefficient is nonzero. Thus the full kernel has dimension at most $M(B)+1$.
* If both leaf diagonals are zero, the leaf equations already force the hub coordinate to vanish. Every old kernel vector and every choice of the first leaf coordinate extend uniquely, using the hub equation to solve for the other leaf. The dimension equals the old block's nullity plus one.

Taking any maximizing old block, both leaf diagonals zero and all new edge entries one attains the bound.

## Two applications of one construction

Use [Theorem 5.2](https://arxiv.org/pdf/2612.08785v1#page=16) for the base graphs $D$ (17 vertices) and $E=G_{2,2}$ (11 vertices), neither of which has isolated vertices. Write $tH$ for $t$ disjoint copies of $H$, for any integer $t\ge1$.

* **6.1.** On $C(tD)$ we get $Z^*=1+10t/3$ and $M=1+3t$. The gap is $t/3$ on $17t+3$ vertices.
* **6.2.** On $C(tE)$ we get $Z^*=Z=1+2t$ and $\mathrm{ft}=1+t$. The gap is $t$ on $11t+3$ vertices.

For example six copies give connected graphs of orders 105 and 69, with gaps 2 and 6 respectively. The second family has $2\mathrm{ft}-Z=1$, so it does not settle the separate half-bound in Question 6.3.

## Reproduce the checks

Run `python3 -IB verify.py`. [The checker](verify.py) reconstructs both bases, checks exact fractional packing and cover certificates against all minimal forts and recomputes the minimal forts after connection. It also tests all labelled graphs without isolates on two to four vertices in duplicate, including disconnected ones. For the matrix statement the script enumerates all diagonals and nonzero edge choices modulo 3 for the small case $B=K_2$. The argument over the reals is the proof above. In particular the base value $M(D)=3$ uses the cited theorem.
