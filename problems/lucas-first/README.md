# The first number in v rows of a golden-ratio array

Row $i$ lists $\lfloor k\varphi^i\rfloor$ with $k=1,2,\ldots$, for the golden ratio $\varphi$. For instance 29 occurs in rows 1, 3 and 7. [Alex Ashburn, Conjecture 15](https://arxiv.org/pdf/2610.05776v1#page=7), asks whether the first number in exactly $v$ rows is the Lucas number $L_{4v-5}$. His [Proposition 10](https://arxiv.org/pdf/2610.05776v1#page=4) establishes the occurrence. The issue is minimality.

**Answer.** Yes, even if we ask for **at least** $v$ rows. The same result holds for the larger family in the paper's Theorem 9. For any integer $c\ge1$ put
$$
x=\frac{c+\sqrt{c^2+4}}2,\qquad L_j=x^j+(-1/x)^j.
$$
Use $R_i=\{\lfloor kx^i\rfloor:k\ge1\}$, with integer indices and multipliers. For every $v\ge2$, the least positive integer in at least $v$ rows is $L_{4v-5}$. It belongs precisely to the odd rows through $2v-3$ and the one additional row $4v-5$.

| Rows required | 2 | 3 | 4 | 5 |
| --- | ---: | ---: | ---: | ---: |
| Golden ratio, $c=1$ | 4 | 29 | 199 | 1364 |
| Silver ratio, $c=2$ | 14 | 478 | 16238 | 551614 |

## Two ways to detect a hit

Let $P_0=0,P_1=1$ and $P_{r+1}=cP_r+P_{r-1}$. The two roots $x,-1/x$ give
$$
P_r=\frac{x^r-(-1/x)^r}{x+1/x},\qquad
x^r=P_rx+P_{r-1},\qquad
x^{-r}=(-1)^r(P_{r+1}-P_rx).
$$
In particular each $L_r$ is an integer and each positive power of $x$ is irrational.

A hit at $r$ means the interval $(N/x^r,(N+1)/x^r)$ contains an integer. Equivalently the fractional part satisfies $\{Nx^{-r}\}>1-x^{-r}$. There cannot be adjacent hits. Indeed $P_{r+1}x^{-r}+P_r x^{-r-1}=1$, so multiplying two putative integers from the adjacent intervals by the positive integer weights $P_{r+1},P_r$ and adding would give an integer strictly between $N$ and $N+1$.

Put $\kappa=1-\{Nx\}$. The inverse-power formula gives the following second test.
$$
N\in R_r\quad\Longleftrightarrow\quad
\begin{cases}
0<\{P_r\kappa\}<x^{-r} & r\text{ odd},\\
1-x^{-r}<\{P_r\kappa\}<1 & r\text{ even}.
\end{cases}
$$

## Why early odd hits rule out even hits much farther away

Suppose all odd rows through an odd $i\ge3$ hit $N$. We claim that **no even row through $2i$ hits**. At each odd $r\le i$ write
$$P_r\kappa=\ell_r+\rho_r,\qquad \ell_r\in\mathbb Z,\quad 0<\rho_r<x^{-r}.$$
The first hit gives $\ell_1=0$ and $0<\kappa<1/x$. Thus $h=\ell_3$ lies between 0 and $c$, since $P_3/x=c+x^{-3}$.

The recurrence on odd indices is $P_{r+2}+P_{r-2}=(c^2+2)P_r$. For $3\le r\le i-2$ odd, both $\rho_{r+2}+\rho_{r-2}$ and $(c^2+2)\rho_r$ lie between zero and $x^{-1}+x^{-5}<1$. Their difference is an integer, so they agree. The integer parts therefore satisfy the same recurrence. From their first two values we obtain
$$\ell_r=(h/c)P_{r-1}.$$

Set $u=h/c$. At the last odd hit $P_i/x=P_{i-1}+x^{-i}$ gives
$$\kappa=u/x+\delta,\qquad -u x^{-i}/P_i<\delta<(1-u)x^{-i}/P_i.$$
For every even $j\le2i$ we have $P_j/x=P_{j-1}-x^{-j}$ and $P_{j-1}\equiv1\pmod c$. Also
$$
\frac{P_j}{1-x^{-j}}=\frac{x^j+1}{x+x^{-1}}
\le\frac{x^{2i}+1}{x+x^{-1}}=x^i P_i .
$$
Thus $P_j\kappa$ differs from the integer $u(P_{j-1}-1)$ by
$$u(1-x^{-j})+P_j\delta\ \in\ (0,1-x^{-j}).$$
The even-row test fails, proving the claim.

## Why no earlier number works

Let $m=4v-5$ and suppose $N<L_m$ hits at least $v$ rows. Write $i<j$ for the last two hit indices. Since hits cannot be adjacent, $i\ge2v-3$. Also $x^j<N+1\le L_m<x^m$.

Choose positive integers $a,b$ with $ax^i,bx^j\in(N,N+1)$. Their difference $z$ is nonzero since $x^{j-i}$ is irrational. It has the form $A+Bx$ with integer $A,B$ and $0<|z|<1$. Its conjugate $z'=A-B/x$ satisfies $|z'|\ge x$. Indeed after a sign change $B\ge1$ and $A+Bx<1$ forces $A\le-c$.

On the other hand
$$|z'|\le ax^{-i}+bx^{-j}<(N+1)(x^{-2i}+x^{-2j}).$$
If $i\ge2v-2$ this is less than $x^{-1}(1+x^{-2})<x$. Hence $i=2v-3$ and every odd row through $i$ must hit. If $j$ were also odd, the conjugate would be a difference of two terms of the same sign, giving
$$|z'|<(N+1)x^{-2i}<x^{m-2i}=x.$$
So $j$ is even and $j<m=2i+1$, contradicting the claim above. At $i=1$ adjacency already rules out $j\le2$.

## Why the stated number works

Take $N=L_m=x^m-x^{-m}$. Row $m$ works with multiplier one and no later row works since $x^{m+1}>x^m+1$. For even $r<m$ the fractional part of $Nx^{-r}$ is $x^{r-m}-x^{-m-r}<x^{-1}\le1-x^{-r}$.

For odd $r<m$ the fractional part is $1-x^{r-m}-x^{-m-r}$. The hit condition is $x^{2r-m}+x^{-m}<1$. This holds exactly when $2r<m$, since $x^{-1}+x^{-3}<1$ and $2r-m$ is odd. This proves the stated row set and the threshold.

## Reproduction

Run `python3 -IB verify.py` and `python3 -IB independent.py`. [Row generation](verify.py) uses integer square roots to find all 27 record thresholds up to two million for the twelve parameters $1\le c\le12$. The [independent program](independent.py) instead compares quadratic numbers by exact signs and bisects over possible multipliers. It tests 128 thresholds through $v=17$, the three numbers before each, and 40,000 full row sets. The two programs check the argument on concrete inputs. The proof covers all parameters and is not formalized.
