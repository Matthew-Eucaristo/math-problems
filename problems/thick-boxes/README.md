# A short list of candidate sizes for thick closed boxes

**Q428 · partial result on the last direction in [Bodini, §7, p. 22](https://arxiv.org/pdf/2612.13217v2#page=22).** The paper suggests locating the dominant sizes when every component of a closed box has a growing minimum. We treat **integer sizes**. We give a uniform finite reduction, the leading log count and a regime with a unique maximizing size vector. We do not locate the real Gamma-interpolated maximizer to the accuracy of the paper's Theorem 4.1.

Take fixed dimension $d\ge3$, independent Bernoulli entries of fixed parameter $0<p<1$, $L=\ln(1/p)$, $N=\ln n$, $s=N^{1/(d-1)}$ and $h_i=\ln n_i=\alpha_i N+O(1)$ for fixed $\alpha_i>0$. Order the axes by decreasing $h_i$. Require every side size $x_i$ to be at least an integer $\gamma=\Theta(s)$. The expected number of maximal all-one boxes of these sizes is
$$
 \kappa(x)=p^{\prod x_i}\prod_i\binom{n_i}{x_i}(1-p^{\prod_{j\ne i}x_j})^{n_i-x_i}.
$$
This is the first moment in [§6.1](https://arxiv.org/pdf/2612.13217v2#page=16). Adding a single index respects the minimum-size constraint, so the maximality tests stay unchanged.

## Result

Put $b_i=\gamma h_i$ and $U=h_1 h_2/(L\gamma^{d-2})$. Define
$$
 F_*=\sum_{i=3}^d b_i+
 \begin{cases}
 U & U\ge b_2,\\
 b_2-b_1(b_2/U-1)&U<b_2 .
 \end{cases}
$$
Both $\ln\max\kappa$ and $\ln\sum\kappa$ equal $F_*+O(N)$. Here $F_*$ has scale $Ns$, though cancellation is possible. If $L\gamma^{d-1}\ge(1+\epsilon)h_1$ for fixed $\epsilon>0$, the unique maximizing vector for all sufficiently large $n$ is $(\gamma,\ldots,\gamma)$.

At every phase, including the boundary, **all integer maximizers lie in a list of $O(\ln n)$ candidates** for sufficiently large $n$. This counts size vectors, without claiming a bit complexity for comparing their weights.

## An upper bound with a plateau

Sort the products $h_i x_i$ in decreasing order, calling the resulting numbers $t_1,\ldots,t_d$. Their axis order may have changed. Still $t_i\ge b_i$ by monotonicity of order statistics. Set $K=\prod_i h_i/L$, so $L\prod x_i=t_1R$ with $R=\prod_{i=2}^d t_i/K$. Ignoring maximality gives an upper bound $\sum_i t_i-t_1R$ on $\ln\kappa$. Alternatively, all sets except one determine the last by closure. Dropping the largest product gives the deterministic bound $\sum_{i=2}^d t_i$. Together,
$$
 \ln\kappa\le F=\sum_{i=2}^d t_i-t_1(R-1)_+ .
$$
We maximize this relaxation.

* When $R>1$, reduce $t_d,t_{d-1},\ldots,t_3$ in turn to their respective $b_i$, stopping if $R$ reaches one. This never decreases $F$, since the partial derivative is $1-t_1R/t_i\le0$.
* When $R\le1$, raise $t_2$ to reach equality, raising $t_1$ if necessary. Now lower each later $t_i$ to $b_i$ while raising $t_2$ to keep their product fixed. The sum cannot decrease, since $t_2\ge t_i$. Again $t_1$ can rise freely. We end at $t_2=U$ and $F=\sum_{i\ge3}b_i+U$.
* If all later coordinates have reached their minima with $R>1$, then $R=t_2/U$. The contribution beyond $\sum_{i\ge3}b_i$ equals $U-(t_2-U)(t_1/U-1)$. If $U\ge b_2$ this is at most $U$. Otherwise the largest value occurs at $t_1=b_1,t_2=b_2$.

The relaxation is therefore bounded by $F_*$. There are at most $\prod n_i=\exp(O(N))$ size vectors.

## Matching integer constructions

The following choices refer to the **original** axis order. In all cases $x_i=\gamma$ for $i\ge3$. For $x_i=O(s)$ we have $\ln\binom{n_i}{x_i}=h_i x_i+O(s\ln s)$. Each maximality factor costs $O(1)$ in the logarithm if $L\prod_{j\ne i}x_j\ge h_i$.

1. If $U\le b_2$, take all sizes $\gamma$. The last inequality holds on every axis. In the stricter regime $L\gamma^{d-1}\ge(1+\epsilon)h_1$, increasing any size by one multiplies the weight before maximality by at most $\exp(-\epsilon h_1)$. The minimum vector already has maximality probability tending to one. This proves uniqueness.
2. If $U\ge b_1$, take $x_1=\lceil U/h_1\rceil,x_2=\lceil U/h_2\rceil$. All maximality costs are bounded. For unrounded sizes the first two products $h_i x_i$ are $U,U$, and the volume penalty is $U$. Rounding loses only $L\gamma^{d-2}$ times the product of the two rounding errors. Thus the total error is $O(s\ln s+N/s)=o(N)$.
3. If $b_2<U<b_1$, take $x_2=\lfloor U/h_2\rfloor$ and put $q=p^{x_2\gamma^{d-2}}$. Then $n_1 q\ge1$. Choose $x_1$ as the larger of $\gamma$ and a mode of $\operatorname{Bin}(n_1,q)$. The entire first binomial coefficient, volume factor and first maximality test combine into this binomial point probability. At a mode it is at least $1/(n_1+1)$. If the mode is below $\gamma$, then $1\le n_1q\le\gamma+1$, and the point mass at $\gamma$ is at least $\exp(-O(\gamma\ln\gamma))$ by direct substitution. All other tests cost $O(1)$ each because $L\gamma^{d-1}>h_2$. The second product differs from $U$ by less than $h_2$.

These give $\ln\max\kappa\ge F_*-O(N)$ uniformly.

## Find the candidates

An explicit cutoff for $t_2$ is $B=2d\max(U,b_1,L\gamma^d)$. If $t_2>B$ then $R\ge t_2/U>2d$ and $F\le-dt_2$. This lies below the constructions for sufficiently large $n$ because $F_*\ge-L\gamma^d$ and $B\asymp Ns$. Choose the axis $i$ of $t_1$ in at most $d$ ways. For each other axis enumerate
$\gamma\le x_j\le\min(n_j,\lfloor B/h_j\rfloor)$.
This gives $O(s^{d-1})=O(N)$ tuples.

Fix such a tuple. Write $t_2=\max_{j\ne i}h_jx_j$, $a=\max(\gamma,\lceil t_2/h_i\rceil)$ and $q=p^{\prod_{j\ne i}x_j}$. Only $x=x_i\ge a$ remains. For all sufficiently large $n$, it suffices to test
$$
 m,\ m+1,\qquad m=\max(a,\lfloor(n_i+1)q\rfloor),
$$
omitting infeasible values. To see this, the varying part of the weight is a binomial probability at $x$ times the increasing factors
$$
 \prod_{j\ne i}(1-e^{-c_j x})^{n_j-x_j},
 \qquad c_j=L\prod_{k\ne i,j}x_k\asymp N/s.
$$
These factors are strictly increasing because the enumerated sizes are $O(s)$. They rule out every feasible point below the upper binomial mode.

For $x\ge m+2$, the binomial probability ratio from $x-1$ to $x$ equals
$1-(x-(n_i+1)q)/(x(1-q))\le1-1/x$.
To bound the increasing factors, set $R=-\ln q/h_i$. From $a h_i\ge h_jx_j$ we have $c_j a\ge R h_j$. Also $n_i q\le x$, hence
$$
 h_j-c_j(x-1)\le (h_j/h_i)\ln x-c_j(x-1-a).
$$
This is less than $-3\ln x$ uniformly for large $n$. Indeed $a=O(s)$, $x-1-a\ge1$ and $\ln x\le\ln(a+2)+(x-2-a)$. Thus the logarithmic gain of all the increasing factors is $O(d x^{-3})<1/x$, proving strict decrease. This proves the list bound, including ties.

## Reproduce

`python3 -IB verify.py` compares a direct search and the candidate list on finite tensors with power-of-two axis sizes at $p=1/2$. The direct weights are exact integers after a common scaling. The examples give no universal finite onset for the asymptotic statement.
