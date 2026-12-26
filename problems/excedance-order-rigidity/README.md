# Detecting order dependence at Eulerian roots

[Daniel Yaqubi and Madjid Mirzavaziri, arXiv:2612.39302v1, Question 8.3, p. 12](https://arxiv.org/pdf/2612.39302v1#page=12) ask whether Proposition 8.2 still holds at roots of Eulerian polynomials other than $-1$.

**Yes.** For any finite simple graph $G$ and even for any complex $t\notin\{0,1,-1\}$, the polynomial

$$
E_{G,<}(x,1,t)=\sum_{\sigma\in S(G)} x^{\operatorname{cyc}(\sigma)}
 t^{\operatorname{exc}_{<}(\sigma)}
$$

is independent of the vertex order exactly when every block is complete. Every Eulerian polynomial has constant term one and is positive at one, so its roots other than $-1$ meet these exclusions. Here $\sigma$ maps each vertex to itself or a neighbor, cycles include fixed points, and an excedance is an arc $v\to\sigma(v)$ going upwards in the order. The variable $x$ must stay free.

## Proof

If all blocks are complete, each permutation cycle lies on a clique. Group permutations by their partition into cycle vertex sets. On each part all cyclic arrangements are possible. Relabeling by relative rank preserves the sum on the part for any order, as in Proposition 3.2.

Otherwise take an induced path $a,b,c$ on a cycle as in Lemma 4.2. Indeed, in a noncomplete block choose two vertices at distance two with common neighbor $b$. Deleting $b$ leaves them connected. Write $n=|V(G)|$, let $d\ge 2$ be the distance from $a$ to $c$ in $G-b$, and let $M>0$ count shortest paths between them there.

Put $a,b,c$ first, in some order $w$, followed by a common tail. Write $E_w$ for the corresponding polynomial. By the four-order identity of [Lemma 4.1, p. 4](https://arxiv.org/pdf/2612.39302v1#page=4),

$$
E_{abc}-E_{bac}-E_{cab}+E_{cba}
=(t-1)^2\sum_{\sigma\in T} x^{\operatorname{cyc}(\sigma)}t^{e(\sigma)},
$$

where $T$ requires $a\to b\to c$ or $c\to b\to a$ in a directed cycle and $e$ omits those two arcs. Indeed the two independent changes flip the comparisons on $ab$ and $bc$. A term survives only when each edge occurs in exactly one direction, giving the factor $(t-1)^2$.

The distinguished cycle has at least $d+2$ vertices. Thus the highest possible exponent of $x$ in the sum is $k=n-d-1$. It occurs precisely for a shortest path completed by the two edges through $b$, in either direction, with all remaining vertices fixed.

Order the tail by **decreasing distance from $c$ in $G-b$**, breaking ties arbitrarily and placing unreachable vertices last. On every shortest path from $a$ to $c$ the internal vertices have successive levels $d-1,d-2,\dots,1$. In either direction the arc leaving the front triple ascends and the arc returning descends. All $d-2$ comparisons between internal vertices ascend in one direction and descend in the other. Hence the coefficient of $x^k$ in the four-order difference is

$$
M(t-1)^2(t^{d-1}+t).
$$

For $d=2$ this is nonzero. For $d\ge3$ exchange the last two reachable layers, distances two and one. Exactly one internal comparison on each shortest path flips, giving the second coefficient

$$
M(t-1)^2(t^{d-2}+t^2).
$$

If both coefficients vanished, multiplying the second parenthesis by $t$ and subtracting the first would give $t^3-t=0$, impossible. Thus at least one common tail gives a nonzero difference. In particular order independence fails. The argument also works over any characteristic-zero integral domain with $t\ne 0$ and $t^2\ne 1$.

## Verification scope

$G$ in the Lean file denotes adjacency **after** deleting $b$. The theorem `Excedance.obstruction` proves the leading coefficient is nonzero for one of the two orders, given the paired terms of Lemma 4.1. Lean constructs distance levels, counts internal ascents in both directions, bounds the number of cycles, eliminates contributions from nontrivial outside cycles at the highest degree, and checks the algebra under the explicit laws in `Laws`. The hypotheses on the list only require valid walks, consistent sizes, nonempty outside cycles, and one shortest witness with every outside vertex fixed. The block reductions, the four-order identity and the translation from supported permutations to that list are justified above in writing.

Run `lean -DwarningAsError=true Rigidity.lean` using Lean 4.37.1 and `python3 verify.py` in this directory. Python counts actual supported permutations and checks the predicted leading coefficients and all higher coefficients for 4,128 choices of triple and tail across 1,109 graphs, including all labeled simple graphs through five vertices.
