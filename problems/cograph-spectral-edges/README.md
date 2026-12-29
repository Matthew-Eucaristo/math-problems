# Three spectral edges of cographs

These are proposed answers to specific interval questions in [Manna, Mandal and Tura, §14](https://arxiv.org/pdf/2611.06981v1#page=22). Write $A,D,E,S$ for adjacency, distance, eccentricity and Seidel matrices, respectively.

| Question | Conclusion |
| --- | --- |
| **Q347** · 14.2(i) | Connected cographs have distance eigenvalues tending to $-2$ from below. |
| **Q348** · 14.3, interval part | The same holds for eccentricity. On the smaller class of $\mathcal C$-graphs the sharp lower edge of the gap just below $-2$ is $-1-\sqrt2$. |
| **Q354** · [14.5, interval part](https://arxiv.org/pdf/2611.06981v1#page=23) | On $\mathcal C$-graphs of order at least two, every Seidel eigenvalue other than $\pm1$ satisfies $|\lambda|>\sqrt2$. Both edges are sharp. |

The last two problems also ask about spectral determination. The interval results here do not classify spectrally determined graphs.

## Two copies cancel a sum

A cograph can be built from single vertices by disjoint union $\cup$ and join $\vee$ (add every cross edge). Put
$$
 B_m=K_1\vee(K_1\cup mK_2),\qquad G_m=K_1\vee(B_m\cup B_m),\qquad m\ge1 .
$$
The survey [uses $B_3$ as a numerical example](https://arxiv.org/pdf/2611.06981v1#page=15). Duplicating the entire branch turns a small positive adjacency eigenvalue into an exact distance and eccentricity calculation.

On $B_m$, consider vectors constant on its center, its pendant vertex, and its $2m$ paired vertices. Adjacency on these coordinates has matrix and polynomial
$$
 \begin{pmatrix}0&1&2m\\1&0&0\\1&0&1\end{pmatrix},
 \qquad p_m(t)=t^3-t^2-(2m+1)t+1 .
$$
The polynomial is positive at zero and negative at $1/(2m+1)$. Take a root $t$ in between. On $G_m$ give the two branches opposite copies of its eigenvector and put zero on the new apex. The resulting vector $v$ has sum zero and $Av=tv$. The apex sees cancelling sums.

Since the diameter is two, $D=2(J-I)-A$. The eccentricity of a vertex is its largest distance. The [survey on page 4](https://arxiv.org/pdf/2611.06981v1#page=4) retains distances equal to the **maximum** of the two eccentricities. The frequently used **minimum** convention retains additional entries joining universal and ordinary vertices. For this vector both give the same result. On ordinary vertices $E$ is twice the adjacency of their complementary graph, while the apex has coordinate zero and sees sum zero. Thus
$$
 Dv=(-2-t)v,\qquad Ev=(-2-2t)v.
$$
For example $m=5$ gives a 25-vertex graph with a distance eigenvalue less than $1/11$ below $-2$. Taking $m$ arbitrarily large rules out both proposed gaps.

## Controlling a single branch

For the restricted class, use [Definition 2.3](https://arxiv.org/pdf/2611.06981v1#page=4). Start with an independent block and at each step complement the disjoint union of the current graph with a clique of the next size. In the final graph this alternates adding an isolated clique and joining an independent set, ending with a join for length at least two. An even length starts with a clique, an odd length with an independent set.

Here is a direct estimate for this recursion. It also explains why the same constant appears in two different matrices. Fix
$$
 1<s\le(1+\sqrt2)/2,\qquad e=s-1,\qquad c=\sqrt2-1 .
$$
For any intermediate graph $H$ use the scalar
$$
 F(H)=1+\mathbf1^T(-sI-A_H)^{-1}\mathbf1.
$$
We prove along the way that the inverses exist. Adding an isolated clique of size $a$ changes $F$ to $F-a/(a+e)$. Joining an independent set of size $b$ changes it to $F'$ given by
$$
 1/F'=1/F+b/(s-b).
$$
For the latter, solve $(-sI-A)v=d\mathbf1$. If $z$ is the total sum of $v$, each part sees right hand scalar $d_i=d+z-z_i$, where $z_i$ is its own sum. Thus $d_i+z_i=d+z$ and $z_i=(1-1/F_i)(d+z)$. Adding gives the reciprocal rule, since an independent set has $F_i=1-b/s$. With nonzero input fractions and nonzero resulting reciprocal this solution is unique for every $d$, proving invertibility. A disjoint union needs only the two separate inverses.

After each join we claim
$$
 -1<F\le c,\qquad F<0\ \Longrightarrow\ F<-e/s . \tag{1}
$$
The initial independent set in an odd length has $F=1-b/s\le e/s<c$. The clique added next makes $F\le c-1/s\le-c$. In fact after **any** previous bound $F\le c$, adding an isolated clique has this effect, since $1/s\ge2c$.

* For a join starting from $F\le-c$, a singleton gives $1/F'\ge-1/c+1/e\ge1/c$. For $b\ge2$ the reciprocal lies strictly below $-1$ and is at least $-1/c-2/(2-s)>-5$. Hence $-1<F'<-1/5<-e/s$.
* For an even length, the initial clique has $1/F=1+a/e$. At the first join, $1/F'\ge 1+1/e-2/(2-s)>1/c$.

This proves (1) and invertibility at every prefix. For a single independent block the value $F=1-b/s$ is also never $-1$ and, if negative, is less than $-e/s$.

## Excluding Seidel eigenvalues

An eigenvector of $S=J-I-2A$ at $2s-1$ satisfies $(-sI-A)v=-(\mathbf1^Tv)\mathbf1/2$. With the inverse available this requires $F=-1$, excluded above. A negative eigenvalue $-(2s-1)$ is equivalent to the positive one on the complement. For length at least two the complement is the previous $\mathcal C$-graph and a disjoint clique of size $b$. It would require
$$
 F_{\mathrm{previous}}=-e/(b+e),
$$
which is impossible by (1) or the single-block observation. The length-one case is immediate from $S=J-I$. Together with the known exclusion of $(-1,1)$ for cographs ([Li, Wang and Brunetti, as quoted in Theorem 8.1](https://arxiv.org/pdf/2611.06981v1#page=16)), this gives the stated Seidel bound.

The same estimate gives a sharp distance contrast to Q347. For connected $\mathcal C$-graphs of length at least two, $D=J-I+A_{\bar G}$. A distance eigenvalue $-1-s$ would require $F(\bar G)=2$, whereas $F(\bar G)=F_{\mathrm{previous}}-b/(b+e)<1$. Thus $[-(3+\sqrt2)/2,-2)$ is free in this subclass.

## Excluding eccentricity eigenvalues

For the maximum convention the universal vertices induce a block $J-I$, and the rest of $E$ is twice adjacency on the complement restricted to the ordinary vertices. Deleted vertices were isolated in the complement. That complement is a previous $\mathcal C$-graph and a clique, so invertibility above precludes $-2s$.

For comparison [Ashokan and Chithra, Corollary 4.3](https://arxiv.org/pdf/2509.16657v1#page=12) gives the open gap for even length at least four with last block of size at least two, using the minimum convention. The argument also covers that convention in general. When there are no universal vertices the matrices coincide. At length at least three only a final singleton can be universal, because the two preceding blocks contain a nonadjacent pair across every choice of one vertex from each, and the penultimate block misses all earlier vertices. If that singleton occurs, $E$ has bottom block $2A_{\mathrm{previous}}$ and a border of ones with diagonal zero. A Schur complement at $-2s$ would require $-2s=(F_{\mathrm{previous}}-1)/2$, contradicting (1). At length two the graph is a clique of size $a$ joined to an independent block of size $b$. If $b=1$ the graph is complete. Otherwise the minimum-convention quotient has rows $(a-1,b)$ and $(a,2b-2)$. Its trace is nonnegative and its characteristic polynomial at $-2$ is $b(a+2)>0$, so both roots are above $-2$. The remaining eigenvalues are among $-1,-2$. Only connected graphs are considered for distances and eccentricity.

## Why the restricted edges cannot move any further

Let $H$ be the odd-length $\mathcal C$-graph with $2k+1$ singleton blocks, $k\ge3$. Write consecutive coordinates in pairs $p_r,q_r$ followed by one final coordinate zero. Odd positions dominate their predecessors and even positions have no earlier neighbors. Let $h_r=(-1)^r$ with the first and last terms halved. Then $\sum h_r=0$. Set
$$
 (p_r,q_r)=h_r(P,Q),\qquad
 \begin{pmatrix}-1&-1/2\\-1/2&0\end{pmatrix}
 \binom P Q=\mu\binom P Q,\qquad P^2+Q^2=1 .
$$
For any interior pair adjacency gives
$$
 -p_r+\sum_{j<r}q_j=-p_r-q_r/2,\qquad
 \sum_{j>r}p_j=-p_r/2 .
$$
The final coordinate sees sum zero. Only the two end pairs can have a residual, bounded independently of $k$ by the alternating sums. Thus $\|(A_H-\mu I)v\|/\|v\|\to0$, since $\|v\|^2=k-3/2$.

Now take the even-length graph $G=\overline{H\cup K_2}$, adding two zero coordinates. It has no universal vertex. On this vector $E_G$ acts by $2A_H$, $D_G$ by $A_H-I$ and $S_G$ by $I+2A_H$ on the original coordinates and gives zero on the added coordinates. For a real symmetric matrix the distance from a trial value to its spectrum is at most the relative residual, by expansion in an orthonormal eigenbasis. The two values $\mu=(-1\pm\sqrt2)/2$ therefore give Seidel eigenvalues approaching both $\pm\sqrt2$, and the negative choice gives eccentricity eigenvalues approaching $-1-\sqrt2$ and distance eigenvalues approaching $-(3+\sqrt2)/2$. The exclusions proved above ensure the approach is from the permitted sides.

## Replay

[verify.py](verify.py) constructs the graphs by the original complement recursion, tests the two distance limits by exact polynomial identities and checks the gaps on small graphs by sign variations of translated characteristic polynomials. It tests the residual construction in $\mathbb Z[\sqrt2]$. The limiting argument is independent of the finite checks.
