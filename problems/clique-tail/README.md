# When can we count just two clique sizes?

**Q429 · proposed quantitative answer to [Bodini, §8, p. 15](https://arxiv.org/pdf/2612.12778v2#page=15).** [Corollary 5.1](https://arxiv.org/pdf/2612.12778v2#page=7) identifies two consecutive sizes capturing almost the entire expected number of maximal cliques in a random graph. The paper credits earlier work by Olejár and Toman on localization. It asks for a quantitative version with an explicit threshold. We bound the omitted fraction for a given graph size with four weights, give a sufficient threshold valid from then on, and obtain a sharp asymptotic upper envelope.

Edges are present independently with fixed probability $0<p<1$. The expected number of inclusion-maximal cliques of order $k$ in a graph on $n$ vertices is
$$
 w_k=\binom nk p^{\binom k2}(1-p^k)^{n-k},\qquad 1\le k\le n.
$$
Put $L=\ln(1/p)$ and $K=\ln n/L$. Let $z>0$ be the unique solution of
$$
 K=z\exp(L(z+1/2)), \qquad c=K-\ln z/L,\qquad h=\lfloor c\rfloor .
$$
Here $z=np^c$ and $c$ is exactly the paper's $k^\sharp$, by substituting $u=\ln z$ in its critical point equation. We study
$$
 A_n=1-\frac{w_h+w_{h+1}}{\sum_{k=1}^n w_k}.
$$
This is a ratio of expectations. The statements below do not give a failure probability for one sampled graph.

## Four weights for a finite test

Assume $1\le h<n$. Set $w_0=w_{n+1}=0$ and
$$
 a=w_{h-1}/w_h,\qquad b=w_{h+2}/w_{h+1}.
$$
If $a,b<1$, all maximizing sizes are in the pair and we have
$$
 B=w_h\frac{a}{1-pa}+w_{h+1}\frac{b}{1-pb},
 \qquad A_n\le\frac{B}{B+w_h+w_{h+1}}\le\max(a,b).
$$
Indeed the exact ratio extends to real $0<x<n$ by
$$
 R(x)=\frac{n-x}{x+1}\frac{p^x}{1-p^x}
 \left(\frac{1-p^{x+1}}{1-p^x}\right)^{n-x-1}.
$$
It gives $w_{k+1}/w_k$ at integer arguments. On $0<x\le n-1$, $R(x)/p^x$ strictly decreases. The base of the power decreases toward one, the exponent decreases while nonnegative, and the other factors decrease. Thus each step outward reduces the next ratio by at least a factor of $p$. Summing the two tails geometrically gives $B$. Replacing $p$ with one and $a,b$ by their maximum gives the last inequality.

At $n=64$ the same asymptotic prescription behaves quite differently as the density changes. The measured percentages are rounded to nearest. Upper bounds are rounded up.

| $p$ | Pair | Outside share | Four-weight bound |
|---|---|---|---|
| 0.1 | 2, 3 | 0.48% | 0.49% |
| 0.5 | 5, 6 | 16.63% | 17.54% |
| 0.9 | 16, 17 | 73.72% | Test fails. The unique mode is 18. |

## An explicit threshold that persists

Write $D=L-1+p>0$ and $D'=1/p-1-L>D$. The strict comparison follows from $\sinh L>L$. For any $0<\epsilon<1$ set
$$
 Z=\max(1,\ln(1/\epsilon)/D).
$$
Starting with $H=\max(3,2/L,Z\exp(L(Z+1/2)))$, double $H$ until both inequalities below hold.
$$
 \frac{\ln H}{LH}\le\frac12,\qquad
 \frac{2\ln H}{LH}+\frac{4H^2 e^{-LH}}p\le L/2 .
$$
Both left sides decrease on this range and tend to zero. For **every** integer $n\ge\lceil e^{LH}\rceil$, the maximizing sizes lie in the specified pair and $A_n\le e^{-Dz}\le\epsilon$. This is a conservative threshold. Use the four weights at moderate sizes.

To prove this, the same tests hold at $K\ge H$. Hence $z\ge Z$, $z<K$ and $K/2\le c\le K$. Also $n\ge2K$. Indeed $K\ge e^{3L/2}$ gives $L\le(2/3)\ln K$, and the second test gives $n\ge 8K^2/(pL)$. In particular $1<c\le n-1$.

We have $b\le R(c)$ and $a\le 1/R(c-1)$ by monotonicity, with a zero boundary ratio allowed. Put $E=2\ln K/(LK)+4K^2/(pn)$. We claim
$$
 \ln R(c)\le -L/2-Dz+E,\qquad
 \ln R(c-1)\ge L/2+D'z-E.
$$
For the first bound use $\ln(1+t)\le t$ in the ratio at $c$ to get
$$
 \ln R(c)\le\ln z-\ln K+(1-p)z+
 \ln\frac{K}{c+1}+\frac{((1-p)z+1)z}{n-z}.
$$
The first three terms sum to $-L/2-Dz$. The last two sum to at most $E$ since $\ln(K/c)\le 2\ln K/(LK)$. At $c-1$ the log of the base of the power is at least $(1-p)z/(pn)$ by integrating $1/(1-t)$ from $z/n$ to $z/(pn)$. Thus
$$
 \ln R(c-1)\ge\ln(z/p)-\ln K+(1-p)z/p
 +\ln(1-(c-1)/n)-c(1-p)z/(pn).
$$
The first three terms sum to $L/2+D'z$, the last two to at least $-E$. Since $E\le L/2$, the four-weight test proves the claim.

## Sharpness along graph sizes

For fixed $p$ we have
$$
 \limsup_{n\to\infty} e^{Dz} A_n = e^{-L/2}.
$$
Indeed $E=o(1)$, so the two ratio estimates and $D'>D$ prove the upper bound. Let $n$ approach successive integer crossings of $c$ from below. Viewed as a function of real $K$, $c$ has derivative $1-1/(LK(1+Lz))$, positive and bounded for large $K$. Choose the largest integer $n$ strictly below each real crossing in the vertex count. Then $h+1=c+O(1/n)$.

At $x=h+1$, $np^x=z+O(z/n)$, $x/K\to1$ and the log of the power in $R(x)$ is $(1-p)z+o(1)$ by Taylor expansion, since $K^2/n\to0$. Consequently $b=\exp(-L/2-Dz+o(1))$. At $x=h$ the same expansion with $z/p$ in place of $z$ gives $w_{h+1}/w_h=\exp(L/2+D'z+o(1))$. So $w_{h+1}$ accounts for a fraction tending to one of the full sum. The first omitted term $w_{h+2}=bw_{h+1}$ gives the matching lower bound. Since $z\sim\ln K/L$, the worst logarithmic decay exponent is $D/L$.

## Check

Run `python3 -IB verify.py`. It clears the common denominator in the whole sum at twelve parameter pairs. Rational upper and lower logarithm bounds certify the pair in every case. The decreasing ratio and finite bounds use integer comparisons. A separate numerical test checks the threshold estimates at 120 larger sizes. The eventual bound and sharpness rely on the proof above.
