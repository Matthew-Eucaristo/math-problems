# Missing integers in every residue class

[Gitartha Kalita and Manjil P. Saikia, arXiv:2612.30858v1, §6](https://arxiv.org/abs/2612.30858v1) suggest studying the total number of missing integers modulo $h>2$. We give an exact divisibility test for every residue, and a formula for the next bit as well. This answers that direction for the first two potentially nonzero binary digits. The separate Conjecture 6.1 has a proof in [arXiv:2612.39719](https://arxiv.org/abs/2612.39719).

## Two congruences

In an overpartition the first occurrence of each distinct part may be overlined. Count one missing integer for each positive integer below the largest part that is absent. The empty overpartition contributes zero. Write $N_{k,h}(n,j)$ for the number of ordered $k$-tuples of overpartitions of total weight $n$ whose **sum** of missing counts is $j\pmod h$. Take $k,n\ge1$ and $h\ge 1$, and put $2^\alpha\Vert k$.

Work over the ring $\mathbb Z[w]/(w^h-1)$ in a formal variable $q$. Let

$$
D=\sum_{x,t\ge1}w^{x-1}q^{tx},\qquad
E=\sum_{x>y\ge1}\ \sum_{t,u\ge1} w^{x-2}q^{tx+uy}.
$$

For a series $P$, write $[P]$ for the coefficient of $q^n w^j$ after reducing exponents of $w$ modulo $h$. Write $D_a=D(q^a,w^a)$. In particular $[D_a]$ counts positive divisors $x$ of $n/a$ with $a(x-1)\equiv j\pmod h$, and is zero if $a\nmid n$.

**First bit.** Every count is divisible by $2^{\alpha+1}$. The valuation is exactly $\alpha+1$ if and only if

$$
[D]+\mathbf 1_{2\mid k}[D_2]\quad\text{is odd}.
$$

For instance, at $n=6$, $h=3$ and $k=4$, the four divisors $1,2,3,6$ give counts $(1,1,2)$ and doubling the labels from divisors of three adds $(1,1,0)$. All three counts are therefore divisible by 16.

**Two bits.** More precisely,

$$
N_{k,h}(n,j)\equiv
2k[D]+4k[E]+2k(k-1)[D^2]+4k\mathbf 1_{4\mid k}[D_4]
\pmod{2^{\alpha+3}}.
$$

No division by $h$ is required, including when $h$ is even.

## Proof

Let $A$ be the full one-colour generating series. An ordinary partition with largest part $x$ and $d$ distinct sizes contributes $2^d w^{x-d}$ times its weight monomial. Grouping by $d=1,2,\ge3$ gives $A=1+2B$ with $B=D+2E+4T$ for an integral series $T$.

We first show that modulo $2^{\alpha+3}$,

$$
(1+2B)^k\equiv 1+2kB+2k(k-1)B^2+4k\mathbf1_{4\mid k}B^4.
$$

For odd $k$ use the binomial expansion through degree two. For $k=2u$ with $u$ odd, expand $(1+4(B+B^2))^u$ modulo 16. The quadratic coefficient $4u$ agrees with $4u(2u-1)$ since $u$ is odd.

For $k=4u2^t$ with $u$ odd use

$$
(1+2B)^4=1+8C,\qquad C=B+3B^2+4B^3+2B^4.
$$

We have $(1+8C)^{u2^t}\equiv 1+8u2^t C\pmod{32\cdot 2^t}$, first by the binomial theorem at $t=0$ and then by squaring. In $C$ the coefficient 3 may be replaced by $k-1$ modulo four, proving the claim.

Substitute $B=D+2E+4T$. In the linear term keep $D+2E$, in the quadratic term use $B^2\equiv D^2\pmod4$, and in the quartic term use $B^4\equiv D^4\equiv D_4\pmod2$ by squaring twice in characteristic two. The omitted terms are multiples of $2^{\alpha+3}$. This gives the two-bit formula. Dividing it by $2^{\alpha+1}$ and reducing modulo two, the surviving coefficient is $[D]+\mathbf1_{2\mid k}[D^2]$ since $k/2^\alpha$ is odd. Now $D^2\equiv D_2\pmod2$, proving the test.

## Verification scope

[Residues.lean](Residues.lean) checks the three exponent cases and the substitution in an arbitrary commutative ring by constructing explicit error multiples. The overpartition interpretation and the characteristic-two coefficient extractions are written above. [verify.py](verify.py) independently enumerates ordinary partitions, weights the choices of overlines, and convolves colours. Direct divisor sums agree with both formulas on all 29,952 residues for $1\le n\le18$, $1\le k\le32$ and $3\le h\le10$.

Run with Lean 4.37.1 and Python 3.10 or later.

```sh
lean -DwarningAsError=true Residues.lean
python3 verify.py
```
