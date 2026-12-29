# When the distance multiplicity reaches the width

**Q352.** [Manna, Mandal and Tura, Open Problem 14.2(ii)](https://arxiv.org/pdf/2611.06981v1#page=22) asks which connected cographs attain the Lou–Lin bound and requests an infinite family. Here is a recursive characterization using only the cotree and one real parameter. It gives examples of **every width $k\ge1$ on $2k+6$ vertices**, all at the same eigenvalue $-3$.

## A construction you can check by hand

Take $k$ disjoint edges. Join three new mutually adjacent vertices to every endpoint. Add one isolated vertex. Finally join two new adjacent vertices to everything. In symbols
$$
 G_k=K_2\vee\bigl(K_1\cup(K_3\vee kK_2)\bigr).
$$
Here $\cup$ denotes disjoint union and $\vee$ adds all cross edges. These operations produce cographs, and the two final vertices ensure connectivity.

Write $D$ for the distance matrix, $A$ for adjacency and $J$ for the all-ones matrix. The diameter is two, so $D=2J-2I-A$. Choose arbitrary real numbers $z_1,\dots,z_k$ with sum $S$. Put the following values on the vertices.

| Part | Per vertex | Total |
| --- | ---: | ---: |
| Edge $i$ | $z_i$ | $2z_i$ |
| Three new neighbors | $S$ | $3S$ |
| Former isolate | $-3S$ | $-3S$ |
| Final pair | $-S/2$ | $-S$ |

The vector $v$ has total $S$. Its neighbor sums in these four parts are $z_i+2S,3S,-S,3S/2$, respectively. Thus $Av=v+2S\mathbf1$, so $Dv=-3v$. The $k$ freely chosen edge coordinates give $k$ independent dimensions. The width is $k$ by the rule below, so this attains the bound. For $k=2$, choosing $(1,-1)$ and $(1,1)$ exhibits the two types of vector, one of sum zero and one of nonzero sum.

The [survey's discussion of earlier sharpness examples](https://arxiv.org/pdf/2611.06981v1#page=15) reports a numerical discrepancy for the multipartite construction attributed to Lou and Lin. The extra dimension here comes from allowing $S\ne0$.

## A test on the tree

Let $G$ be a connected cograph. Use its reduced cotree, the expression tree in which disjoint unions and joins alternate, each internal node has at least two children, and leaves are single vertices. Its width $w$ is the largest size of an antichain for $u\preceq v$ if $N(u)\subseteq N[v]$. At any internal node add the widths of its nonleaf children and replace an empty sum by one. Indeed in a union the nonleaf children are connected, so vertices in different such parts are incomparable. Isolates compare with everyone. Taking complements reverses the order, giving the join rule.

Use a trial real number $t\notin\{0,-1\}$. Compute a number $F$ (possibly $\infty$) and a yes/no mark at each node.

* At each leaf put $F=1+1/t$ and mark yes.
* At a union, call a child exceptional if its $F$ is $\infty$. If any child is exceptional put $F=\infty$. Otherwise put $F=1+\sum_i(F_i-1)$.
* At a join, call a child exceptional if its $F$ is zero. If any child is exceptional put $F=0$. Otherwise put $1/F=1+\sum_i(1/F_i-1)$. Use $1/\infty=0$ and $1/0=\infty$.
* At either operation mark yes if and only if every nonleaf child is marked yes and, when there are at least two nonleaf children, **all** of them are exceptional for that operation.

**Criterion.** Attainment at some $\lambda\notin\{-1,-2\}$ is equivalent to the existence of a trial $t$ for which the root is marked yes and $F=1/2$. Then $\lambda=-2-t$. In particular this is a cotree criterion without multiplicities on either side. It admits a finite exact implementation. For example, carry pairs of polynomials as numerator and denominator of each fraction, splitting off the zero-denominator and zero-numerator cases at each operation before using ordinary fraction arithmetic. The resulting finite Boolean tests on univariate polynomials can be decided by real-root isolation. One must respect the exceptional cases even at removable singularities of intermediate formulas.

## Why it works

On the graph $H$ of a node, study
$$
 (tI-A_H)v=a\mathbf1,\qquad s=\mathbf1^Tv.
$$
The attainable $(a,s)$ form a line. If some kernel vector has nonzero sum, symmetry forces $a=0$ and every $s$ occurs. Otherwise the equation is solvable for every $a$ and all its solutions at that $a$ have the same sum. Let $F=(a+s)/a$ on the line, using $\infty$ when $a=0$. Write $h$ for the dimension at $a=s=0$.

A union shares $a$ across all children. A join shares $a+s$, since on child $i$ the right hand scalar is $a_i=a+s-s_i$. This gives exactly the fraction rules above. If $p$ children are exceptional, then
$$
 h=\sum_i h_i+\max(0,p-1).
$$
Indeed for $a=s=0$, ordinary children have both scalar and sum fixed to zero. Each exceptional child can supply an arbitrary sum, with one relation requiring their total to vanish. No leaf can be exceptional since $t\ne0,-1$.

We claim $h\le w-1$, with equality exactly at the yes marks. This holds at leaves. If there are $r>0$ nonleaf children, induction gives
$$
 h\le w-r+\max(0,p-1)\le w-1 .
$$
Equality requires equality in every child, and for $r\ge2$ it requires $p=r$. With only leaf children $h=0$ and $w=1$ directly. This proves the claim.

At the root, $Dv=(-2-t)v$ exactly when $a=-2s$, since $D=2J-2I-A$ for connected cographs. There are $h$ dimensions with $s=0$ and one further dimension precisely if $F=1/2$. This proves both the bound and its equality criterion.

## Replay

[verify.py](verify.py) compares the tree recursion and the marks with direct distance-matrix nullities and antichain widths for small connected cographs. A separate polynomial gcd check covers the multiplicity bound at all real roots on those graphs. The program also tests the displayed vectors and multiplicity for the family above.
