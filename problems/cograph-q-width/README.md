# How large can a nonlocal signless Laplacian eigenspace be?

**Q353.** [Manna, Mandal and Tura, Open Problem 14.4](https://arxiv.org/pdf/2611.06981v1#page=22) asks for a multiplicity analogue of the adjacency bound for $Q$. Here is a proposed sharp answer. It also gives a sharp companion bound for $D^Q$ on the entire class of connected cographs. The companion bound is an extension of the same question. The other requests about gaps and spectral determination in 14.4 are separate.

Let $w$ be the Dilworth number, the largest number of mutually incomparable vertices under $u\preceq v$ if $N(u)\subseteq N[v]$. For each fixed $w$ the following are the **maximum nonlocal multiplicities** over connected cographs of any order.

| Width $w$ | $Q$ | $D^Q$ |
| --- | ---: | ---: |
| 1 | 1 | 2 |
| 2 | 3 | 3 |
| odd $w\ge3$ | $(3w-1)/2$ | $(3w-1)/2$ |
| even $w\ge4$ | $3w/2-1$ | $3w/2$ |

For example, the first six maxima for $Q$ are $1,3,4,5,7,8$. The proposed width bound already fails at width two.

## What is excluded?

Write $Q=\operatorname{diag}(d)+A$, the degree diagonal plus adjacency. Exclude any value $x$ contributed by differences of twins as in [Proposition 5.1](https://arxiv.org/pdf/2611.06981v1#page=13). Those values are $d$ for a pair of nonadjacent twins of degree $d$ and $d-1$ for adjacent twins of degree $d$. No restriction comes from a singleton. Even if an excluded value also appears elsewhere in the spectrum we skip that whole value.

Every connected cograph has diameter at most two. With $J$ the all-ones matrix and $n$ the order, its distance signless Laplacian satisfies
$$
 D^Q=\operatorname{diag}(D\mathbf1)+D=2(n-2)I+2J-Q.
$$
So for $D^Q$ we exclude $2(n-2)-x$ for those same local $x$. We will compute the multiplicities of $x$ in $Q$ and $Q-2J$.

## The calculation at a node

The reduced cotree of a cograph alternates disjoint union and complete join, has at least two children per internal node, and has vertices as leaves. For a union, any two vertices in different nonsingleton children are incomparable since these children are connected. Isolated leaves compare with everybody. Complementation reverses the preorder and exchanges union with join. Thus at either kind of node, the width is the sum of the widths of its nonsingleton children, with the empty sum replaced by one.

On the current graph $H$ with $n$ vertices, keep the parameter pair $x,t$ where $t=n-2-x$. Consider
$$
 (xI-Q_H)v=a\mathbf1,\qquad s=\mathbf1^Tv,\qquad F=(a+s)/a.
$$
The attainable pairs $(a,s)$ form a line. Indeed if a kernel vector has nonzero sum, symmetry forces $a=0$ and all sums occur. Otherwise the equation is solvable for each $a$, and the sum is fixed by $a$. Use $F=\infty$ for the vertical line $a=0$. Let $h$ be the dimension of the space with $a=s=0$. The multiplicities in $Q$ and $Q-2J$ are respectively
$$
 h+[F=\infty],\qquad h+[F=1/2].
$$
The second test imposes $a=-2s$. If $h>0$ then both $x,t\ge0$, since $Q_H$ and $Q_{\bar H}=(n-2)I+J-Q_H$ are positive semidefinite (their quadratic forms sum $(v_i+v_j)^2$ over edges), and the same zero-sum vector works for both.

At a union, all children use the same $x$ and the same $a$. At a join, child $i$ uses $x_i=x-(n-n_i)$, hence the same $t$, and $a_i+s_i=a+s$ by the cross edges. These shifts also preserve the exclusion of local values, as twins inside a child remain twins. For a leaf $h=0$ and $F=1+1/x$ with the extended-value convention. With $k$ children the rules are

| Operation | Exceptional children | If none are exceptional |
| --- | --- | --- |
| Union | $F_i=\infty$ | $F=\sum F_i-(k-1)$ |
| Join | $F_i=0$ | $1/F=\sum 1/F_i-(k-1)$ |

If there are $p>0$ exceptional children, then $F$ itself is $\infty$ at a union or $0$ at a join. In all cases
$$
 h=\sum h_i+\max(0,p-1).
$$
Indeed the common scalar ($a$ or $a+s$) must vanish if there is an exceptional child. The exceptional children then supply $p$ free sums with one relation to make the total zero. Without an exception all child sums are fixed when that scalar vanishes. This proves the rules including all singular cases.

Complementation replaces $x$ by $t$ and $F$ by $1/F$ and preserves $h$. This follows by sending $(a,s)$ to $(-a-s,s)$.

## Counting the dimensions

We prove three statements simultaneously for graphs of order at least two.

1. For $w=1$, $h\le1$.
2. For $w\ge2$, $h\le\lfloor 3w/2\rfloor-1$.
3. At equality in (1) or at equality in (2) with **even** $w\ge4$, a union has $0<F\le\infty$ and a join has $0\le F<\infty$.

First handle exceptional leaves. At a union these occur for $x=0$. There can be only one such leaf by the local exclusion. Each connected nonsingleton child contributes at most one kernel vector for $Q$, since edge equations $v_i=-v_j$ determine every coordinate from one. The leaf can balance its sum. Therefore $h$ is at most the number of nonsingleton children, at most $w$, and $F=\infty$. Complementation handles a join. If all children are leaves and none is exceptional then $h=0$.

For the other nodes, let $r$ count the nonsingleton children. An exceptional child at a union is itself a join and conversely. By induction each nonsingleton child contributes at most $3w_i/2$ to $h_i+[\text{exceptional}]$. For $w_i=1$ this uses (3), since attaining $h_i=1$ prevents the extra unit.

* If $p>0$, subtracting one gives $h\le 3w/2-1$. The line has the sign required by (3).
* If $p=0$ and $r\ge2$, summing $h_i\le 3w_i/2-1/2$ gives the same bound. Equality in this real inequality forces exactly two children of width one among the nonsingletons, so it cannot occur for even $w\ge4$.
* If $p=0$ and $r=1$, the only nonsingleton child passes on both $h$ and $w$. When (3) is needed, $h>0$. At a union the child has finite $F_i\ge0$ and each leaf adds $1/x>0$, since $x\ge0$ and no leaf is exceptional. There is at least one leaf. The join case follows by complementation.

This proves all three statements. At a connected root of order at least two the operation is join. Thus (3) precludes the extra unit for $Q$ precisely in the two cases where our upper bound needs it. Order one satisfies the bounds directly.

## Witnesses for every width

Here $+$ is disjoint union, $\vee$ is join, and $cK_1$ denotes $c$ isolated vertices. The following arithmetic uses the node rules above. The parameter in each displayed graph is the one shown for that graph, before any further join shifts.

Start with $U=K_1+K_{1,2}$. At $x=0$ it has $w=1,h=1,F=\infty$. Its only twin pair has local value 1. For $b\ge1$ set $V_b=K_b\vee U$. At $x=b$ the parameters are
$$
 w=1,\quad h=1,\quad t=2,\quad F=2/b.
$$
Indeed the $b$ new universal vertices each add $1/t$ to $1/F$. This also gives the width-one examples for both matrices by taking $b=4$.

For $T\ge3$ put $W(b,T)=V_b+(T-2)K_1$. At $x=b$ it has $t=T$, $w=h=1$ and $F=T/b$. Now put
$$
 A=V_4+V_4,\qquad B_r=\bigvee_{i=1}^r A,\qquad r\ge1.
$$
In $A$ the line has $F=1/2+1/2-1=0$ at $x=4$. Consequently $B_r$ has
$$
 n=16r,\quad x=X=16r-12,\quad t=10,\quad
 w=2r,\quad h=3r-1,\quad F=0 .
$$
For $r=1$ this means $A$ itself, which is used only inside connected examples below.

**For $Q$.**

* At width two take the join of two copies of $W(2,4)$. Each has $F=2,t=4$. The join has $1/F=0,h=2$, giving multiplicity **three** at $x=10$ on 16 vertices.
* At even width $2r\ge4$ take $B_r$ itself.
* At odd width $2r+1$ with $r\ge1$ put $T=10+2X$. Join $B_r+2XK_1$ to $W(T/2,T)$. Both sides have $t=T,F=2$. This gives $h=3r,F=\infty$, hence multiplicity $3r+1$.

**For $D^Q$.** Put $T=10+X$. The graph $B_r+XK_1$ has $t=T,F=1$. For even width $2r$ join it to $K_T$, adding $T/T$ to $1/F$. For odd width $2r+1$ join it to $W(2T,T)$, which has $F=1/2$ at the same $t=T$. The two joins give $F=1/2$ and $h=3r-1,3r$ respectively. Convert the target to a distance signless Laplacian value by $2(n-2)-x$.

All the stated values are nonlocal. In each construction new isolated siblings are added at positive $x$, and new universal siblings at positive $t$. Other repeated leaves occur only inside the starting star. Flattening adjacent equal operations (in particular when $B_1$ is used in a union) creates no further leaf pairs.

## Independent checks

[verify.py](verify.py) constructs the adjacency matrices of the witnesses and compares the claimed multiplicities with exact ranks. It also enumerates reduced cotrees, measures width by testing antichains, and checks 404 connected cographs of orders two through eight. In addition to 11,286 integer tests it removes all excluded factors from each of the 808 characteristic polynomials and computes repeated polynomial gcds with derivatives, so the small-graph test covers irrational eigenvalues too. The enumeration is a check on the proof. The bounds for all real spectral parameters follow from the line argument.
