# Sharp tree Sigma bounds and extremal trees

[Jasem Hamoud, *Sharp Bounds for the Reduced Sigma Index of Trees*, §7, PDF p. 8](https://arxiv.org/pdf/2612.31391v1#page=8) asks for sharp upper bounds on $\sigma(T)=\sum_{uv\in E(T)}(d_u-d_v)^2$ at fixed order and maximum degree, and for the extremizers of the lower-bound problem of [Theorem 4.3, p. 5](https://arxiv.org/pdf/2612.31391v1#page=5) at fixed order and leaf count. We give **exact recursive values and constructions for all inputs**, plus closed bounds below. No priority claim is made.

## A linear upper bound

For $n\ge3$ and maximum degree $D\ge2$,

$$
\sigma\le (n-1)(D-1)^2+(4D-6)\left(1-\frac{n-1}D\right).
$$

This is sharp whenever $n=Db+1$ for an integer $b\ge1$. Start with any tree on $b$ vertices of maximum degree at most $D$, subdivide each edge once and add leaves at the original vertices until each has degree $D$. This gives $b-1$ new middle vertices and $(D-2)b+2$ leaves. For instance $D=4,b=2$ gives two hubs joined via one middle vertex with three leaves per hub.

Indeed for endpoint degrees $1\le y\le x\le D$, the edge contribution is at most

$$
(D-1)^2+(4D-6)(1/x+1/y-1/D-1).
$$

Replacing $1/x$ by $1/D$ can only decrease this bound. After replacement the slack multiplied by $y$ equals

$$
y(D-x)(D+x-2y)+(y-1)(y-2)(2D-y-3).
$$

This is nonnegative since the second term vanishes for $y=1,2$ and is nonnegative for $y\ge3$. The displayed construction uses only tight pairs $(D,1)$ and $(D,2)$. Sum over edges using $\sum(1/x+1/y)=n$.

## Closed minimum when $n\ge2\ell-2$

For $\ell=2$ leaves the tree is a path and the value is 2. For $\ell\ge3$ and $n\ge2\ell-2$ the exact minimum is

$$
2\ell+2\max(0,3\ell-2-n).
$$

Take any tree with $\ell$ leaves and all nonleaves of degree three. Such trees exist by starting with the three-leaf star and repeatedly attaching two leaves to a leaf. Use the remaining $n-2\ell+2$ vertices to subdivide pendant edges, using distinct pendant edges first. All minimizers arise this way.

To see why, call vertices of degree at least three branches. Write $b$ for their number and $e_v=d_v-2$ there. The degree sum gives $\sum e_v=\ell-2$. Total absolute variation $\sum_{uv}|d_u-d_v|$ is the sum of the cut sizes of $\{v:d_v\ge j\}$ over $j\ge2$, by counting levels crossed. Level two contributes $\ell$. At $j\ge3$, a nonempty level $S$ with $c$ induced components contributes $\sum_{v\in S}e_v+2c$ by the forest edge formula. Level three contributes at least $\ell$, with equality precisely for connected branches.

If a degree exceeds three then all higher levels together contribute at least $\sum_v e_v(e_v-1)+2\ge2(\ell-2-b)+2$. On top of the variation each leaf directly adjacent to a branch costs at least two extra units in $\sigma$. At least $\max(0,2\ell+b-n)$ leaves are direct, since each indirect one needs its own degree-two neighbor. This makes the total strictly larger than the claimed minimum if any degree exceeds three.

Otherwise $b=\ell-2$, and the only extras over variation are exactly two per direct leaf. Equality requires connected branches and as many indirect leaves as possible. These are precisely the subdivision rules above.

## Exact recursion for both questions, including irregular orders

For the upper problem root at a vertex of degree $D$, maximize, and allow degrees at most $D$. Ignore leaf counts by setting every leaf counter to zero. For the lower problem root at a leaf, minimize, allow degrees up to $n-1$, and count leaves. Write $I(e)=1$ if counting leaves and $e=1$, and zero otherwise.

Let $F(d,k,s,l)$ be the optimum contribution of an ordered forest of $k$ child subtrees on altogether $s$ vertices with leaf counter $l$, including their edges to a parent of final degree $d$. The parent is outside the forest. $F(d,0,0,0)=0$. All other states with $k=0$ are infeasible, as are negative parameters. For $k\ge1$ take the requested extremum of

$$
F(d,k-1,s-a,l-c)+(d-e)^2+F(e,e-1,a-1,c-I(e))
$$

over $1\le a\le s$, $0\le c\le l$, and allowed degrees $1\le e\le a$, skipping infeasible terms. Empty ranges of feasible terms mean infeasibility. The sharp upper value is $F(D,D,n-1,0)$ and the sharp lower value is $F(1,1,n-1,\ell-1)$.

Indeed the last child has $a$ vertices under it including itself and final degree $e$, so it has exactly $e-1$ children. Cutting it off gives precisely the two smaller states shown. Conversely every such pair of forests can be joined as indicated, realizing the exact score. Induction on $s$ proves the recursion. Keeping every optimizing split and recursively joining all optimizing child choices generates exactly the extremal trees after forgetting order and rooting. There are at most $O(n^4)$ states and $O(n^3)$ trials per state, a polynomial bound independent of the number of extremizers. The recursion supplies values for remaining inputs without a uniform closed expression.

## Verification

Run `python3 verify.py` to compare both recursions with Prüfer enumeration through order ten. Running `lean Sigma.lean` with Lean 4.37.1 checks the edge inequality and numerical lower-bound steps. The forest arguments and recursive characterization are written proofs.
