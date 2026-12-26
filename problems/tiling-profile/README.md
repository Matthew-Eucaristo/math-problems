# No atoms in the second-order tiling profile

Xu, Hu, Wang, Wang and Zhu ask about atoms and support in [§12, p. 32 of *Exact Tiling Probabilities for Arbitrary Cardinalities*](https://arxiv.org/pdf/2612.30438v1#page=32). **The limiting law in Theorem 8.3 is atomless for every $m\ge5$.** We also give finite covers converging to its support and a dimension bound. In particular the support is a compact perfect null set for $m=5$ and $m\ge7$. We do not determine the exact dimension or decide whether the support at six has interior.

One oscillation on each finite quotient has a guaranteed nonzero coefficient. After rescaling, this oscillation can still be detected on any fixed positive-measure subset. A flat portion of the profile would make it disappear there.

## Setup and Fourier coefficients

Use the CM profile $F=D_{m,2}$ from (55), on $K=\prod_{q\mid m}\mathbb Z_q$ with Haar probability. Adding the constant of Theorem 8.3 changes neither atoms nor dimension. Transfer to all tiles uses the paper's hypotheses, including its Theorem 1.1. We only use its CM enumeration and mass bounds in the proof below.

Write $m=\prod q^{a_q}$, with $q$ prime. A level list $S$ consists of nonnegative gaps $g_{q,i}$, $1\le i\le a_q$. Write $T_q=a_q+\sum_i g_{q,i}$ and $n=\prod q^{T_q}$. Set
$$
 D_{q,i}=m-m/q^{a_q-i+1},\qquad D_q=m-m/q,\qquad B=m!/m^m .
$$
By the bound in the proof of Proposition 8.2, the mass $\mu_S=m!|\mathcal C_S|/n^m$ of the canonical sets satisfies
$$
 \mu_S\le B\prod_{q,i} q^{-D_{q,i}g_{q,i}},
$$
with equality for a single nonzero gap. Each $D_q>2$. In particular $\sum_S n^2\mu_S$ converges.

Let $F_S$ be the contribution to (55). For a uniform canonical set $C$ at these levels, put $A_C(b)=\sum_{u\in C}e^{2\pi i b u}$. For a nonzero character $b$ of order dividing $n$, Fourier coefficients with negative exponential convention satisfy
$$
 \widehat F_S(b)=
 \frac{\mu_S\big(m-\mathbb E|A_C(b)|^2\big)}{4\sin^2(\pi b)}. \qquad(1)
$$
The coefficient vanishes if the order does not divide $n$. To see (1), set $r=x\bmod n$, $h(u)=n\mathbf1_{u<r}-r$. In twice the elementary symmetric function use $(\sum_{u\in C} h(u))^2-\sum_{u\in C} h(u)^2$. Average over all translates of $C$, which preserves its law. The zero Fourier mode of $h$ is zero. By finite Parseval, each nonzero mode $j/n$ contributes
$$
 \big(\mathbb E|A_C(j/n)|^2-m\big)
 \frac{\sin^2(\pi jr/n)}{\sin^2(\pi j/n)}
$$
to this averaged difference. Extracting the coefficient in $r$ gives (1), including order two where the two exponential terms coincide.

## A coefficient surviving every scale

Take the largest prime $p\mid m$, write $D=D_p$, and let $t>a_p$, $L=t-a_p$, $b_t=1/p^t$. Only $T_p\ge t$ contributes. For $T_p=t$ the order $p^t$ is a selected level. Thus $A_C(b_t)=0$ by the defining cyclotomic condition. The single last gap $g_{p,a_p}=L$ alone gives mass $B p^{-DL}$.

The mass with $T_p>t$ is at most $Bp^{-DL}R$, where
$$
 R=\frac{1}{p^D-1}
 \prod_{i<a_p}\frac1{1-p^{-(D_{p,i}-D)}}
 \prod_{q\ne p,i}\frac1{1-q^{-D_{q,i}}}.
$$
Indeed, fix the earlier $p$ gaps with sum $h$, and sum the last starting at $\max(0,L+1-h)$, bounding its first weight by $p^{-D(L+1-h)}$. All remaining sums are geometric.

We have $(m-1)R<1$. Each factor after the first is at most two, so their product is at most $2^{\sum a_q-1}\le m/2\le D$. If $p\ge3$ then $D\ge4$, and $3^D>2D^2+1$ by induction. If $p=2$, $m$ is a power of two. For $m\ge16$ use $2^D>2D^2+1$ for $D\ge8$. At $m=8$, $(m-1)R=7(4/3)(8/7)/15=32/45$.

Since $|A_C|\le m$, (1) now gives
$$
 \widehat F(b_t)\ge
 \frac{m B p^{-DL}}{4\sin^2(\pi b_t)}
 \big(1-(m-1)R\big)\ge c_m p^{-(D-2)t},\qquad c_m>0. \qquad(2)
$$

## Localization rules out atoms

Write $s_t=p^{-(D-2)t}$ and $H_t=s_t^{-1}\sum_{T_p\ge t} F_S$. These functions are **uniformly bounded**. Indeed $|F_S|\le\binom m2 n^2\mu_S$, and summing as above with each $D_{q,i}$ replaced by $D_{q,i}-2$ and threshold $L$ gives $O_m(s_t)$ before rescaling.

For every fixed nonzero character $b$, represented by a rational modulo one, $\widehat H_t(b_t+b)\to0$. The sine denominator stays bounded away from zero, and the unweighted mass of this tail is $O_m(p^{-Dt})$. In contrast $\widehat H_t(b_t)\ge c_m$ by (2). Consequently for every measurable $E$,
$$
 \int_E H_t(x)\overline{\chi_{b_t}(x)}\,dx
 = |E|\,\widehat H_t(b_t)+o(1).
$$
This follows first for finite character sums in place of the indicator and then by $L^1$ approximation by cylinder functions, using the uniform bound. Here $\chi_b$ denotes the character of frequency $b$.

Suppose $F$ is constant on $E$ of positive measure. Let $P_t$ average over the $p$-coordinate beyond the first $t-1$ digits, leaving all other coordinates fixed. On each such fiber the discarded part $F-s_t H_t$ is constant. Therefore $H_t$ is constant on the portion belonging to $E$. For almost every $x\in E$,
$$
 |H_t(x)-P_tH_t(x)|\le2\sup_j\|H_j\|_\infty(1-P_t\mathbf1_E(x)).
$$
The right side tends to zero in $L^1(E)$ by cylinder approximation. Also $P_t\chi_{b_t}=0$, hence the integral over $E$ with $P_tH_t$ in place of $H_t$ is $o(1)$ by replacing $\mathbf1_E$ with $P_t\mathbf1_E$. The displayed localization identity contradicts (2). This proves atomlessness.

## A support algorithm from the factorization

Continuity and full support of Haar measure imply the support is the whole image, shifted by the constant from Theorem 8.3. It is compact and has no isolated points. Truncate to $T_q<t_q$ simultaneously for all primes and evaluate on the finite quotient of order $\prod q^{t_q-1}$. Around each resulting value take a closed interval of radius
$$
 \binom m2 m^2 B
 \sum_{\exists q:\ T_q\ge t_q}
 \prod_{q,i}q^{-(D_{q,i}-2)g_{q,i}}.
$$
The sum is the full geometric product minus a finite sum. These covers converge in Hausdorff distance, since each center is also within that radius of the image. Taking $t_q$ just large enough that $q^{-(D_q-2)t_q}\le\varepsilon$ makes the radius $O_m(\varepsilon)$ by the same last-gap bound. Thus upper box dimension is at most
$$
 \min\left(1,\ \sum_{q\mid m}\frac1{m-m/q-2}\right).
$$
For $m=5$ the bound is $1/2$. For $7\le m\le11$ direct substitution gives a strict bound below one. For $m\ge12$ use $\log_2 m<m/2-2$ and the fact that there are at most $\log_2 m$ primes. This proves the null-set claim.

## Reproduction

Run `lean -DwarningAsError=true Dominance.lean` with Lean 4.37.1 for the integer dominance estimates, and `python3 -I verify.py` for the exact mass ratios through 1,000. The latter independently enumerates canonical sets for three moduli by polynomial division, checks the cyclic second difference by exact pair counts and samples (1) numerically. The harmonic analysis, localization and dimension arguments are written proofs.
