# The four-vertex path threshold on the hypercube

[Zakharov, Zhu and Zhukovskii, arXiv:2612.40963v1, Question 6.1, p. 13](https://arxiv.org/pdf/2612.40963v1#page=13) ask for the bootstrap threshold when the activating graph has minimum degree one. Here is a solution for the **path on four vertices**, $P_4$. Other minimum-degree-one graphs remain outside this result.

Independently activate each edge of the $n$-dimensional cube $Q_n$ with probability $p$. Repeatedly activate the missing edge on any three-edge simple path whose other two edges are active. The path need not be induced.

Set $N=n2^{n-1}$ and $D=(n-1)(2n-1)$. The probability of activating the whole cube tends to $1-e^{-c^2}$ at $p=c\sqrt{2/(ND)}$ for any fixed $c\ge0$. In particular the probability-$1/2$ threshold is

$$\boxed{p_c(Q_n,P_4)\sim\sqrt{\frac{2\log 2}{n2^{n-1}(n-1)(2n-1)}}.}$$

## Two nearby edges are sufficient

Call a pair of distinct edges **close** if they meet, or if some endpoint of one is adjacent to an endpoint of the other. For $n\ge2$, percolation occurs exactly when the initial active set contains a close pair.

Indeed a first activation requires two edges of a three-edge path, which are close. A set without a close pair is also too small to be the whole cube. Conversely, if two close active edges are disjoint, activate the joining edge to get two incident active edges.

Now suppose $wx$ and $xy$ are active with $w\ne y$. For every neighbor $z\ne x$ of $y$, the vertices $w,x,y,z$ form a simple path, since a triangle would be required for $w=z$. Thus **every edge at $y$** becomes active. From such a vertex, take any neighbor $v$ and a different neighbor $u$, possible by minimum degree two. The path $u,y,v$ lets us apply the same argument to $v$. Connectivity finishes the proof. This deterministic argument works on every connected triangle-free simple graph of minimum degree at least two.

## Counting the triggering pairs

Build an auxiliary graph with one vertex per cube edge and adjacency for close pairs. It is regular. For each fixed edge there are $2(n-1)$ incident others. To count disjoint close edges, choose an endpoint, a different direction for a connecting edge, and any direction other than the connecting one for the last edge. This gives $2(n-1)^2$ choices. Precisely the $n-1$ opposite edges of squares containing the original edge are counted twice, since two connectors require a four-cycle. Hence the degree is $2(n-1)+2(n-1)^2-(n-1)=D$. The number of pairs is $M=ND/2$.

For example, in $Q_3$ there are 12 edges, each with ten close partners. Exactly 60 of the 66 two-edge starting sets percolate.

## The sparse limit

Let $X$ count auxiliary edges with both ends initially active. For fixed $r\ge1$, the factorial moment $\mathbb E[(X)_r]$ sums over ordered tuples of $r$ distinct auxiliary edges. The vertex-disjoint tuples number $(1+o(1))M^r$, since every previous choice excludes at most $2D$ further edges. At $p=c/\sqrt M$ they contribute $(1+o(1))c^{2r}$.

For each overlapping pattern with $v$ vertices and $h$ connected components, its number of placements is $O_r(N^hD^{v-h})$. Choose a root in each component, then follow a spanning tree. Multiplication by $p^v$ bounds its contribution by

$$O_{r,c}\left((D/N)^{v/2-h}\right)=o(1),$$

because every component has at least two vertices, some component has at least three, and $D/N\to0$. There are only finitely many patterns for fixed $r$. Thus all factorial moments tend to $c^{2r}$. The Bonferroni inequalities for $\Pr(X=0)$ use alternating partial sums of these moments divided by $r!$. Taking limits for fixed truncations and then sending the truncation to infinity gives $e^{-c^2}$. Monotonicity in $p$ and bracketing $c=\sqrt{\log 2}$ prove the stated threshold.

## Verification boundary

[Spread.lean](Spread.lean) proves the two propagation lemmas and global saturation in any closed active relation on a connected triangle-free graph with the stated degree condition. Counting and probability limits are proved in prose. [verify.py](verify.py) uses explicit four-vertex paths to compare closure with the pair test on all starting sets in dimensions two and three and every two-edge start in dimension four.

```sh
lean -DwarningAsError=true Spread.lean
python3 verify.py
```
