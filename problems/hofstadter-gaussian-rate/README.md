# A quantitative Gaussian limit for edited Hofstadter words

**Answer to [the first question in §10](https://arxiv.org/pdf/2612.25513v1#page=40).** For every fixed seed in Marco Mantovanelli's positive single-edit family, both uniform errors in [Theorem 7.3](https://arxiv.org/pdf/2612.25513v1#page=27) are
$O(\log^2(k+2)/k)$, with $k=2j$ for the odd words and $k=2j+1$ for the even words. In particular $3/4$ is an admissible power exponent in the half-step index. The constant may depend on the seed. No optimality is asserted.

The delicate part is near the tips. A fixed interior lower bound gives no control over a shrinking interval. Start a small sine wave **at the first scale that resolves its width**. Then use two copies of a slightly widened Gaussian. A vertical shift makes the lower copy negative at both tips, so we only have to compare it where it is smooth and positive.

## What is being scaled?

A zero moves the height $h$ up one unit and a one moves it down one. Interpolate linearly. On a nonempty Dyck word $P$ (nonnegative heights, final height zero), $T_0$ reads the tapes $(P1,P^-)$ starting on tape zero, where $P^-$ drops the last one. $T_1$ reads $(P,P)$ starting on tape one. Each bit emitted selects the next tape. In $E(T_0(P))$ insert a zero just before the output of the extra one on tape zero, then append a one.

Here are the two half-steps of each [boundary map](https://arxiv.org/pdf/2612.25513v1#page=22). The slice drops two initial letters. In A and S the seed must begin with 01.

| Map | Intermediate word $Q$ | Next full word | Initial clock $\Lambda_0$ |
| --- | --- | --- | --- |
| A | $T_0(P)[2:]$ | $01\,T_1(Q)$ | $N_0-2/3$ |
| B | $E(T_0(P))$ | $T_1(Q)$ | $N_0+4/3$ |
| S | $E(T_0(P))[2:]$ | $01\,T_1(Q)$ | $N_0+2/3$ |

Write $V_j$ for the word after $j$ half-steps and $N_j$ for its length. With $\Phi,\phi$ the standard normal distribution and density, put $J=\phi\circ\Phi^{-1}$, extended by zero at 0 and 1. We prove

$$
\sup_{0\le x\le1}\left|\sqrt{k}\,h_{V_k}(N_k x)/N_k-J(x)\right|
=O(\log^2(k+2)/k).
$$

We also include the ordinary alternating maps, starting in either phase with $\Lambda_0=N_0$.

## Inputs from the paper

Set $\Lambda_j=2^j\Lambda_0$ and $u_j(x)=h_{V_j}(\Lambda_j x)/\Lambda_j$ on the actual path, extended by zero. We use these facts from [§§7.2–7.3](https://arxiv.org/pdf/2612.25513v1#page=23), and [Lemma 2.3](https://arxiv.org/pdf/2612.25513v1#page=8) for ordinary words.

* $|N_j-\Lambda_j|<2$. After a fixed number of steps all internal integer heights are at least one, except possibly at position two.
* At a child grid point $x=t/(2\Lambda)$ with $\Lambda=\Lambda_j$, put $y=u_{j+1}(x)$. By (7.5),
$$
y=\tfrac12\{u_j(x+y+e_+)+u_j(x-y+e_-)\}+r/(2\Lambda),
\qquad |e_\pm|\le3/\Lambda,\quad 0\le r\le1 .
$$
  The arguments are parent grid points. An appended parent one can give the exceptional value $-1/\Lambda$ one step past the path. The newly attached initial 01 and terminal endpoint can be handled separately. Their heights are at most $1/(2\Lambda)$ and their distance to 0 or 1 is at most $2/\Lambda$. For ordinary steps the same identity follows directly from the [tape counts (2.3)](https://arxiv.org/pdf/2612.25513v1#page=5) with $r=0$.

## A lower bound at every resolved scale

Fix the final index $k$ large, put $\eta=k^{-2}$ and $K=\lceil5\log_2 k\rceil$. We claim that at every level-$K$ grid point $x$ with $R=\min(x,1-x)\ge\eta$,

$$
u_K(x)\ge cR/\sqrt K
$$

with $c>0$ independent of $k,x$. Take a fixed large $C$ (at least 200, increased for the seed) so the first $j_0$ with $\Lambda_{j_0}\ge C/R$ is past the positivity transient and positive. Then $\Lambda_{j_0}<2C/R$ and $j_0\le K$ for large $k$.

Start with an interval centered on $x$ of width $w=R$ and amplitude $\alpha=1/\Lambda_{j_0}$. On that interval the grid heights dominate $\alpha\sin(\pi(z-l)/w)$, where $l$ is the left end. In each step shrink both ends by $\delta=3/\Lambda_j$ as in (7.6), setting

$$
l'=l+\delta,\qquad w'=w-2\delta,\qquad
\alpha'=\alpha(w'/w)\cos(\pi(\alpha+\delta)/w).
$$

The total shrink per side is at most $6R/C$, so $w\ge R/2$, and $\alpha$ stays positive and at most $R/C$. If comparison fails at a child grid point $z$ in the new interval, its height $y$ is below $\alpha$. The parent arguments are within $4R/C$ of $z$, safely inside the path. On either side of the old interval the continued sine is nonpositive for another width, so it still bounds those parent heights from below.

Write $m=(e_++e_-)/2$, $d=(e_+-e_-)/2$. The average of the two sines, including amplitude, is

$$
\alpha\sin(\pi(z+m-l)/w)\cos(\pi(y+d)/w).
$$

The cosine is at least the one in the update. The sine is at least $(w'/w)\sin(\pi(z-l')/w')$ by concavity, since its normalized argument is a convex combination of $(z-l')/w'$ and $(\delta+m)/(2\delta)$ with first weight $w'/w$. As $r\ge0$ this contradicts failure.

To keep the constant uniform, write $\beta=(w/\alpha)^2$. The bound $\sec^2 t\le1+C_1t^2$ for $|t|\le1/2$ gives

$$
\beta'\le(1+C_2(\delta/R)^2)\beta+C_2 .
$$

Initially $\beta<4C^2$, and $\sum(\delta/R)^2\le12/C^2$ by doubling. Iterating gives $\beta_K=O(K)$, since the product of the multipliers is bounded. Evaluating at the center proves the claim.

## Two smooth comparisons

Work on $[-\eta/2,1+\eta/2]$ with

$$
F(x)=(1+2\eta)J((x+\eta)/(1+2\eta)),\qquad H(x)=F(x)-F(\eta).
$$

Then $F''=-1/F$, $c_1\eta\le F\le1$ and $|F'|\le M$ for some $M\ge1$ of order $\sqrt{\log k}$. Indeed $J'=-\Phi^{-1}$, and the smaller tail probability is at least $\eta/4$, so the Gaussian tail bound $e^{-t^2/2}$ suffices. Concavity gives $J(t)\ge 2J(1/2)\min(t,1-t)$. Also $J(t)\le\sqrt{t(1-t)}$ by Cauchy–Schwarz applied to the covariance of a normal variable and its lower-tail indicator. Concavity and symmetry now give $|J(t)-J(s)|\le\sqrt{|t-s|}$. Thus $F=J+O(1/k)$ on $[0,1]$, and $F(\eta)=O(1/k)$. The positive set of $H$ is $(\eta,1-\eta)$.

Use separate numbers $D,\rho$ for each comparison. Write $a=D^{-1/2}$, $D'=D+s$, $b=(D')^{-1/2}$. At level $j$ the upper bound is $a(F+\rho)$ and the lower bound is $a(H-\rho)$, each on all actual grid points. Start both buffers $\rho$ at zero and use

| Bound | $D$ at $K$ | Increment $s$ |
| --- | --- | --- |
| Upper | $1/16$ | $D/(D+1)$ |
| Lower | $C_0 K M^2$ | $1+100 M^2/D$ |

At $K$, $4F$ dominates the tent $\min(x,N_K/\Lambda_K-x)$ by the chord bound and $2/\Lambda_K<\eta$. The lower bound holds by the resolved-scale estimate since $H\le MR$ on its positive set. Take $C_0\ge\max(1000,c^{-2})$.

At every step raise each buffer by $\Delta=(6M+2\sqrt{D'})/\Lambda$. Then $b\Delta\ge3aM/\Lambda+1/(2\Lambda)$ because $a/b\le2$. This covers the shifted evaluations and the additive correction. Both clocks stay $O(k)$ up to step $k$. From $K$ onward the enlarged domain covers the path, exceptional parent points and the unshifted arguments $x\pm y$ by (7.5). The exceptional child endpoints and prefix satisfy the upper bound since $bF\gtrsim\eta/\sqrt k\gg1/\Lambda_K$ and the lower bound since $H\le0$ there.

For a function $h$, denote its symmetric mean at $x\pm y$ by $A_y h$. The identity
$$
A_y F=F(x)-\int_0^y(y-t) A_t(1/F)\,dt
$$
will control both comparisons.

**Upper.** Put $h=F+\rho$. Suppose $y>b(h(x)+\Delta)$. The exceptional negative parent value is harmless for this upper estimate. Since $1/F$ is convex,

$$
A_y h\le h(x)-y^2/(2F(x))\le h(x)(1-b^2/2)\le (b/a)h(x).
$$

Indeed $1-b/a=s/[D'(1+b/a)]$ and $s\le b/a$ since $D'\le D+1$. Now (7.5) gives $y\le a A_y h+b\Delta$, a contradiction.

**Lower.** Put $h=H-\rho$ and suppose $y<b(h(x)-\Delta)$. Then $h(x)>0$, $y\le bF(x)$, and $y\le bMR$ with $bM<1/2$. This keeps the shifted parent arguments strictly inside the path since $R>\eta$. Throughout $[x-y,x+y]$, the function $F$ is at least $F(x)/2$. Hence
$$
(1/F)''=(1+2(F')^2)/F^3\le24M^2/F(x)^3 .
$$
Taylor's inequality gives $A_t(1/F)\le (1+12 M^2 b^2)/F(x)$ for $0\le t\le y$. Integrating,

$$
A_y h\ge h(x)-\frac{y^2}{2F(x)}(1+12M^2 b^2)
\ge h(x)\left(1-\tfrac{b^2}2(1+12M^2 b^2)\right)\ge (b/a)h(x).
$$

Here $0<h(x)\le F(x)$ and $1-b/a\ge s/(2D')$ with $s\ge1+12M^2b^2$. Thus $y\ge a A_y h-b\Delta$, again a contradiction.

## Reading off the rate

The upper clock grows by at least $1/17$ each step, so the sum of its deficits $1/(D+1)$ is $O(\log k)$. The lower clock grows by at least one, so the sum of its excesses is $O(M^2\log k)$. Including initialization at $K$, both end at $k+O(\log^2 k)$. Each final buffer is $O((M+\sqrt k)/\Lambda_K)$ by geometric summation. Multiplication by $\sqrt k$ therefore leaves error $O(\log^2 k/k)$ on the grid in $[0,1]$. Every point of $[0,1]$ is within $3/\Lambda_k$ of such a grid point. The unit Lipschitz bound for $u_k$ and the square-root modulus of $J$ make interpolation negligible. Replacing $\Lambda_k$ by $N_k$ in both places costs $O(\sqrt k/\Lambda_k)$ by the same slope bound.

Finally apply [the decomposition in Theorem 7.3](https://arxiv.org/pdf/2612.25513v1#page=27). The first, last and lone groups use A, B and S respectively, and interior groups use alternating ordinary maps after sign correction. For fixed positive limiting widths $\rho_i$ and left ends $B_i$ the target on each interval is $(-1)^i\rho_i J((x-B_i)/\rho_i)$. For instance the paper's changed three-arch example uses widths $7/17,6/17,4/17$. Using the old thirds would misplace the first join by $4/51$.

Finite widths and joins differ by $O(4^{-j})$ at full step $j$. Extend each arch by zero before summing. The square-root modulus then bounds the resulting profile error by $O(2^{-j})$, including across moving joins. At the intermediate step the balanced word is $W_j[2:]1$, so the bounded index, length and height changes in restoring $W_j$ cost only $O(\sqrt{2j+1}/|W_j|)$. This proves the claimed rate for both words.

The same bound applies to the [normalized residue rows (7.12) and (7.13)](https://arxiv.org/pdf/2612.25513v1#page=28) with their prescribed signs. In the paper's reduction the clock shifts cost $O(j)$ in unscaled heights (use the unit slope for the floor and index shifts). Even after multiplication by $\sqrt{2j+1}$ this is negligible compared with the exponentially growing block length.

## Reproduction and scope

Run `python3 -I -B verify.py`. The finite checks compare tape reading with run expansion, verify the grid identity with integer arithmetic and illustrate the scaled error. The rate follows from the written comparison proof using the cited structural results. Numerical values do not certify an asymptotic bound or priority.

Run `lean Tape.lean` with Lean 4.37.1. It certifies the head counts for any binary output run, the grid-shift bounds given the edit and height accounting, and the clock algebra given the length formulas. The Gaussian comparison itself is a written proof.
