# How many moves are left after lazy play?

**Q421 and Q422 · proposed answers.** [Alberti et al., concluding questions, p. 16](https://arxiv.org/pdf/2612.21935v1#page=16) ask about the limiting distribution of the extra moves in a longest Zeckendorf game and sharper length bounds. We vary the **starting integer** uniformly. Random choices of legal moves at a fixed integer would give a different problem.

Start with $n$ coins worth one each. Write $F_1=1,F_2=2,F_{i+2}=F_{i+1}+F_i$. A pair of adjacent denominations combines into the next one. Two ones make a two. A repeated $F_i$ for $i\ge3$ splits into $F_{i-2}$ and $F_{i+1}$, and two twos split into a one and a three. Lazy play uses only the splits and the move on two ones. A longest game can start with lazy play. Write
$$
 E=L_{\max}-L_{\mathrm{lazy}},\qquad D=\varphi^2 n-L_{\max},\qquad \varphi=(1+\sqrt5)/2 .
$$

* For a uniform integer of lazy length $t$, **$E$ has a Gaussian local limit** with center $\mu t$ and scale $\sigma\sqrt t$. The same holds on $1\le n\le X$ with $t$ replaced by $\log_\varphi X$. Here $\mu\approx1.17082$ and $\sigma^2\approx4.59384$.
* Over the whole length-$t$ interval, **the two extremes** are
$$
 \min D=t^2/4+O(t),\qquad
 \max D=t^2/2-\tfrac23t^{3/2}+O(t).
$$
Thus the correction to $L_{\max}/n=\varphi^2-D/n$ has two sharp envelopes. One may replace $t$ by $\log_\varphi n$ in those bounds.

## A word becomes a list of lengths

Read the lazy binary digits from the smallest denomination to the largest. The last digit is one and there are no consecutive zeros. These length-$t$ words represent exactly
$$
  F_{t+1}-1\le n\le F_{t+2}-2.
$$
Indeed, complement the digits. The complement ends in zero and has no consecutive ones. Its value runs once through $0,\ldots,F_t-1$ by the ordinary greedy representation, and the all-ones sum is $F_{t+2}-2$. This also orders words by their highest differing bit, since greedy words have this order and complementation reverses both orders.

Drop an initial zero if present, recording its indicator $\epsilon$. Append a zero and cut after each zero. The lengths $k$ of the resulting blocks are an arbitrary composition of $t+1-\epsilon$ into parts at least two. By [Theorem 1.8, pp. 12–13](https://arxiv.org/pdf/2612.21935v1#page=13), the extra moves are additive with one startup rule.

* Parts of size two before the first larger part earn nothing.
* The first larger part earns $f(k)=\lfloor(k-1)^2/4\rfloor$.
* Every later part earns $g(k)=\lfloor k^2/4\rfloor$.

For $n=16$ the word is $11011$, giving parts $3,3$. They earn $1+2=3$, so the longest game takes $22+3=25$ moves. The source supplies this block rule and the lazy length formula. Our arguments start from them.

## Q421 · isolating the Gaussian term

Let $\rho=1/\varphi$. Give $K=k\ge2$ probability $\rho^k$, which sums to one. Set
$$
 \mu=\frac{\mathbb E g(K)}{\mathbb E K},\qquad
 \sigma^2=\frac{\mathbb E(g(K)-\mu K)^2}{\mathbb E K}>0 .
$$
The ratios $g(2)/2$ and $g(3)/3$ differ. To state the local limit precisely, put $u=t$ or $u=\log_\varphi X$ as appropriate. Uniformly over all integer $a$,
$$
 \sigma\sqrt{u}\,\Pr(E=a)=
 \frac{1}{\sqrt{2\pi}}\exp\!\left(-\frac{(a-\mu u)^2}{2\sigma^2 u}\right)+o(1).
$$
Summing on bounded standardized intervals, then letting the intervals increase, gives the usual convergence in distribution.

For real $\theta$ let
$$
 A(z,\theta)=\sum_{k\ge2}z^k e^{i\theta g(k)},\qquad
 B(z,\theta)=\sum_{k\ge3}z^k e^{i\theta f(k)} .
$$
The sum of $e^{i\theta E}$ over length-$t$ words is the coefficient of $z^{t+1}$ in
$$
 H(z,\theta)=\frac{1+z}{1-z^2}\left(1+\frac{B(z,\theta)}{1-A(z,\theta)}\right).
$$
The first factor picks the optional initial zero and the initial string of twos. The isolated 1 covers the case with no larger part. All real $\theta$ derivatives converge locally uniformly for $|z|<1$ since their coefficients grow at most polynomially. Positive exponential moments of $g(K)$ are unnecessary.

On $|z|\le\rho$ a zero of $1-A$ forces equality in the triangle inequality. Thus $|z|=\rho$ and every phase $k\arg z+g(k)\theta$ is zero modulo $2\pi$. The two rows $(2,1),(3,2)$ have determinant one. The only possibility on $[-\pi,\pi]$ is $\theta=0,z=\rho$. This root is simple. For small $|\theta|$ it continues smoothly to $r(\theta)$, the only root in a fixed slightly larger disk, by the implicit function theorem and compactness. On the rest of $[-\pi,\pi]$ compactness gives a possibly smaller disk of radius still larger than $\rho$ with no roots.

Write $w=\log(r(\theta)/\rho)$ near zero. Twice differentiating $\mathbb E\exp(Kw+i\theta g(K))=1$ gives
$$
 w=-i\mu\theta+\tfrac12\sigma^2\theta^2+O(|\theta|^3).
$$
Subtract the simple pole in $H$ and use Cauchy's estimate on the larger circle. After division by the coefficient at zero angle, the characteristic function is
$C(\theta)\exp(-(t+1)w)+O(c^t)$ near zero, with smooth $C(0)=1$ because the pole numerator is nonzero there. Elsewhere it is $O(c^t)$, for some $c<1$. Fourier inversion with $v=\sigma\sqrt t\,\theta$ now gives the displayed local limit. After centering, the pole term tends to $e^{-v^2/2}$ and is bounded by a constant times $e^{-v^2/4}$. Convergence in the integral of the absolute difference gives uniformity in $a$.

### Cutting off at any integer

Let $T$ be the lazy length of $X$ and take $h=\lceil 5\log_\varphi T\rceil$. Lengths below $T-h$ have probability $O(\varphi^{-h})$. For each remaining length $t$, fix the highest $h$ bits. At most one such class at length $T$ is cut by $X$, by the ordering above. Discard that class, of probability $O(\varphi^{-h})$, since at most $O(\varphi^{T-h})$ low words remain.

In each full class, reveal up to another $h$ bits downward, stopping at the first zero. The mass with no such zero is $O(\varphi^{-h})$ in total, by counting the fixed top bits and remaining free bits and summing over the lengths. Upon finding the zero the lower $s$ bits must end in one and are a uniform lazy word of length $s=T-O(h)$. The separating zero acts exactly as the appended zero for this word. Unless it has no adjacent ones, its first larger part has already been charged, so the fixed upper bits add a deterministic $O(h^2)$ to $E$. At most one alternating lower word per length is exceptional in each class, of conditional probability $O(\varphi^{-s})$. The total discarded mass is $o(T^{-1/2})$. All the remaining Gaussian estimates agree uniformly after rescaling, since $h^2=o(\sqrt T)$ and $T=\log_\varphi X+O(1)$.

## Q422 · two very different extremizers

By the lazy formula on [p. 13](https://arxiv.org/pdf/2612.21935v1#page=13) and $F_{i+2}=\varphi^2 F_i+O(\varphi^{-i})$,
$$
 D=\sum_{i=1}^t i\lambda_i-E+O(t).
$$
Replacing all rewards by $k^2/4$ costs $O(t)$ in total, including startup. For a block occupying positions $x+1,\ldots,x+k$ the weighted ones contribute $(k-1)x+k(k-1)/2$. Subtracting $k^2/4$ leaves at least
$\int_x^{x+k}v/2\,dv-k/2$, since $k\ge2$. The blocks cover $[\epsilon,t+1]$. This proves the lower envelope, attained to $O(t)$ by one all-ones block.

For the upper envelope count the losses from the all-ones sum on $1,\ldots,t+1$. Each terminal zero at $y=x+k$ costs $y$, so
$$
 D=t^2/2-\sum_{\mathrm{blocks}}(y+k^2/4)+O(t).
$$
The loss is at least $k\sqrt y\ge\int_x^y\sqrt v\,dv$ per block. To approach equality start at zero and put block ends at $4,9,16,\ldots$ up to $t+1$, appending the missing terminal endpoint if necessary. Merge a final gap of one into the preceding block. At the square endpoints $y+k^2/4-k\sqrt y=(k/2-\sqrt y)^2=O(1)$, and the one modified or new final block costs $O(t)$. The error of the upper Riemann sum is at most the largest gap times $\sqrt{t+1}$, also $O(t)$. This proves the second envelope.

## Reproduce

Run `python3 -IB verify.py`. It compares actual game trees with the length rule, checks the entire block histogram by a second counting procedure and computes both extrema by dynamic programming. These finite checks do not establish the limits. The sampling convention matters. No claim here concerns the distribution of randomly played games or the generalized games in the next question of the paper.
