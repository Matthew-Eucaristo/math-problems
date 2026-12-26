# Two generating functions from one family of cube sums

We verify Colin Barker's formulas for Vladimir Pletser's [A253778](https://oeis.org/A253778) and [A253779](https://oeis.org/A253779). For $n\ge1$ take $m=\lfloor(3n-1)/2\rfloor$, the $n$th positive integer coprime to three ([A001651](https://oeis.org/A001651), N. J. A. Sloane). Use the parametrization from the entries
$$b=\frac{(m-1)(m^2(m-2)-4(m+1))}{6},\qquad c=\frac{m(m^2-1)(m^2+2)}6.$$

## Why these values give a cube

The two numerators are even by parity, and vanish modulo three on both residues $1,-1$. In the first numerator at $m=-1$ the factor $m-2$ vanishes modulo three. Thus $b,c$ are integers. Set $B=6b$, $C=6c$ and $M=m^3$. Expansion gives
$$((B+6M)(B+6M-6))^2-(B(B-6))^2=24C^3.$$
Divide by $4\cdot6^4$. The left side becomes the difference at $b+M$ and $b$ of the polynomial $F(t)=(t(t-1)/2)^2$. Since $F(t+1)-F(t)=t^3$ even for negative $t$, we get
$$\sum_{i=0}^{M-1}(b+i)^3=c^3.$$
For $n=2$ the eight cubes start at $-2$ and end at $5$. Their sum is $216=6^3$. We verify the displayed family only. Classification of all possible integer starting points is outside this claim.

## Even and odd indices

At $n=2u$ one has $m=3u-1$, and at $n=2u+1$ one has $m=3u+1$. Substitution and expansion give
$$64b_n=\begin{cases}
54n^4-252n^3+312n^2-144n+64 & n\text{ even},\\
54n^4-180n^3+96n^2-12n+42 & n\text{ odd},
\end{cases}$$
$$64c_n=\begin{cases}
81n^5-270n^4+396n^3-312n^2+96n & n\text{ even},\\
81n^5-135n^4+126n^3-66n^2-15n+9 & n\text{ odd}.
\end{cases}$$
[Identities.lean](Identities.lean) checks these four expansions and the cube identity after clearing denominators.

## Why the series stop after multiplication

Let $D_d=(1-x)(1-x^2)^d$. With $A(x)=\sum_{n\ge1} a_nx^n$ and $a_i=0$ for $i\le0$, the coefficient of $D_d A$ at $n$ is
$$\sum_{j=0}^d(-1)^j\binom dj(a_{n-2j}-a_{n-2j-1}).$$
On each parity the difference inside has degree at most $d-1$ as a polynomial in $j$, since the two leading coefficients agree. Its $d$th difference vanishes for $n\ge 2d+2$, when only positive indices enter. For the remaining coefficients the displayed finite sum gives
$$D_4\sum_{n\ge1} b_nx^n=x^2(-2+8x+36x^2+147x^3+69x^4+60x^5+5x^6+x^7),$$
$$D_5\sum_{n\ge1} c_nx^n=6x^2(1+29x+55x^2+241x^3+158x^4+241x^5+55x^6+29x^7+x^8).$$
For reproducibility the inputs through the last needed index are $0,-2,6,34,213,406,1134,1735,3606$ and $0,6,180,540,2856,5544,16830,27060,62244,90090,175440$. Since $D_d=(1-x)^{d+1}(1+x)^d$, the first numerator changes sign if the denominator uses $(x-1)^5$, as in the entry.

Run `lean -DwarningAsError=true Identities.lean` and `python3 -I -B verify.py`. [The numerical check](verify.py) uses direct sums for 24 examples and iterated differences for 400 pairs. Pass a path to the OEIS export containing `seq` as an optional argument to compare all three records.

These notes adapt statements from the OEIS Foundation and contributors under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The proofs and checks were added here. No priority or upstream acceptance is claimed.
