# One evaluation theorem for 342 empirical series

Simon Plouffe recorded a set of conjectural equalities in September 2025.
Each gives a closed form for the sum of a different sequence weighted by
$1,e^{-\pi},e^{-2\pi},\ldots$. This note treats the 342 pairs in
[cases.json](cases.json). It gives one general proof and 342 exact
substitutions. It makes no claim to be the first proof of these evaluations.
Classical special values occur among them.

## Start with one calculation

Write $q=e^{-\pi}$, $P_d=\prod_{m\ge1}(1-q^{dm})$, $G=\Gamma(3/4)$
and $D=\pi^{1/4}/(\sqrt2 G)$. For example, the coefficients of
[A350642](https://oeis.org/A350642) are defined by $P_2/P_1^4$.
The two product values $P_1=e^{\pi/24}2^{1/8}D$ and $P_2=e^{\pi/12}D$
give

$$
P_2/P_1^4=2 e^{-\pi/12} G^3/\pi^{3/4},
$$

which is the prediction in [A389066](https://oeis.org/A389066).
The remaining cases use the same substitutions, with a few extra product
values. The reader's cards display the generating function, the product
after expansion, and the final common value. The letter U denotes
$1+\sqrt3$ and V denotes $1+\sqrt2$.

## The evaluation theorem

Take integral powers $m_d$ indexed by $1,2,3,4,6,8,12$ with
$m_3=m_{12}$. Suppose the generating function of $b(k)$ is
$C q^a\prod_d P_d^{m_d}$ with its ordinary expansion at zero.
In the table below $R_d=\eta(di/2)/\eta(i)$, in the convention
$\eta(\tau)=e^{\pi i\tau/12}\prod_{n\ge1}(1-e^{2\pi i n\tau})$.
Then

$$
\sum_{k\ge0} b(k)e^{-k\pi}
= C e^{\pi(\sum d m_d/24-a)}D^{\sum m_d}\prod R_d^{m_d}.
$$

All products converge absolutely at this point. The denominator factors
are zero-free in the open unit disk, so the coefficient expansion is
legitimate there. The exponent restriction means only the product
$R_3R_{12}$ is needed.

| Factor | Value |
|---|---|
| $R_1$ | $2^{1/8}$ |
| $R_2$ | $1$ |
| $R_4$ | $2^{-3/8}$ |
| $R_8$ | $2^{-13/16}V^{-1/4}$ |
| $R_6$ | $2^{1/12}3^{-3/8}U^{-1/6}$ |
| $R_3R_{12}$ | $2^{1/12}3^{-3/4}U^{-2/3}$ |

### Derivation of the table

All radicals below are positive. Use the classical Jacobi relations
$\lambda=\theta_2^4/\theta_3^4$, $1-\lambda=\theta_4^4/\theta_3^4$,
$2\eta^3=\theta_2\theta_3\theta_4$ and
$\theta_2(\tau)=2\eta(2\tau)^2/\eta(\tau)$. Here theta's nome is
$e^{\pi i\tau}$. At $i$, inversion gives $\lambda=1/2$. The
lemniscatic value $K(1/\sqrt2)=\Gamma(1/4)^2/(4\sqrt\pi)$ and
$\theta_3(i)^2=2K(1/\sqrt2)/\pi$ give $\eta(i)=D$ by reflection.
The integral value follows directly by putting $t=\sqrt2 x/\sqrt{1+x^2}$
in $K=\int_0^1[(1-t^2)(1-t^2/2)]^{-1/2}dt$, obtaining
$\sqrt2 B(1/4,1/2)/4$.

The same Jacobi relations give
$\eta(2\tau)/\eta(\tau)=2^{-1/3}\lambda^{1/12}(1-\lambda)^{-1/24}$.
Apply this at $i$ and $2i$ using the duplication identity
$\lambda(2i)=((1-1/\sqrt2)/(1+1/\sqrt2))^2=V^{-4}$.
This gives $R_4,R_8$. Inversion gives $R_1=\sqrt2 R_4$.

For the factors of three use the classical level-three modular equation

$$
t=(\eta(\tau)/\eta(3\tau))^{12},\qquad
j(\tau)=(t+27)(t+243)^3/t^3.
$$

Here is one verification of this identity. The eta quotient criterion
for $\Gamma_0(3)$ applies with exponents $12,-12$ (the two weighted
sums are $-24,24$ and the character is trivial). It is nonzero in the
upper half-plane. With $Q=e^{2\pi i\tau}$ its expansion is
$t=Q^{-1}-12+54Q-76Q^2+O(Q^3)$ and inversion gives
$t(-1/(3\tau))=729/t(\tau)$. At infinity the right side is
$Q^{-1}+744+O(Q)$. At the other cusp, after this inversion, it becomes
$(t+27)(t+3)^3/t=Q^{-3}+744+O(Q)$. These match $j(\tau)$ and
$j(3\tau)$ respectively to constant order. The difference is holomorphic
on the compact modular curve, hence constant and zero.

At $i$, $j=1728$ and the polynomial is $(t^2-486t-19683)^2=0$.
Its positive root $243+162\sqrt3$ gives $R_6$.
At $i/2$ and $2i$, $j=66^3$ by inversion and
$j=256(1-\lambda+\lambda^2)^3/(\lambda^2(1-\lambda)^2)$.
The corresponding $t$'s are distinct since
$t=Q^{-1}\prod_{n\ge1}(1+Q^n+Q^{2n})^{-12}$ decreases strictly
with real $Q\in(0,1)$. The polynomial now factors into

$$
\prod_{s=\pm1}
\left(t^2-(143370+s\,82782\sqrt3)t+1909251+s\,1102248\sqrt3\right).
$$

The minus factor has positive coefficients (compare squares), so both
positive roots belong to the plus factor. Their product is
$1909251+1102248\sqrt3=3^9U^8/16$.
Taking the positive twelfth root of
$(R_1R_4/(R_3R_{12}))^{12}$ gives the last row.

## From the source sequences to products

The code reads the referenced OEIS sequence definition stored on each
card. For sums of squares it multiplies one $\phi(q^d)$ for each
independent signed coordinate with weight $d$. For ordered sums of
triangular numbers it multiplies one $\psi(q)$ per nonnegative index.
These are the specified conventions, also checked on initial coefficients.

For the theta cases put
$F(a,b)=\sum_{k\in\mathbb Z} a^{k(k+1)/2} b^{k(k-1)/2}$.
The Jacobi triple product gives the factors
$(1+a(ab)^m)(1+b(ab)^m)(1-(ab)^{m+1})$ for $m\ge0$.
We use $\phi(x)=\theta_3(x)=F(x,x)$, $\theta_4(x)=F(-x,-x)$,
$\psi(x)=F(x,x^3)$, $f(x)=F(x,-x^2)$, $f(a,b)=F(a,b)$,
$\theta_2(x)=2x^{1/4}\psi(x^2)$, and
$\chi(x)=\prod_{m\ge1}(1+x^{2m-1})$. An eta in nome notation
is $x^{1/24}\prod_{m\ge1}(1-x^m)$.

Replace $1+y$ by $(1-y^2)/(1-y)$. The exponent on $(1-q^n)$
from a triple product is periodic. If $|a|=q^A$ and $|b|=q^B$,
the signed progressions repeat with step $s=A+B$ for $ab>0$ and
$s=2(A+B)$ otherwise. Doubling exponents for the plus signs gives
period $2s$. The verifier subtracts multiples of the exponent pattern
of $P_d$ only when $d$ divides $2s$. Equality on this entire period
therefore proves the product conversion for every index. A separate
coefficient test is a safeguard against transcription errors.

## Checking the constants

The verifier uses rational exponents of positive bases and exact signs.
It needs no logarithms or floating-point comparisons. With $H=\Gamma(2/3)$,
reflection, duplication and triplication give

$$
\Gamma(7/12)\Gamma(11/12)=\sqrt2\,3^{-1/4}G^2,
\qquad
\frac{\Gamma(7/12)}{\Gamma(11/12)}
=\frac{4\pi}{U\sqrt3 H^2}.
$$

For the first equation apply triplication at $1/4$. For the second,
duplicate at $1/12$ and $1/6$, then reflect at $1/12$ and $1/3$.
Duplicating at $3/8$ and reflecting at $3/8$ also gives
$\Gamma(7/8)/\Gamma(5/8)=\sqrt V G/(2\sqrt\pi)$.
The extra gamma bases cancel in every accepted equality.
Algebraic sums reduce via $U^2=2(2+\sqrt3)$,
$U(\sqrt3-1)=2$ and $V(\sqrt2-1)=1$.

As a longer example, A389071 uses the coefficients of A385520.
The product is $P_2P_6^3/(P_1P_3P_4P_{12})$. The exponent of $D$
is zero and the exponential cancels because $2+18=1+3+4+12$.
The table yields $2^{5/12}3^{-3/8}U^{1/6}$. The gamma relations
above reduce Plouffe's expression to exactly this value. Václav
Kotešovec also records this simpler value in the entry.

## How to reproduce

Save [verify.py](verify.py) and [cases.json](cases.json) together and run
`python3 -I -B verify.py`. With an OEIS data checkout, append its root path
to the command to check all 684 source entries against the pinned export.
The checker verifies the exact substitutions and the 6,836 initial coefficients.
For a separate numerical check save [decimal_check.py](decimal_check.py) in
the same directory. Run `python3 -I -B decimal_check.py` to compare 52 leading
digits at two precisions. This numerical check is independent of the prefix
coefficients. The classical analytic identities and their use above
are a written proof. No end-to-end Lean certification is claimed.

The original conjectures are by Simon Plouffe. The records include
attribution for each coefficient sequence. Titles, coefficients, digits
and adapted formulas are from the [25 December 2026 OEIS export](https://github.com/oeis/oeisdata/tree/faa633fea89877e0ae9f325dad0f9609bc33431e/seq).
© OEIS Foundation and contributors. This note and its adapted dataset
are available under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
The source labels these equalities empirical. This describes
the snapshot. Priority remains unverified.
