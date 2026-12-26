# Joint law of the Frobenius and genus drops

[Yangbiao Zhou, *The Decrease in the Frobenius Number after Adjoining a Gap*, arXiv:2612.38981v1, p. 15](https://arxiv.org/pdf/2612.38981v1#page=15) asks for higher moments and the joint variation with genus. Here is a joint distribution with an explicit finite-sample error, formulas for all mixed moments and a closed form for the mean genus drop.

Let $2\le a<b$ be coprime. Choose a gap $c$ uniformly from the positive integers outside $\langle a,b\rangle$. Write $F,g$ for the largest gap and number of gaps after adjoining $c$, taking $F=-1$ if none remain. Put

$$
D=\frac{ab-a-b-F}{ab},\qquad J=\frac{(a-1)(b-1)-2g}{ab}.
$$

Thus $J$ scales the genus decrease by $2/(ab)$. Both variables are in $[0,1]$.

## The joint law

Choose ordered coprime positive integers $r,s$ with probability $2/(rsq^2)$, where $q=r+s$. Independently choose $U,V$ uniform on the unit square. Set

$$
d=\frac{(r-1)(s-1)}{rs},\quad
\alpha=\frac{s-1}{rq},\quad \beta=\frac{r-1}{sq},\quad
L=d+\alpha U+\beta V.
$$

Then the limiting pair, as $a$ tends to infinity, is

$$
(D_*,J_*)=\left(L+\frac{\min(U,V)}q,\ L+\frac{UV}q\right).
$$

The joint CDF differs from the finite one by at most $2/a+2/b$, uniformly in both thresholds. At every finite grid point the same two formulas hold with the paper's Farey coordinates. In particular $J\le D$, with equality exactly when $U=1$ or $V=1$.

### The finite identity

Use the source's Lemmas 2.1–2.2 and Proposition 2.3. The gap is uniquely $c=aj-bi$ with $0<x=i/a<y=j/b<1$. If the least-denominator fraction in $[x,y]$ has Farey parents $\ell/r$ and $h/s$, put $U=q(rx-\ell)$ and $V=q(h-sy)$. The paper gives $D$ above. Its Apéry representatives modulo $c$ are the weights $ua+vb$ in an $A\times B$ rectangle starting at the origin minus its upper right $W\times Z$ corner, where

$$
A=rj-\ell b,\quad B=ha-si,\quad W=hb-sj,\quad Z=ri-\ell a.
$$

We have $AB-WZ=c$, $(A-W)a+(B-Z)b=qc$, $qZ=aU$ and $qW=bV$. The full rectangle has mean weight $((A-1)a+(B-1)b)/2$. The deleted corner has mean greater by $qc/2$, by averaging its extreme coordinates. Hence the sum $S$ of the Apéry representatives satisfies

$$
2S=c(Aa+Bb-a-b-qWZ).
$$

In residue $t\in\{0,\ldots,c-1\}$ the representative $w_t$ leaves $(w_t-t)/c$ gaps. Summing gives $2g=2S/c-c+1$. It follows that

$$
abJ=ab-Aa-Bb+c+qWZ.
$$

Compare with the paper's (2.8), which gives $abD=ab-Aa-Bb+c+\min(Wa,Zb)$. Subtraction gives $D-J=(\min(U,V)-UV)/q$, as claimed.

### Uniform error

The paper's Farey rectangles partition the open triangle $0<x<y<1$. They have area $1/(rsq^2)$ and map affinely onto the unit square up to null boundaries. Normalized area therefore gives the stated mixture, including the probabilities summing to one.

If $[x',y']\subseteq[x,y]$ on the same grid, then $c-c'$ is a nonnegative combination of $a,b$. Thus $\langle a,b,c\rangle\subseteq\langle a,b,c'\rangle$. Both drops increase weakly when the interval shrinks. This also holds at real endpoints by rounding the left endpoints down to multiples of $1/m$ and the right ones up to multiples of $1/(m+1)$. For sufficiently large $m$ the rounded points stay in their own Farey rectangles, since the mediant stays inside and the parents remain strictly outside. Pass to the limit in each formula.

Consequently every joint sublevel set inside the triangle has initial horizontal sections and terminal vertical sections. Replacing the uniform measure on $(0,1)$ by the uniform measure on $1/n,\ldots,(n-1)/n$ changes any interval of these kinds by at most $1/n$, with either endpoint convention. Replace the two coordinates successively, then condition on the triangle, which has probability $1/2$ in both models by symmetry and coprimality. This proves the error estimate.

## All mixed moments

For nonnegative integers $m,n$, define the linear functional $I$ on polynomials by

$$
I(u^i v^j)=\frac{1}{(i+1)(i+j+2)}.
$$

This integrates over $0\le u\le v\le1$. Write $P_{A,B}=d+Au+Bv$. The joint moment is

$$
\mathbb E[D_*^mJ_*^n]
=\sum_{(r,s)=1}\frac{2}{rsq^2}
\sum_{(A,B)} I\!\left[(P_{A,B}+u/q)^m(P_{A,B}+uv/q)^n\right],
$$

where the inner sum uses both $(\alpha,\beta)$ and $(\beta,\alpha)$ even when equal. This follows by exchanging the coordinates on the second triangle. All terms are nonnegative. Truncating at $q\le Q$ has error at most one minus the accumulated rectangle probability. The same grid error $2/a+2/b$ applies to each moment because the product $D^mJ^n$ increases weakly when the interval shrinks. Its sublevels have the initial and terminal sections used above. Integrate their CDF error over $[0,1]$.

For example, on the rectangle $r=s=1$ the conditional second moments are $1/24$ and $1/36$. For the unconditional first moments, the mean of $\min(U,V)-UV$ is $1/3-1/4=1/12$. With $P=\zeta(2)\zeta(3)$, Zhou's Lemma 4.1 and Theorem 1.2 give

$$
\mathbb E[D_*-J_*]
=\frac{T(1,1,3)}{6\zeta(5)}
=\frac{4\zeta(5)-2P}{6\zeta(5)},\qquad
\mathbb E[J_*]=\frac{P}{\zeta(5)}-\frac53.
$$

Here $T(1,1,3)=\sum_{r,s\ge1}1/(rs(r+s)^3)$, and factoring out the common divisor gives the factor $1/\zeta(5)$.

## Verification scope

[Genus.lean](Genus.lean) sums the actual rectangular weights, proves the finite genus formula and the discrepancy from the Apéry identity and source L-shape relations, and checks the equality criterion. The Farey correspondence, limiting argument and integration are written mathematics. Run with Lean 4.37.1 and Python 3.10 or later.

```sh
lean -DwarningAsError=true Genus.lean
python3 verify.py
```

[verify.py](verify.py) constructs the semigroups independently by reachability. It compares both exact drops for 37,942 gaps with $b\le32$, including 5,478 equality cases. It also computes rational enclosures for the first and second moments at cutoff 100, including $0.108058\le\mathbb E[D_*J_*]\le0.108816$.
