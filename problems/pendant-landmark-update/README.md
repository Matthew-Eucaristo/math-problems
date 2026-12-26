# What a new leaf costs in random landmarks

[Question 8.4 of arXiv:2612.35538v1, p. 30](https://arxiv.org/pdf/2612.35538v1#page=30) asks for changes under local graph operations. This answer treats **adding one pendant vertex** in the vertex, edge and mixed models. It does not treat arbitrary new edges or bridge deletions.

Let $G$ be connected of order $n\ge2$, and attach a new leaf $w$ to $u$ to form $H$. Draw landmarks independently and uniformly with replacement. For each object, a landmark records its distance to the vertex or the smaller distance to the two endpoints of an edge. Stop when all objects in the chosen model have distinct distance vectors.

## The mixed model has a simple update

Let $M$ be the mixed stopping time in $G$ and $p_u$ the probability that $u$ has **not** been drawn by time $M$. Then

$$\boxed{\operatorname{pdim}_m(H)=\frac{n+1}{n}\operatorname{pdim}_m(G)+(n+1)p_u.}$$

By Lemma 2.3 of the source, following Kelenc, Kuziak, Taranenko and Yero, the correction $p_u$ vanishes exactly when some neighbor $v$ satisfies $N[u]\subseteq N[v]$. For example, either endpoint of a path meets this condition. At an interior vertex of a path the correction is positive.

To see the update, the new edge $uw$ and its endpoint $u$ agree at every old landmark. Thus $w$ is compulsory. Once selected, it separates both new objects from all old ones and acts on old objects exactly like $u$ plus a constant one. Any old landmark distinguishes $w$ from $uw$, and one must be present because a single landmark cannot distinguish a vertex from an incident edge at that landmark.

Discard draws of the old parent $u$ in $H$ and rename $w$ as $u$. The retained draws are uniform in $G$. Success in $H$ requires precisely that they resolve $G$ and include the renamed $u$. Indeed the old parent is redundant once $w$ has been drawn. The required number of retained draws is $\max(M,\tau_u)$ where $\tau_u$ is the first occurrence of $u$. If $u$ is missing at the stopping time $M$, future draws have mean waiting time $n$ for it. Each retained draw takes an independent geometric wait of mean $(n+1)/n$, proving the formula.

The order of first appearances is a uniform permutation. If $R_s^{(-u)}$ counts mixed resolving $s$-subsets of $V(G)\setminus\{u\}$ then

$$p_u=\frac1n\sum_{s=0}^{n-1} R_s^{(-u)}/\binom{n-1}s.$$

In particular $p_u=0$ exactly when the entire set outside $u$ fails to resolve. Distinct objects have distinct sets of zero-distance vertices, namely their endpoints, counting a vertex as a singleton. If their vectors agree outside $u$, their endpoint sets differ only at $u$, forcing the pair to be a neighbor $v$ and the edge $uv$. Agreement on all other neighbors of $u$ forces $N[u]\subseteq N[v]$. Conversely, given this inclusion, a shortest path from any $x\ne u$ to $u$ ends via a vertex at distance at most one from $v$, so $d(x,v)\le d(x,u)$. Thus $v$ and $uv$ do agree outside $u$.

## One subset calculation for all three models

For each old subset $S$, examine the two possible landmark sets in $H$.

| Landmarks | Test using only $G$ |
|---|---|
| $S\cup\{w\}$ | $S\cup\{u\}$ resolves the old objects |
| $S$ in the vertex model | $S$ resolves the old vertices and none has vector $(d(x,u)+1)_{x\in S}$ |
| $S$ in the edge model | $S$ resolves the old edges and none has vector $(d(x,u))_{x\in S}$ |
| $S$ in the mixed model | Always fails |

With $w$ present the first row follows from the constant translation on old objects and separation at $w$. Otherwise the listed vectors are exactly those of the new vertex and edge. Tallying the successes gives counts $R'_j$ by landmark-set size. Applying Theorem 3.1 of the source with $N=n+1$ gives the new expectation

$$\sum_{j=0}^{N-1}\frac{N}{N-j}\left(1-\frac{R'_j}{\binom Nj}\right).$$

This finite update may be exponential in the old order.

## Checks

[Dominance.lean](Dominance.lean) proves the equivalence between the hidden edge–vertex pair and neighborhood domination from shortest-path distance properties, and proves the resulting mandatory-landmark implication. The classification of indistinguishable pairs and the probabilistic coupling are written proofs. [verify.py](verify.py) recomputes both graphs and every landmark subset on 3,806 rooted connected labeled graphs of orders two through five. It checks all three updates and calculates both mixed expectations by independent stopping recurrences.

```sh
lean -DwarningAsError=true Dominance.lean
python3 verify.py
```
