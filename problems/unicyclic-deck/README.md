# Recover a unicyclic graph’s average polynomial from vertex deletions

**Q375 · proposed answer to [Mira-Albanés, Remark 6.10](https://arxiv.org/pdf/2612.29742v1#page=25).** A connected simple graph $G$ has exactly one cycle. For every vertex $v$ a card gives the average matching determinant of $G-v$, with no vertex labels. Do these cards determine the average matching determinant of $G$?

**Yes.** The tricky part is the contribution covering every vertex. On an even number of vertices, read the last coefficient of each card. Their **minimum** distinguishes zero, one and two perfect matchings. In the last case, a fractional coefficient reveals the cycle length unless the graph is itself a cycle.

## 1. Two types of contributions

For any graph $H$ on $h$ vertices with at most one cycle, write
$$
 A_H=\overline A(H;w_1,w_2)=\sum_j a_j(H)w_1^{h-2j}w_2^j .
$$
Here the average is over all vertex orders of $\det(w_1 I+sB)$, where $s^2=w_2$ and $B$ is the skew adjacency matrix with signs given by the order. Use the following formula from [Theorem 6.3](https://arxiv.org/pdf/2612.29742v1#page=22). Let $m_j(H)$ count matchings of size $j$, with $m_0=1$ and $m_i=0$ for $i<0$.

* For a forest or an odd cycle with trees attached, $a_j(H)=m_j(H)$.
* For an even cycle $C$ of length $g$, possibly with trees attached or additional forest components,
$$
 a_j(H)=m_j(H)+z_g\,m_{j-g/2}(H-V(C)),\qquad
 z_g=2[x^{g-1}]\tanh x .
$$

In particular $0<|z_g|<1$ for even $g\ge4$. To see this, write the coefficient at $x^{2k-1}$ as $(-1)^{k-1}b_k$. The identity $y'=1-y^2$ for $y=\tanh x$ yields $b_1=1$ and
$$
 (2k-1)b_k=\sum_{i=1}^{k-1}b_i b_{k-i}\quad(k\ge2).
$$
Thus by induction $0<b_k\le(k-1)/(2k-1)<1/2$ for $k\ge2$. The first two cycle weights are $z_4=-2/3$ and $z_6=4/15$.

For even $h$ put $C(H)=a_{h/2}(H)$. Two different perfect matchings must differ on an alternating even cycle. There can therefore be at most two, since fixing one leaves at most the option of flipping the unique cycle. Two occur precisely when the cycle is even and deleting all its vertices leaves a perfect matching. Such a matching of a forest is unique. We obtain
$$
 C(H)=\begin{cases}
 0 & \text{no perfect matching},\\
 1 & \text{one perfect matching},\\
 2+z_g & \text{two perfect matchings}.
 \end{cases}
$$
The third value is always strictly greater than one. All three alternatives apply also to the subgraphs left after a pair of deletions.

## 2. The minimum on the cards

Let $n=|V(G)|$, known from the deck. Each term at index $j$ leaves $n-2j$ isolated vertices in its covering, so
$$
 \sum_v a_j(G-v)=(n-2j)a_j(G).
$$
This is also the derivative identity in Remark 6.10. It recovers everything for odd $n$. For even $n$, only $C(G)$ is missing.

Set $T_v=a_{n/2-1}(G-v)$, which is the coefficient of $w_1w_2^{n/2-1}$ on a card. Each such covering leaves exactly one more vertex $u$ unused. Hence
$$
 T_v=\sum_{u\ne v} C(G-\{v,u\}).
$$
Every term is nonnegative.

**A leaf gives equality.** If $x$ is a leaf with neighbor $v$, deleting $v$ isolates $x$. Only the term $u=x$ can contribute. Every perfect matching of $G$ uses $xv$, so $T_v=C(G-\{v,x\})=C(G)$. This also follows from the covering expansion.

**Lower bounds on all cards.** A perfect matching gives $T_v\ge1$ for every $v$, by choosing its partner $u$. With two perfect matchings, if the partners of $v$ are different, two summands contribute at least one each. If they agree, removing the common edge leaves two different perfect matchings and that summand alone exceeds one.

A connected unicyclic graph without a leaf is a cycle, and an even cycle has two perfect matchings. Thus if $t=\min_v T_v$, the reconstruction is
$$
 C(G)=0\quad(t=0),\qquad C(G)=1\quad(t=1),\qquad C(G)=2+z_g\quad(t>1).
$$
In particular the last coefficient is **not** always the minimum. On the six-cycle $t=3$ but $C(G)=34/15$.

## 3. Detect the length when needed

If $t>1$ then $G$ has an even cycle. If a vertex lies outside the cycle, its deletion leaves the cycle intact. On that card the coefficient at $j=g/2$ is an integer plus $z_g$ and hence nonintegral. All smaller indices on every card are integral. Therefore $g$ is twice the **least** index with a nonintegral coefficient anywhere in the deck. If no such index exists the graph is just the cycle, and $g=n$. This completes the reconstruction.

## Example

Attach two additional leaves to a square. If they are on adjacent corners there is a unique perfect matching. If they are on opposite corners there is none. In both cases the coefficient at $j=2$ in the full polynomial is $19/3$. The last coefficients on the six cards distinguish them.

| Locations | Last coefficients in increasing order | Missing coefficient |
|---|---|---:|
| Adjacent | $1,1,2,2,10/3,10/3$ | 1 |
| Opposite | $0,0,3,3,10/3,10/3$ | 0 |

Here the integer and the fraction both matter. The graph itself need not be reconstructed. The connected unicyclic promise is essential to this argument. The paper gives a failure without that promise.

## Reproduce

Run `python3 -IB verify.py`. It generates rooted trees as multisets of child trees and places them around a cycle up to rotations and reflections, covering all 7,872 connected unicyclic graphs of orders three through twelve up to isomorphism. It uses deletion recurrences for ordinary matchings and descent counts for the cycle weight, with a direct average over cycle orders through eight. The reconstruction receives just the polynomial deck. It computes the needed weights from the differential equation and recovers all coefficients exactly.
