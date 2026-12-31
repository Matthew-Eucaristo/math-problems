# The edge count predicts the fluctuations of maximal cliques

**Q423 · proposed answer to [Bodini, §8, p. 15](https://arxiv.org/pdf/2612.12778v2#page=15).** The paper obtains concentration using a window of clique sizes. It asks about variance and fluctuations of the full count. We keep its assumptions. Fix $r\ge2$ and $0<p<1$. Include each $r$-set of $n$ vertices independently with probability $p$. Count all inclusion-maximal cliques, including sizes below $r$ when maximal. Let $M$ be this count, $\mu=\mathbb E M$, $B=\binom nr$ and $T$ the number of present edges.

Put $N=\ln n$, $L=\ln(1/p)$ and $s=((r-1)!N/L)^{1/(r-1)}$. We obtain
$$
 \frac{\operatorname{Var}M}{\mu^2}\sim
 v_n=\frac{1-p}{p}\frac{s^{2r}}{r!\, n^r},\qquad
 \frac{M-\mu}{\mu\sqrt{v_n}}
 =\frac{T-pB}{\sqrt{Bp(1-p)}}+o_{L^2}(1).
$$
In particular the limit is standard normal. The main covariance comes from two cliques sharing exactly one edge. The difficulty is that maximality can correlate cliques even without a common edge.

## Which sizes can matter?

Write
$$
 b_k=p^{\binom{k}{r-1}},\quad
 U_k=\binom nk p^{\binom kr},\quad
 \mu_k=U_k(1-b_k)^{n-k},\quad U=\sum_k U_k.
$$
Here $b_k$ is the chance a vertex extends the clique. We use $\mu=\sum\mu_k$, the first moment from [the paper, §2](https://arxiv.org/pdf/2612.12778v2#page=3). In the estimates below a superpolynomial saving means a factor $O(n^{-A})$ for **every** fixed $A$.

1. The ratio $U_{k+1}/U_k=(n-k)b_k/(k+1)$ is decreasing. For fixed $0<\eta<1$ it exceeds $n^c$ up to $(1-\eta)s$ and is below $n^{-c}$ beyond $(1+\eta)s$ for some $c>0$. Thus sizes outside any fixed relative neighborhood of $s$ give a superpolynomial saving relative to $U$, by applying this also with $\eta/2$. A mode $m\sim s$ gives $U=O(sU_m)$. Also $\ln U\sim (1-1/r)sN$ by substituting $m$ and using $\ln\binom nm=mN+O(m\ln m)$.
2. We have $U/\mu=n^{o(1)}$. Indeed $nb_m=O(s)$, so for $r>2$ the maximality cost at the mode is $\exp(-O(s))=n^{-o(1)}$. For $r=2$ take $k=\lceil s\rceil$. Here $nb_k\le1$, and $m=s+O(\ln s)$ by the ratio formula. Every ratio between these indices has logarithm $O(\ln s)$, giving total loss $\exp(O(\ln^2 s))$.
3. Under weights $\mu_k/\mu$, $nb_k$ has first moment $O(\ln s)$. Outside $s/2\le k\le 2s$ use the superpolynomial saving. Within it $b_{k+1}\le p b_k$ and
$$
 \frac{\mu_{k+1}}{\mu_k}\ge
 \frac{nb_k}{2(k+1)}\exp(c' nb_k)
$$
for a fixed $c'>0$. This follows by integrating $1/(1-u)$ from $b_{k+1}$ to $b_k$ in the logarithm. When $nb_k>C\ln s$ with $C$ large, $nb_k\,\mu_k\le\mu_{k+1}$. Sum and bound the remaining terms directly.

## A lower bound that identifies the law

Differentiating the finite product measure gives $\operatorname{Cov}(M,T)=p(1-p)\mu'(p)$. On positive summands,
$$
 p\mu_k'/\mu_k=\binom kr-(n-k)\binom{k}{r-1}\frac{b_k}{1-b_k}.
$$
In the central range the subtracted term averages $O(s^{r-1}\ln s)=o(s^r)$. Outside it the logarithmic derivative grows at most polynomially, since $b_k\le p$ on positive terms. Hence $p\mu'/\mu\sim s^r/r!$. Orthogonal projection on the centered edge count therefore gives
$$
 \frac{\operatorname{Cov}(M,T)^2}{\operatorname{Var} T}
 =p(1-p)\mu'(p)^2/B\sim\mu^2 v_n.
$$
It remains to show that no other part contributes at this order.

## Large overlaps, without any restriction on sizes

Choose independent uniform sets $A,D$ of sizes $k,l$, and let $t=|A\cap D|$. The probability of overlap $t$ is at most $(kl/n)^t/t!$ by counting common $t$-sets. Ignoring maximality gives total joint expectation at that overlap at most
$$
 \frac{p^{-\binom tr}}{t!\,n^t}\left(\sum_k U_k k^t\right)^2 .
$$
Choose a small $\delta>0$ with $(1+\delta)^{r-1}<r$. For $t\le(1+\delta)s$ the sum in parentheses is at most $O(U)(3s)^t$. Beyond $2s$ the ratios of consecutive weighted terms are bounded by $n^{-c}\exp(t/k)$, so the tail is geometric. From $r+1$ to $(1+\delta)s$ the displayed bound sums to $\mu^2 n^{-r-1+o(1)}$. Indeed each fixed $t$ costs $n^{-t+o(1)}$ relative to $\mu^2$, while $L\binom tr\le tN(1+\delta)^{r-1}/r$ leaves a geometric bound $n^{-c''t}$ beyond any sufficiently large fixed cutoff, after absorbing powers of $s$ and $U/\mu$.

For $t>(1+\delta)s$ fix the common core. Every extra vertex on either side needs all edges through it and $r-1$ core vertices. These requirements use distinct edges. Summing over disjoint choices of extra vertices bounds the contribution by $U_t(1+2b_t)^{n-t}\le U_t\exp(2nb_t)$. Here $nb_t=o(1)$, so the sum is $O(U)=o(\mu^2v_n)$. This handles even identical cliques and rare large sizes.

## Small overlaps, keeping maximality

For $t\le r$ restrict to $k,l\in[s/2,2s]$ and $nb_k,nb_l\le N^3$. Excluded joint terms are superpolynomially small relative to $\mu^2$. For excluded sizes use the first ratio estimate and the bounded shared-edge factor. For excessive $nb_k$ or $nb_l$ in range, testing only vertices outside the union against that one clique saves $\exp(-N^3/2)$.

For the remaining terms we bound the joint maximal-clique probability divided by the product of the two marginal probabilities. Subtract one to get the relative covariance. The weights for summing these ratios are $\mu_k\mu_l$ times the overlap probability.

* **$t<r-2$.** Each inspected edge contains at least $r-1$ vertices of the set it tests. No edge can serve both sets. The events are independent.
* **$t=r-2$.** Internal edges and the tests outside the union give independent factors. The two groups of remaining tests concern vertices of $D\setminus A$ extending $A$ and vice versa. A pair of extensions uses exactly one common edge, consisting of the two candidates and the intersection. The chance both groups have a successful extension is at most $kl b_k b_l/p$. Forbidding both groups has covariance equal to that of the two success events. Their marginal failure probabilities tend uniformly to one. Thus the excess is at most $O(kl b_k b_l)$. This includes two disjoint candidate cliques in an ordinary graph when $r=2$.
* **$t=r-1$ or $r$.** The internal factor is $p^{-\binom tr}$. Each outside vertex fails both extension tests with probability
$$
 1-b_k-b_l+b_k b_l p^{-\binom{t}{r-1}} .
$$
Different outside vertices are independent. Drop the remaining tests inside the union for an upper bound. Dividing by the marginal factors costs at most
$\exp(O(nb_k b_l+l b_k+k b_l))=1+o(1)$, uniformly.

For $t=r-2$ the resulting upper bound on total covariance divided by $\mu^2$ is
$O((s^2/n)^{r-2}s^2(\ln s)^2/n^2)$ by the first moment of $nb_k$. For $t=r-1$ it is
$O((s^2/n)^{r-1}((\ln s)^2+s\ln s)/n)$.
Both are $o(v_n)$. For $t=r$ use the excess bound $p^{-1}-1+o(1)$ and average $(kl)^r/(r!\,n^r)$, using $k/s\to1$ in every fixed moment under the weights. This gives at most $(1+o(1))v_n$.

The upper and lower bounds agree. The mean square remaining after linear projection is the difference of the variances, which proves the claimed approximation. Apply the binomial central limit theorem.

## Check the dependence directly

`python3 -IB verify.py` enumerates small hypergraphs and computes both moments a second way, by inclusion–exclusion on extensions of two vertex sets. It checks the derivative identity, including a parameter where it is negative. This finite test checks the dependencies used above. The limiting estimates are analytical, for fixed $p,r$ only.
