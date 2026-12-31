# A network that wins at every shock rate must be almost regular

**Q430 · proposed proof of [Pablo Romero's conjecture, §5, p. 5](https://arxiv.org/pdf/2612.20479v1#page=5).** Among connected simple graphs with $n$ vertices and $m$ edges, suppose a graph maximizes the probability of staying connected for **every** $0<p<1$ in the following model. Each unordered pair of adjacent edges has its own independent shock. With probability $1-p$ that shock removes both edges. The graph survives if the edges left after all shocks connect all vertices.

We prove that its largest and smallest degrees differ by at most one. We also obtain a nonexistence result. For $n\ge9$ and
$$
 n+3\le m\le\binom n2-3
$$
**no graph wins uniformly**. For a fixed risk level an optimum still exists. The lower endpoint of this interval uses the [separate finite reduction for four independent cycles](https://matthew-eucaristo.github.io/math-problems/explore/q431.html), which does not use this proof.

Romero proves the cases $m\le n+1$. We give the argument below so that the degree conclusion can be checked independently. The model assigns $p$ to each shock staying silent. An individual edge may be exposed to many shocks.

## 1. Count the first failures

Let $d=\lfloor 2m/n\rfloor$ and $\delta$ be the minimum degree. When the smallest number of shocks that can disconnect a graph is $j$, the coefficient of $(1-p)^j$ in its failure probability at $p=1$ is precisely the number of disconnecting $j$-sets. Every such set contributes $(1-p)^jp^{N-j}$, where $N=\sum_v\binom{\deg v}2$. A larger $j$ wins near one, then a smaller coefficient. Ties may require further terms.

A tree survives only if no shock occurs. Minimizing $N$ gives a path by strict convexity on integer degrees. This includes the trivial small orders. From here on $m\ge n$.

### Average degree below three

Write $m=n+t$, $2t<n$. At least $n-2t$ single shocks disconnect the graph. To see this, strip leaves until the nonempty core of minimum degree two remains. If $a$ vertices were stripped, the core has $n-a$ vertices and $m-a$ edges. It has at least $n-a-2t$ degree-two vertices by the degree sum, with equality only for degrees two and three. The pair of core edges at each such vertex gives a fatal shock.

If $b$ edges join the core to the stripped forest, each gives at least two more fatal pairs with core edges. At stripped vertices the degree is one plus the number of children, contributing at least $a-b$ further fatal shocks. Every forest edge is a bridge. Thus with any stripping the bound is strict.

The bound is attained by a cycle for $t=0$, by three internally disjoint paths between two vertices for $t=1$, and for $t\ge2$ by taking a $2t$-cycle with opposite vertices joined and subdividing edges to reach $n$. The latter graph before subdivision stays connected after any two edge deletions. A two-edge cut would have to split the cycle into intervals, and a shorter interval sends an opposite edge across. After subdivision a shock at a branch vertex hits two different paths, whose remaining pieces still attach at their other ends. This proves the degree claim for $d=2$.

### A comparison graph for $d\ge3$

Write $h=\lfloor d/2\rfloor$. On a cycle join each vertex to all others within cyclic distance $h$. For even $d$ add a matching of $m-nd/2$ longest chords. For odd $d$ first add an edge cover of $\lceil n/2\rceil$ longest chords and then add arbitrary unused edges up to $m$. The chords are available whenever needed. They form opposite pairs for even $n$ and a cycle for odd $n$, yielding the stated matching or cover.

The base graph has all cuts of size at least $2h$, with strict inequality on nonsingleton cuts when $h\ge2$. Here and below both shores of a nonsingleton cut have at least two vertices. Read a shore as a circular binary word. The cut size is the sum of its Hamming distances from shifts $1,\ldots,h$. If all distances are positive they are at least two. Equality forces an interval by shift one, and for a nonsingleton cut shift two then contributes four. If the least period $j$ is at most $h$, at least $h/2$ shifts are nonperiods and each contributes at least $2n/j>4$ by repetition. For odd $d$ the cover raises singleton cuts to at least $d$. When $h=1$ it also crosses every interval cut, since a longest chord from a vertex in the shorter interval cannot end inside it.

Consequently a uniform winner needs $\delta\ge d$ for odd $d$ and $\delta\ge d-1$ for even $d$. Otherwise we can isolate a minimum-degree vertex with fewer than $\lceil d/2\rceil$ shocks by pairing incident edges, reusing one edge if necessary. For a leaf use its edge and a neighboring edge.

### Even $d\ge4$

Set $C=(d-1)!!$, the number of pairings of $d$ objects. In the comparison graph all cuts except the degree-$d$ stars exceed $d$. Its leading failure count is $C s$, where $s=(d+1)n-2m$.

In any contender let $a,b$ count vertices of degrees $d-1,d$ respectively. We have $2a+b\ge s$, strictly if a degree exceeds $d+1$. Each degree-$d$ vertex supplies $C$ ways to isolate it. A vertex of odd degree $r=d-1$ supplies at least $3(r-1)C/2$ ways by the following count.

* Pair its incident edges using one of them twice. Choose that edge, its two partners, then pair the remaining edges. This gives $r\binom{r-1}2(r-4)!!=(r-1)C/2$, taking $(-1)!!=1$.
* Pair one incident edge with an edge at its far end and pair the other $r-1$ internally. There are at least $r(r-1)(r-2)!!=(r-1)C$ choices.

Two such isolates need at least $2(d-1)-1>d$ deleted edges, so the counts are disjoint. Since $3(r-1)/2>2$, a uniform winner must have $a=0$ and no degree above $d+1$.

We have now proved the degree claim for even $d$ and, importantly, **every remaining candidate for uniform optimality has minimum degree at least $d$**.

## 2. Count what must survive when failures are frequent

Put $k=m-n+1$ and $X=n-2$. Fix a spanning tree $T$. Write its vertex degrees as $1+x_i$ and the degrees in the remaining graph $H$ as $h_i$. A shock touching any tree edge must stay silent for this tree to survive. The number of such shocks is
$$
 N(G)-N(H)=X+2k+F,\qquad
 F=\sum_i\left(\binom{x_i}{2}+x_i h_i\right),\quad \sum_i x_i=X.
$$
Here $N(H)$ counts adjacent pairs even if $H$ is disconnected. The probability of keeping this tree is $p^{X+2k+F}$. The probability of staying connected lies between the largest tree probability and the sum over trees. Thus a **strictly smaller minimum $F$** wins for all sufficiently small $p$.

If $\delta\ge d$, then $x_i+h_i\ge d-1$. For each positive $x_i$ we get $x_i-1+2h_i\ge d-2$. Therefore
$$
 F\ge (d-2)X/2.
$$

### A cheaper tree

Put $i=\lfloor X/(d-1)\rfloor+1$ and $\ell=n-i$. For $d\ge3$ and $n\ge4$ we have $i\le X$. Distribute $X$ as evenly as possible over $i$ positive entries, leaving $\ell$ zeros. A tree with these $x$ exists by the Prüfer word with the prescribed multiplicities. Each entry is at most $d-1$ and some positive entry is smaller. If $\binom{\ell}{2}\ge k$, place all $k$ remaining edges among the leaves. No two leaves of this tree are adjacent. This achieves **strictly less** than $(d-2)X/2$.

For clarity the capacity test always passes in the following ranges. Use $2k\le n(d-1)+1$.

* For $d=3$, $n\ge9$, we have $\ell=\lceil n/2\rceil$ and $k\le n$.
* For $d=4$, $n\ge9$, check $n=9$ directly. For $n\ge10$ substitute $\ell\ge (2n-1)/3$ to get $\ell(\ell-1)\ge 3n+1$.
* For $d\ge5$, $n=d+4+t$, $t\ge0$, we have $\ell=d+2+t-\lfloor(t+3)/(d-1)\rfloor\ge d+2+t/2$ except at $(d,t)=(5,1)$. This lower bound gives $\ell(\ell-1)\ge n(d-1)+1$ by expansion. In the exception $\ell=7$ suffices.

### Very dense graphs

Let $q=\binom n2-m$, let $r_i$ be the missing degree at vertex $i$ and suppose $n\ge7$. Substitute $h_i=X-x_i-r_i$ to obtain
$$
 \binom X2-F=\sum_i x_i r_i-\sum_{i<j}x_i x_j.
$$
If all $r_i\le b$ with $b=1$ or $2$, the right side is at most $b^2$. Indeed choose $x_1=\max x_i$ and put $s=X-x_1$. Then $r_1\le s$. If $x_1\ge b$ the right side is at most
$x_1\min(s,b)+bs-x_1s\le b^2$.
Otherwise $b=2$ and all positive entries are one, giving at most $2X-\binom X2\le4$.

For comparison take a tree with two adjacent centers and $X$ leaves. Put $u=\min(q,X)$, $s=\lfloor u/2\rfloor$ and attach $X-s$ leaves to the first center and $s$ to the second. Omit all $s$ possible missing edges at the first and $u-s$ at the second. If $q>u$, omit a further $q-u$ leaf pairs. This is feasible since $q\le\binom{n-1}{2}$. The saving $\binom X2-F$ is $s(u-s)=\lfloor u^2/4\rfloor$.

For $d=n-2$ a candidate has $b=1$, so $q\ge3$ rules it out. For $d=n-3$ a candidate has $b=2$ and $q>n/2$, so $n\ge8$ rules it out. When $d=n-1$ there is only the complete graph.

## 3. Close the small cases

For odd $d\ge5$, the preceding arguments cover $n\ge d+3$. For $n\le d+2$ the minimum-degree condition already proves almost regularity. For $d=3$, only $6\le n\le8$ need attention. A degree sum of $3n$ or $3n+1$ forces almost regularity. At $(8,13)$ the cheaper tree has four leaves and room for all six extra edges.

In the six remaining cases let $a$ count cubic vertices and $b$ count degree-four vertices. A cubic vertex can be isolated by two shocks in at least $9$ ways, plus one for each neighbor of degree at least four. This follows by the same internal and external pair count above. A degree-four vertex gives three ways. Each adjacent pair of cubic vertices gives a further way by removing the two outward edges at each endpoint. These cuts isolate no singleton, since every other vertex loses at most two edges. They are distinct by the two shock centers.

Writing $c$ for the number of edges from cubic to higher-degree vertices gives at least $9a+3b+c+(3a-c)/2\ge10.5a+3b$ failing pairs. Relative to the balanced counts $a_0=4n-2m$, $b_0=2m-3n$, each vertex of degree $4+j$ with $j\ge1$ increases this bound by $10.5j-3(j+1)\ge4.5$.

| $(n,m)$ | Failing pairs in a witness | Lower bound if unbalanced |
|---|---:|---:|
| 6, 10 | 51 | 53 |
| 6, 11 | 35 | 38 |
| 7, 12 | 54 | 56 |
| 7, 13 | 38 | 41 |
| 8, 14 | 56 | 59 |
| 8, 15 | 41 | 44 |

The explicit edge lists in `verify.py` give the middle column by checking every pair of shocks. None fails on one shock. This finishes the conjecture.

## 4. The remaining sparse budgets

For $n\ge9$ the arguments already exclude every $d\ge3$ with $q\ge3$. For $d=2$ and $k\ge5$ a uniform candidate has degrees two and three. In any spanning tree with $\ell$ leaves the nonzero $x_i$ are one or two, with exactly $\ell-2$ twos. The leaves account for at most $2\ell$ of the $2k$ remaining incidences. Hence
$$
 F\ge\ell-2+\max(0,2k-2\ell)\ge k-2.
$$
Instead take a tree with $k-1$ leaves and all other degrees two or three. This is possible as $n\ge2k-2$ by $d=2$. Put all extra edges among the leaves since $\binom{k-1}2\ge k$. Now $F=k-3$. This excludes uniform winners. For $k=4$ use the crossover proof cited above. This gives the stated interval. We make no classification here for two missing edges.

## Reproduce

Run `python3 -IB verify.py` with standard Python. It counts the six witnesses both by component searches and by cuts, checks the comparison constructions for a finite range of orders, and tests the tree exponent identity by enumerating small spanning trees. The proof for unbounded orders uses the inequalities above.
