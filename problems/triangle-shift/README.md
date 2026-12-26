# Shifting a triangle recovers a Chebyshev row

Paul Curtz's [A195673](https://oeis.org/A195673) starts with $-2,3$. The question allows any integers $p,q$ in their place. Set $T(0,0)=p$, $T(1,0)=q$, $T(1,1)=0$. Use zero outside $0\le k\le n$ and for $n\ge2$ use
$$T(n,k)=T(n-1,k)-T(n-2,k-2).$$
Write $P_n(p,q)=\sum_{k=0}^n T(n,k)x^{n-k}$. The claim is
$$P_n(p+1,q+1)-P_n(p,q)=S_n(x),$$
with $S_n$ the Chebyshev polynomial $U_n(x/2)$ of Wolfdieter Lang's [A053119](https://oeis.org/A053119).

## Proof

In the first term of the recurrence the power of $x$ is one higher than in the preceding row. In the second term $n-k=(n-2)-(k-2)$, so its powers stay unchanged. The zero boundary gives
$$P_0=p,\qquad P_1=qx,\qquad P_n=xP_{n-1}-P_{n-2}.$$
The difference of the two sequences obeys this same linear recurrence and starts with $1,x$. This characterizes $S_n$.

More generally, summing by rows in a variable $z$ gives
$$\sum_{n\ge0}P_n z^n=\frac{p+(q-p)xz}{1-xz+z^2}
=p+\frac{qxz-pz^2}{1-xz+z^2}.$$
Since $\sum S_n z^n=1/(1-xz+z^2)$, rewriting the numerator as $q+(p-q)(1-xz+z^2)+(q-p)z^2$ gives $P_n=qS_n+(q-p)S_{n-2}$ for $n\ge2$. For example $P_2=qx^2-p$ and shifting adds $x^2-1$.

## A different way to check the coefficients

Tile a strip of $n$ cells with singletons of weight $x$ and dominoes of weight $-1$. The first tile gives the same recurrence and initial values as $S_n$. With $j$ dominoes, choose their positions among $n-j$ tiles. Thus coefficient $k=2j$ is $(-1)^j\binom{n-j}j$, with odd columns zero. This also recovers the coefficient formula in A053119.

[Shift.lean](Shift.lean) checks the shift at every coefficient against the triangle starting at $1,1$. The identification with Chebyshev polynomials is the argument above. [verify.py](verify.py) compares both identities with the tiling count for 81 initial pairs through row 80. Run `lean -DwarningAsError=true Shift.lean` and `python3 -I -B verify.py`. Pass the path to an OEIS export containing `seq` as the optional argument to compare both records.

These notes adapt statements from the OEIS Foundation and contributors under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The proofs and checks were added here. No priority or upstream acceptance is claimed.
