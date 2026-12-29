# No gaps near zero for discounted domination thresholds

**Q338.** Proposed affirmative answer to the second question in [Allagan, Gao and Pereyra, Section 7](https://arxiv.org/pdf/2612.43533v1#page=21). Fix an integer $\Delta\ge3$ and $0<\lambda<1$. On a finite connected simple $\Delta$-regular graph put
$$
J_k(G)=\max_{|S|=k}\min_v\mathbb E_v[\lambda^{T_S}],
\qquad 1\le k<|V(G)|,
$$
where $T_S$ is the hitting time of $S$ by simple random walk. Write $J$ for the set of all these numbers. Then **there is an $\epsilon>0$ with $[0,\epsilon]\subseteq\overline J$**. Closure is essential since there are only countably many finite graphs.

The paper gives intervals at arbitrarily small scales. We use its variable rooted tree and its method of forcing an optimum. Two additional steps make the intervals meet. We change the depth of just one branch at a time, so the variation available on the other branches overwhelms the change. We also change the number of edges between successive layers of the forcing graph to ensure its ranges overlap.

## 1. Which small values can be forced?

Put $\nu=\lambda/\Delta$. For a connected graph $K$ of maximum degree at most $\Delta$ with at least one missing incidence, supply a source at each missing incidence. The support values and their minimum are
$$
x_v=\nu\left(\Delta-\deg_K(v)+\sum_{w\sim_K v}x_w\right),
\qquad m(K)=\min_{v\in K}x_v.
$$
These are the equations of [the source, (19)](https://arxiv.org/pdf/2612.43533v1#page=17). They are a contraction in the maximum norm, preserve the unit cube and are monotone in the boundary data. We first prove that **every sufficiently small $m(K)$ of a finite $K$ belongs to $J$**.

Let $d=1$ for odd $\Delta$ and $d=2$ for even $\Delta$, and put $w=\Delta-d$. Thus $w$ is even and $\Delta\ge2d$. Build a graph with layers $0,\ldots,r$ for $r\ge1$.

* Layer zero has $w$ entrances, each with $\Delta-3$ neighbors in its layer, two distinct children and one missing incidence. All children are different.
* Layers $1,\ldots,r$ each have $2w$ vertices. Between successive positive layers use $d$ disjoint perfect matchings. Inside each positive layer fill the degree to $\Delta$. The required internal degrees are $\Delta-1-d$ in layer one, $\Delta-2d$ in intermediate layers and $\Delta-d$ in the last. For $r=1$ the only positive layer instead has internal degree $\Delta-1$, feasible since $2w\ge\Delta$.
* These degrees are possible. On an even number of vertices use cyclic distance pairs and an antipodal matching if needed. The last layer can be connected since $w\ge2$ is even. In particular the whole graph is connected.

With a boundary input of one at each entrance, the layer-constant vectors are preserved by every update, so uniqueness gives a single value $\phi_i$ per layer. Write $a=\nu^{-1}-\Delta>0$. Reading from the far end, let $C_{-1}=C_0=1$, $C_1=1+a/d$, and
$$
 C_{j+1}=(2+a/d)C_j-C_{j-1}.
$$
For $1\le i\le r$ we have $\phi_i=C_{r-i}\phi_r$. The first two layer equations give (use $\phi_2=\phi_1$ when $r=1$)
$$
 \phi_0=(1+a+d)\phi_1-d\phi_2,\qquad
 1=(3+a)\phi_0-2\phi_1 .
$$
Thus $C_j$ is increasing and $\phi_r<\cdots<\phi_0<1$. Write $m_r=\phi_r$.

Attach a vertex $s$ to all entrances, leaving $d$ free incidences at $s$. If $s$ is a source, the minimum on the layers is $m_r$. If there is no source anywhere in this piece, bounding the outside supports by one gives at $s$ an upper bound
$$
 z_r=\frac{d}{\Delta+a-w\phi_0}.
$$
Indeed a common input $z$ at the entrances scales every $\phi_i$ by $z$. Thus without a source in the piece its minimum is at most $z_r m_r$.

**Forcing.** Whenever $z_rm_r\le m(K)\le m_r$, use $d$ copies of $K$. For each missing incidence in $K$ make a fresh piece as above and join its vertex $s$ to the corresponding vertex in each copy. This is simple, regular and connected. With one source at every $s$ the minimum is $m(K)$. Any improvement with that many sources requires at least one source in each piece and hence leaves every copy of $K$ empty of sources. Even boundary values one cannot then improve $m(K)$. This is the argument of [Lemma 6.3](https://arxiv.org/pdf/2612.43533v1#page=20), with the new layer counts.

**Overlap, including the endpoints.** Write $P_r=\phi_0/m_r$ and $D_r=1/m_r$. Then
$$
 P_r=(1+a)C_{r-1}+d(C_{r-1}-C_{r-2}),\qquad
 D_r=(3+a)P_r-2C_{r-1}.
$$
Both sequences satisfy the same recurrence as $C$, starting at $P_0=1$, $D_0=1+a$ (algebraic initial values). In particular $D_1=1+4a+a^2>D_0$, so $D_r$ increases without bound. The identity
$P_{r-1}=C_{r-2}+d(C_{r-1}-C_{r-2})$ follows from the recurrence, also at $r=1$ by the initial values. Thus
$$
 D_{r-1}-P_r=(2d-1+a(d-1))(C_{r-1}-C_{r-2})\ge0.
$$
Now compare the lower endpoint at $r$ with the upper endpoint at $r+1$. Using the recurrence for $D$ gives
$$
 (\Delta+a)D_r-wP_r-dD_{r+1}
 =(\Delta-2d)(D_r-P_r)+d(D_{r-1}-P_r)\ge0.
$$
Here $D_r>P_r$ since $\phi_0<1$. Hence $z_rm_r\le m_{r+1}<m_r$. The forcing intervals together cover **every** value in $(0,1/(1+4a+a^2)]$. When $\Delta=4$ and $r=1$ the two intervals just touch, which is why the non-strict lower endpoint matters.

## 2. Changing one branch at a time

By [Lemma 6.2 of the paper](https://arxiv.org/pdf/2612.43533v1#page=17) we have rooted trees, joined to a parent with value $x$, whose root responds by
$$
 f_t(x)=\pi x+t,\qquad t\in[t_0,t_1],\quad t_1>t_0.
$$
The slope is fixed and lies in $[0,\lambda]$. The responses are limits of finite truncations. All vertex values in these trees and truncations are bounded below by a common $c>0$ for all parent values in $[0,1]$. This is the only interval-existence input from that paper.

We also allow one extra level before such a tree. Put a new vertex at the input and attach $\Delta-1$ copies of the tree to it. Solving at the new vertex gives
$$
 g_t(x)=\frac{\nu x+\nu(\Delta-1)t}{1-\nu(\Delta-1)\pi}.
$$
Both responses lie in $[0,1]$ on the unit interval and have slopes in $[0,\lambda]$ by first hitting the parent. The new vertex has value at least $\nu(\Delta-1)c$. Fix a common positive lower bound $c_*$ for both kinds of attached trees, including truncations. Increasing $t$ from $t_0$ to $t_1$ at a fixed parent increases either response by at least $\delta=\nu(\Delta-1)(t_1-t_0)>0$.

Build the first $n$ levels of a full rooted tree, with root degree $\Delta$ and $\Delta-1$ children per nonroot vertex. Call levels $0,\ldots,n-1$ the core. Each outgoing edge to depth $n$ is a slot. Choose $f$ or $g$ independently at each slot, with the **same** $t$ at all slots. Call the choice $A$. The root has support at most $\lambda^n$, by stopping when the walk first leaves the core. For large $n$ the minimum $m_A(t)$ is attained in the core since $\lambda^n<c_*$. This applies also to every finite truncation.

For fixed $A$ this minimum varies continuously with $t$, by solving the finite core equations and taking the least of finitely many continuous functions. Every value in its closed image interval is a limit of finite minima. Indeed at a fixed $t$ the finitely many affine responses converge uniformly on $[0,1]$ by convergence at the two endpoints, and all the core systems have contraction constant at most $\lambda$.

## 3. A bound on the influence of one slot

For a vertex $v$ at depth $j$ in the core let $L=n-j$. For every choice of attachments,
$$
 x_v\ge c_*\nu^L
$$
by following a descending path. At a minimizing vertex we have $c_*\nu^L\le\lambda^n$. Hence $L$ tends to infinity uniformly over all minimizers as $n$ grows.

Eliminate the attachments. The core matrix $B$ of the update has entries $\nu$ on core edges and gains $\nu$ times each slot's response slope on the parent diagonal. Its row sums are at most $\lambda$. For a slot $s$ with parent $u_s$ put
$$
 W_s(v)=[(I-B)^{-1}\nu e_{u_s}]_v,\qquad H(v)=\sum_s W_s^{(0)}(v),
$$
Here a superscript means using that same slope at **all** slots. By the nonnegative geometric series,
$W_s^{(0)}\le W_s\le W_s^{(\lambda)}$.

The vector $H$ solves the core problem with all exit values one. For the sum of the upper weights each exit uses the affine rule $x\mapsto1+\lambda x$. The constant vector $1/(1-\lambda)$ is a supersolution, so each such exit value is at most $1/(1-\lambda)$. By comparison,
$$
 H(v)\le\sum_s W_s(v),\qquad \sum_s W_s^{(\lambda)}(v)\le H(v)/(1-\lambda).
$$
For the upper weights, symmetries fixing the root and $v$ give at least $(\Delta-1)^L$ slots of equal weight to any specified slot. Below $v$ this follows by permuting descendants. Otherwise the path to the slot branches off at an ancestor of depth $i<j$, and even in that one side branch there are $(\Delta-1)^{n-i-1}$ slots. Thus
$$
 W_s(v)\le\frac{H(v)}{(1-\lambda)(\Delta-1)^L}.
$$

Now take choices $A,D$ differing in just one slot $s$. Subtract the core equations at $(D,t_1)$ and $(A,t_0)$, using the matrix for $D$. The right-hand perturbations are the differences of the two responses **at the old parent values**. They are at least $\delta$ at unchanged slots and at least $-1$ at $s$. Therefore
$$
 x_v(D,t_1)-x_v(A,t_0)\ge
 H(v)\left(\delta-\frac{1+\delta}{(1-\lambda)(\Delta-1)^L}\right).
$$
At a minimizer for $(D,t_1)$ the bracket is positive for all sufficiently large $n$, uniformly in both choices. Thus $m_D(t_1)>m_A(t_0)$. Interchanging the choices gives the other inequality. The two image intervals overlap.

## 4. Joining all the scales

Start with only $f$ slots at depth $n$ and change them to $g$ one by one. Consecutive intervals overlap. The all-$g$ configuration is exactly the all-$f$ configuration one level deeper, with the same parameter. Hence the union over all sufficiently large depths is an interval of positive values approaching zero. Take the starting depth large enough that $\lambda^n\le m_1$. Every finite truncation then has a forced minimum by part 1, and its graph has missing incidences since it is a finite tree. All values in the interval belong to $\overline J$ by passage to the limit. Closing at zero proves the claim.

## Verification

Run [verify.py](verify.py) with Python 3.10 or newer and assertions enabled. It compares exact discounted equations on explicit graphs with the layer formulas, checks the range overlap for sampled parameters and compares individual influences with the orbit bound on finite cores. It also tests the forcing argument by comparing every placement of one source in the degree-three examples and every pair in the degree-four examples. The limiting argument is written and depends on the cited tree lemma. The finite checks alone do not imply the interval theorem.
