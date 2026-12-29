# Nine hubs and two different answers

[Xu, Lau and Zhang, Problem 6.2](https://arxiv.org/pdf/2610.14486v1#page=13), uses $G(m^{[n]})$ for odd $n\ge3$. Under [the definition on page 2](https://arxiv.org/pdf/2610.14486v1#page=2) the answer can **depend on the order of the added cycle**. The smallest ambiguity is at $n=9,m=1$.

Label the edges bijectively from 1 through the edge count. We minimize the number of different vertex sums, requiring different sums at adjacent vertices. Call the $u_i$ hubs. In base order, each $u_i$ is joined to $u_{i+1}$ by $m$ paths of length two, each with a new connector vertex. Subscripts wrap around. Also add a cycle of the hubs. In its traversal starting from $u_1$ we alternate odd and even indices, with the one odd-odd edge closing the cycle at $u_1$.

| Odd length | Multiplicity | Answer |
|---|---:|---|
| Any, added cycle in base order | Any | 4 |
| Any, any permitted order | $m\ge2$ | 4 |
| 3, 5 or 7, any permitted order | 1 | 4 |
| 9 | 1 | Both 3 and 4 occur |

This is a partial classification of the entire family. We include an exact test for a given remaining order. A structural description of all orders giving three for $m=1$ remains open here.

## Four weights always suffice

Let $n=2h+1$. Label the added cycle in order by $1,n,2,n-1,\ldots,h,h+2,h+1$. Its contributions are $n+1$ at even hubs, $n+2$ at odd hubs other than $u_1$, and $h+2$ at $u_1$.

Write $T=(2m+2)n+1$. Each path in bundle $i$ gets $x$ on the $u_i$ side and $T-x$ on the $u_{i+1}$ side. Use each $x$ in $n+1,\ldots,(m+1)n$ once. This exhausts all remaining labels and gives every connector sum $T$. The hubs receive $mT+X_i-X_{i-1}$ from these edges, where $X_i$ is the sum of the $x$ labels of bundle $i$.

Split the $x$ labels into $m$ consecutive blocks of length $n$. Distribute each successive pair of blocks to the bundles in increasing and decreasing order respectively. If one block remains, distribute it in decreasing order. For even $m$ the values $X_i$ are constant. For odd $m$ they decrease by one at each step and increase by $n-1$ on wrapping. Thus the three hub sums relative to $mT$ are

| $m$ | Even hub | Other odd hub | $u_1$ |
|---|---:|---:|---:|
| even | $n+1$ | $n+2$ | $h+2$ |
| odd | $n$ | $n+1$ | $n+h+1$ |

All three hub sums exceed $T$ and are distinct. This proves the upper bound. The odd cycle alone forces at least three weights.

## Why two or more connectors force four

Put $E=(2m+1)n$. Suppose only three weights $A<B<C$ occur. The odd cycle uses all three. At a hub of weight $A$ every neighboring connector has weight at least $B$. Its other edge has label at most $E$, so each spoke touching that hub has label at least $B-E$. Hence
$$2m(B-E)\le A<B,\qquad B<\frac{2m}{2m-1}E.$$

Call a hub low if its weight is $A$ or $B$. There are $k>n/2$ low hubs since the $C$ hubs are independent on the added cycle. Every cycle edge touches a low hub, as do $2mk$ distinct spokes. These $n+2mk$ labels count at least once in the low sum. Therefore
$$B\ge\frac{(n+2mk)(n+2mk+1)}{2k}>(m+1)^2 n.$$
The last comparison uses that $(n+2mk)^2/(2k)$ increases for $k>n/2$. For $m\ge2$ we have $(m+1)^2>2m(2m+1)/(2m-1)$, contradicting the upper bound.

## What changes for one connector

Now $m=1$ and $E=3n$. Write $S=3n(3n+1)/2$ for the sum of all labels and $R$ for the sum of the cycle labels. Hub weights total $S+R$, and connector weights total $S-R$. Since $R\ge n(n+1)/2$, the average hub weight is at least $5n+2$ and the average connector weight at most $4n+1$. Fewer than half of the hubs have weight $C$. Thus
$$B+C\ge10n+4,\qquad A\le4n+1.$$

An $A$ hub must have **two $B$ connectors**. If one had weight $C$, its two spoke labels together with the other connector's labels would sum to at least $B+C$. The opposite spokes have distinct labels totalling at most $6n-1$, and the two cycle labels at this hub total at least three. Thus $A\ge B+C-6n+4$, impossible. With both connectors of weight $B$ we similarly have $A\ge 2B-6n+4$. In particular, no $A$ hub and $B$ hub are consecutive in base order.

If the added cycle follows the base order this already gives a contradiction. An odd cycle using three colors needs an edge between each pair, since merging two nonadjacent color classes would make a two-coloring.

## A labelling that uses only three

Take $n=9,m=1$. In **added cycle order**, use the following lists, starting at hub 1. The label below each hub goes from it to the next one, including the closing edge.

```text
hub       1  4  5  6  7  2  9  8  3
edge      6  7 18  4 17  3 16  2  1
```

In **base order** use the following spoke pairs. The first label goes to the connector from $u_i$ and the second from $u_{i+1}$.

```text
bundle     1  2  3  4  5  6  7  8  9
first     13 26 15 27 10 21  8 23 12
second    19 14 25  5 22 11 24  9 20
connector 32 40 40 32 32 32 32 32 32
hub       40 65 32 65 40 65 40 65 40
```

For instance $u_3$ receives $15+14+2+1=32$. Both its base neighbors have weight 65. Its two added-cycle neighbors have weights 65 and 40. All 27 labels occur once. The construction was found by a constraint search. The displayed lists suffice to check it.

## Why nine is the first ambiguous length

Here is the small arithmetic check in full. Denote the counts at weights $A,B,C$ by $a,b,c$ on hubs and $u,v,w$ on connectors. Use the following filters.

1. Both triples sum to $n$. Each hub count is between 1 and $\lfloor n/2\rfloor$. A proper nonempty subset of $j$ hubs meets at least $j+1$ base bundles. Thus $u<n-a,v<n-b,w<n-c$, and $v\ge a+1$ since every $A$ hub meets only $B$ connectors.
2. There is at least one $A$ connector. Otherwise $B\le4n+1$ by the average, so $C\ge6n+3$ cannot occur on a connector. This leaves no possible connector weight next to a $B$ hub.
3. Test $10\le A\le4n+1$ and $A<B\le(A+6n-4)/2$. Determine $C$ by $(a+u)A+(b+v)B+(c+w)C=2S$. Require an integer $B<C\le12n-6$, since four different labels meet a hub. If $w>0$ require $C\le6n-1$.
4. Require $B+C\ge10n+4$, $uA+vB+wC\le n(4n+1)$ and $aA+bB\ge\binom{n+2(a+b)+1}{2}$ from the low-hub count.

There are no survivors at three or five. The sole numerical survivor at seven is
$$ (a,b,c)=(1,3,3),\quad (u,v,w)=(4,3,0),\quad (A,B,C)=(27,31,47). $$
The low-hub inequality is an equality, $27+3\cdot31=120=1+\cdots+15$. Hence the six spokes touching $C$ hubs have labels 16 through 21. No two $C$ hubs can be neighbors in base order since their shared connector would have weight at least 33. Each $B$ connector therefore touches a low hub, necessarily the unique $A$ hub. This allows at most two $B$ connectors, contradicting $v=3$.

## A test for any specified order

After the filters, place the colors on the hubs and connectors subject to adjacency and the stated counts. Try ordered pairs of unused spoke labels with the indicated sum at each connector. This leaves **no further search** through orders of the remaining labels. In added cycle order let $s_i$ be the target hub weight less its two spoke labels. For cycle edge labels $d_i$ we have $d_{i-1}+d_i=s_i$. Since $n$ is odd the unique solution is
$$2d_i=\sum_{j=0}^{n-1}(-1)^j s_{i-j}.$$
Accept precisely when these are integer labels using all the remaining numbers once. This is a finite test, potentially expensive for large $n$.

Run `python3 -IB verify.py` for [direct edge and arithmetic checks](verify.py), including 3,702 four-weight constructions. Run `python3 -IB independent.py` for [recovery of the nine missing cycle labels](independent.py) and a separate enumeration of the small numerical candidates. The arbitrary-size arguments are written proofs.
