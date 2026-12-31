# Resolving the switch between two clique sizes

**Q424 · proposed expansion for [Bodini, §8, p. 15](https://arxiv.org/pdf/2612.12778v2#page=15).** The paper asks for additive $o(1)$ in the logarithm of the mean, uniformly through a switch of the dominant integer. We give a three-term expression with error $O(K^{-2})$ and locate the smaller window in which both sizes have positive limiting shares. The two-size reduction at leading order is already in [Theorem 7.2](https://arxiv.org/pdf/2612.12778v2#page=10). The log ratio to $o(1)$ is already in Proposition 7.6.

Fix $r\ge3$ and $0<p<1$. Let $\mu$ be the expected number of maximal cliques in the independent $r$-uniform hypergraph on $n$ vertices. Write $N=\ln n$, $L=\ln(1/p)$, $P_j(x)=x(x-1)\cdots(x-j+1)/j!$ and $K$ for the large real solution of $LP_{r-1}(K)=N$. Put $a=\lfloor K\rfloor$, $\theta=K-a$ and
$$
 H=\frac{r-1}{r}N(K+1)-K\ln K+K-\tfrac12\ln(2\pi K).
$$
For $\delta=j-\theta$, $j=0,1,2$, define the finite polynomials and scores
$$
 D_i(\delta)=\sum_{h=1}^i\frac{P_i^{(h)}(K)}{h!}\delta^h,\qquad
 S(\delta)=\delta(N-\ln K)-LD_r(\delta)
 -\exp(-LD_{r-1}(\delta))-\frac{\delta(\delta+1)/2+1/12}{K}.
$$
Then, uniformly in the fractional part,
$$
 \boxed{\ln\mu=H+\ln\left(\sum_{j=0}^2 e^{S(j-\theta)}\right)+O(K^{-2}).}
$$
For additive $o(1)$ one can drop $j=2$ and the last fraction in $S$. Keep the entire polynomial inside the exponential. Its small changes can affect which size wins.

## Tail estimate

Let $U_k=\binom nk p^{\binom kr}$, $z_k=np^{\binom{k}{r-1}}$ and $\kappa_k=U_k(1-z_k/n)^{n-k}$. The exact ratio is $U_{k+1}/U_k=(1-k/n)z_k/(k+1)$. We have $z_{a+1}<1$, so $\kappa_{a+1}\ge cU_{a+1}$ with $c>0$. The sum from $a+3$ onward is $O(U_{a+1}/K^2)$ by two applications of the ratio and a geometric tail. Starting instead at $a+2$ gives $O(U_{a+1}/K)$.

For every $k<a$, $z_k\ge z_{a-1}\ge\exp(c_1 K^{r-2})$, by $P_{r-1}(a)-P_{r-1}(a-1)=P_{r-2}(a-1)$. All those terms together are at most $a\exp(aN-z_{a-1}/2)$, smaller than any inverse power of $K$. Also $U_{a+1}$ grows without bound by the leading term of its logarithm.

## Keep the shift in Stirling's formula

For each retained $k=K+\delta$, $z_k\le\exp(O(K^{r-2}))=n^{o(1)}$. Thus replacing $\binom nk$ by $n^k/k!$ and $(1-z_k/n)^{n-k}$ by $e^{-z_k}$ costs $O((k^2+kz_k+z_k^2)/n)=o(K^{-2})$ in the logarithm. For $|\delta|\le2$ Stirling gives
$$
 \ln(k!)=K\ln K-K+\tfrac12\ln(2\pi K)
 +\delta\ln K+\frac{\delta(\delta+1)/2+1/12}{K}+O(K^{-2}).
$$
The identity $KN-LP_r(K)=(r-1)N(K+1)/r$ and the exact polynomial differences now give $\ln\kappa_k=H+S(\delta)+O(K^{-2})$. A common multiplicative error bound survives adding positive terms, even at a tie. The tail estimate proves the formula.

## A window where the shares are logistic

Write $w>0$ for the solution of $we^w=K$, and $t=\ln z_a$. If
$$
 (1+w)(t-\ln w)\longrightarrow u\in\mathbb R ,
$$
then the limiting fractions of the mean contributed by $a,a+1$ are $1/(1+e^u)$ and $e^u/(1+e^u)$.

In fact $z_{a+1}=z_a\exp(-L P_{r-2}(a))=o(1)$ in this window. By the exact ratio and the preceding maximality estimate,
$$
 \ln(\kappa_{a+1}/\kappa_a)=t+e^t-z_{a+1}-\ln K+o(1).
$$
At $t=\ln w$ the first two terms sum to $\ln K$. Taylor expansion gives the limit $u$ with quadratic error $O(1/w)$. All other sizes together give a vanishing fraction.

Every fixed $u$ occurs along an integer subsequence. For each large integer $a$ first take $w_a e^{w_a}=a$. Choose $n$ nearest to
$\exp(LP_{r-1}(a)+\ln w_a+u/(1+w_a))$.
The logarithmic shift is eventually positive and smaller than $L P_{r-2}(a)$, placing $K$ in $[a,a+1)$. Since $dw/dK=w/(K(1+w))$, replacing $w_a$ by $w$ changes the scaled shift by $o(1)$.

## Check

`python3 -IB verify.py` compares the formulas with all sizes in the exact first-moment sum for moderate $n$, and exercises the crossover with much larger integer $n$. The finite checks measure errors, without assigning a universal constant to the big-O terms.
