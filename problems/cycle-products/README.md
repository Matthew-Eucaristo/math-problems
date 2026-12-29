# Two or three sums on a direct product

In a graph direct product two pairs are adjacent when their first coordinates are adjacent and their second coordinates are adjacent. Label all edges with $1,\ldots,|E|$ in some order. A local antimagic labelling requires adjacent vertices to have different sums of incident labels. We minimize the number of such sums. As in §5 of the source, even a disconnected product uses one shared set of labels.

**Answer to [Xu, Lau and Zhang, Problem 6.3](https://arxiv.org/pdf/2610.14486v1#page=13).** For every $n\ge3$,
$$
\chi_{\mathrm{la}}(K_{1,s}\times C_n)=
\begin{cases}
2 & s\ge2,\\
3 & s=1.
\end{cases}
$$

For odd $n$ the star result follows already from [Lau, Shiu and Ng, Theorem 3.18 and the preceding paragraph](https://arxiv.org/pdf/1805.04888v1#page=13). Indeed the centers in the product are connected by bundles of $s$ two-edge paths from index $i$ to $i+2$. Stepping by two visits every index. This gives their graph $B(s^{[n]})$, including an even cycle for $s=1$. Xu, Lau and Zhang also give even-$n$ results for even $s$ and $s=n/2$ in [Corollary 5.2 and Theorem 5.5](https://arxiv.org/pdf/2610.14486v1#page=10).

## A larger product family

For [Problem 6.5](https://arxiv.org/pdf/2610.14486v1#page=13) we give these general families. All graphs are finite and simple with nonempty parts and positive degrees. Suppose $G$ is bipartite, of degree $d$ on side $A$ and $f$ on side $B$.

* If $d\ne f$ and $H$ is any regular graph of positive even degree, then $\chi_{\mathrm{la}}(G\times H)=2$.
* If $d=f$ and $H=C_n$, then $\chi_{\mathrm{la}}(G\times H)=3$.

In particular this settles every $K_{a,b}\times C_n$ according to whether $a$ and $b$ differ. These families give a partial answer to the broader product problem.

## An equal-sum choice from complementary pairs

Take $g$ groups of size $d\ge2$. Pair the integers from 1 to $2gd$ to sum to $T=2gd+1$. We will choose one number per pair and allocate the choices to the groups so every group has the same sum.

Number the pairs by $j=1,\ldots,gd$. For the chosen number $x$ in pair $j$, the quantity $2x-T$ can be either sign of $2j-1$. We need equal signed sums.

For even $d$, assign adjacent pair indices to a group two at a time. Give the smaller odd number a minus sign and the larger a plus sign. Each such pair contributes two.

For odd $d$, first use $3g$ indices to make $g$ triples of signed sum one. To do so, pair the positions $1,\ldots,2g$ as follows.

* For even $g$ split into two intervals of length $g$. For odd $g$ use lengths $g-1,g+1$.
* Pair the two extremes within each interval, then the next two, continuing inward.
* In increasing order of length, pair number $i$ has endpoints $x<y$ with $y-x=i$ for odd $i$ and $y-x=i-1$ for even $i$. Indeed each interval of even length $b$ gives each odd distance through $b-1$ exactly once.

Use indices $i,g+x,g+y$. The signed sum
$$ (2i-1)+(2(g+x)-1)-(2(g+y)-1)=2(i-(y-x))-1 $$
is $1$ or $-1$. Reverse all three signs when negative. The remaining $d-3$ slots in each group are filled by the even rule. This proves the equal-sum assertion for both parities.

For example with $g=d=3$, each displayed row sums to 29. The numbers in the two blocks together use 1 through 18 exactly once.

| Chosen labels | Their complements to 19 |
|---|---|
| 9, 6, 14 | 10, 13, 5 |
| 11, 16, 2 | 8, 3, 17 |
| 7, 4, 18 | 12, 15, 1 |

## Turn the groups into edge labels

Suppose $d\ne f$ and swap sides if necessary so $d\ge2$. Write $2r$ for the degree of $H$. Orient an Euler tour of each component to obtain equal indegrees and outdegrees. At each vertex $v$ pair the incoming arcs bijectively with the outgoing ones. Each incoming arc now specifies a passage $u\to v\to w$.

Use one group of the lemma per pair of a vertex $a\in A$ and a passage. Thus $g=|A||E(H)|$. Within that group use one complementary pair per neighbor $b$ of $a$. Place the chosen label $x$ and its complement as follows.
$$
(a,u)\ \xrightarrow{\ x\ }\ (b,v)\ \xrightarrow{\ T-x\ }\ (a,w).
$$
Each edge of $G$ and edge of $H$ give two product edges. The oriented edge of $H$ is used once entering a passage center and once leaving, so both product edges are labelled exactly once.

At $(b,v)$ we get $rf$ complementary pairs, of total $rfT$. At $(a,u)$ there are $r$ groups of chosen labels and $r$ of their complements. The equal group sum cancels, giving $rdT$. These two sums are different and the product has edges, proving optimality.

## Equal degrees on a cycle

Here $d=f\ge1$. Two weights are impossible. On any connected component a proper two-weight labelling gives two classes with the same size by regularity. Their total incident sums agree since each edge is counted once on each side. This would make the weights equal.

Orient the cycle forward. Index the groups by $a$ and the start $i$ of $i\to i+1\to i+2$. Now $g=n|A|$. For each of the $d|A|$ choices of $a$ and a neighbor $b$, reserve a different block of $n$ consecutive labels in $1,\ldots,gd$. Use complements as before.

Order the indices by following $i\mapsto i+2$, finishing one orbit before starting another. Use the labels of each block in increasing order along this list. All orbits have length $L=n/\gcd(n,2)\ge2$. Compared with index $i-2$, a label at $i$ increases by one except at an orbit start, where it changes by $1-L$.

Thus side $B$ has sum $dT$. On side $A$ the sum of chosen labels at $i$ minus the sum at $i-2$ contributes either $d$ or $d(1-L)$ in addition to $dT$. This gives two distinct further weights. Three suffice even for $d=1$.

## Verification

Run `python3 -IB verify.py` for [a full edge-set check](verify.py) on 1,098 products. It builds every product edge a second way directly from both factors and checks bijectivity, all adjacent pairs and the number of weights. Run `python3 -IB independent.py` for [an inverse pairing calculation](independent.py) up to 1,000 triples and a separate orbit check up to cycle length 500. The proof above covers arbitrary sizes.
