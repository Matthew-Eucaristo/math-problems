# A multiplicative count and Gaussian fluctuations for Class 10

Igor Kleiner asks both questions in [§11, p. 27 of *Asymptotic popularities of consecutive patterns in permutations*](https://arxiv.org/pdf/2612.19116v2#page=27). We give a proposed solution using a branching process with immigration. All logarithms are natural.

Avoid **consecutive** triples of relative orders 123, 132 and 312. Let $a_n$ count the resulting permutations. For a uniform such permutation with $H_n$ ascents, let $D_n=n-2H_n$. For instance 463215 has two ascents, so its deficit is two.

## Results

Let $x>1/2$ solve $x\log(2x)=n$, put $\sigma=x\sqrt{2/(n+x)}$, and let $d_0$ be a nearest integer to $x$ with the parity of $n$. Define

$$
\lambda_0=C_0=1,\quad
\lambda_d=\frac{\lambda_{d-1}+2+\sqrt{\lambda_{d-1}^2+4\lambda_{d-1}}}{2},\quad
r_d=1/\lambda_d,\quad
C_d=C_{d-1}\frac{(1-r_d)^{2-d}}{1-r_d^2}.
$$

For a fixed positive constant $K$ specified below,

$$
a_n\sim \frac{\sqrt{2\pi}}{2}\,K\sigma C_{d_0}\lambda_{d_0}^{(n-d_0)/2}.
$$

Moreover $(D_n-x)/\sigma$ converges in law to a standard normal, with convergence of every fixed positive absolute moment. In particular the same normal limit holds after centering at the true mean, and

$$
\mathbb E D_n=x+o(\sigma),\qquad
\operatorname{Var} D_n\sim\sigma^2\sim\frac{2n}{(\log n)^2}.
$$

The factor $1/2$ in the enumeration comes from the parity lattice. The recursion for the leading term costs only $d_0$ scalar steps apart from the universal constant. A second equivalent using just one central refined count is given at the end.

## Turn the counting recursion into a probability

Write $b_{h,d}$ for the count at size $2h+d$ with $h$ ascents. We use Kleiner's [terminal-block recurrence (2.2), p. 5](https://arxiv.org/pdf/2612.19116v2#page=5). With $B_d(z)=\sum_{h\ge0} b_{h,d}z^h$, it gives

$$
B_0(z)=\frac1{1-z},\qquad
B_d(z)=(1-z)^{-d}B_{d-1}\left(\frac{z}{(1-z)^2}\right).
$$

Indeed an old term with $j$ ascents gains $i$ ascents with factor $\binom{2j+d+i-1}{i}$. Summing over $i$ accounts for the power $-2j-d$ of $1-z$.

Let $P_d(z)=(1-\lambda_d z)B_d(z)$ and $\phi(z)=z/(1-z)^2$. Since $\lambda_{d-1}=\lambda_d-2+1/\lambda_d$,

$$
P_d(z)=\frac{(1-z)^{2-d}}{1-r_d z}P_{d-1}(\phi(z)).
$$

Here $\phi(r_d)=r_{d-1}$, so $P_d(r_d)=C_d$. These evaluations are finite by induction, starting with $P_0=1$.

Write $G_r$ for a geometric variable with probabilities $(1-r)r^j$ for $j\ge0$. At each time $d\ge2$, replace each current particle by an independent number of particles distributed as

$$
W_d=1+G_{r_d}+G_{r_d},
$$

and independently add an immigration count

$$
Z_d=G_{r_d^2}+\sum_{i=1}^{d-2} G_{r_d}.
$$

Repeated symbols stand for independent draws. Use two initial laws, $S_1=0$ and $S'_1=1+G_{r_1^2}$, and denote the later populations by $S_d,S'_d$. The first normalized factor is a signed combination,

$$
\frac{P_1(r_1z)}{C_1}
=(1+r_1)-r_1\frac{(1-r_1^2)z}{1-r_1^2 z}.
$$

At subsequent steps the normalized multiplier is the probability generating function of $Z_d$. The substitution $\phi(r_dz)/r_{d-1}=z((1-r_d)/(1-r_d z))^2$ is that of $W_d$. Thus dividing the normalized $P_d$ by $1-z$ and reading a coefficient yields the **exact identity**

$$
\frac{b_{h,d}}{C_d\lambda_d^h}
=(1+r_1)\Pr(S_d\le h)-r_1\Pr(S'_d\le h),\qquad d\ge1. \tag{1}
$$

Couple the two processes with shared immigrant families. Then $S'_d\ge S_d$, so (1) lies between $\Pr(S_d\le h)$ and $1+r_1$.

## The fixed limiting laws

We prove that both $S_d/d-\tfrac12\log d$ and $S'_d/d-\tfrac12\log d$ converge in mean square to atomless variables $Y,Y'$ respectively. In this section write $S$ for either process where the argument is common.

Since $\lambda_d-\lambda_{d-1}=2-r_d$ lies between one and two, summing once more gives $\lambda_d=2d+O(\log(d+1))$. Let $\mu_d=\mathbb E W_d$, $\eta_d=\mathbb E Z_d$, $p_1=1$ and $p_d=\prod_{j=2}^d\mu_j$. Direct geometric moments give

$$
\mu_d=\frac{1+r_d}{1-r_d}=1+\frac1d+O\left(\frac{\log d}{d^2}\right),\qquad
\eta_d=\tfrac12+O\left(\frac{\log d}{d}\right),
$$

with $\operatorname{Var}W_d=O(1/d)$ and $\operatorname{Var} Z_d=O(1)$. Summing logarithms and bounding the summable tail gives a constant $c>0$ with

$$
p_d=cd(1+O(\log d/d)),\qquad
\sum_{j=2}^d\eta_j/p_j=\frac1{2c}\log d + B+o(1)
$$

for a finite constant $B$. In particular $\mathbb E S_d=O(d\log d)$.

The process $M_d=S_d/p_d-\sum_{j=2}^d\eta_j/p_j$ is a martingale. Its successive increments have second moments

$$
\frac{\mathbb E S_{d-1}\operatorname{Var} W_d + \operatorname{Var} Z_d}{p_d^2}
=O(\log d/d^2).
$$

Orthogonality gives convergence in mean square to $M_\infty$. Thus the centered population converges in mean square to $c(M_\infty+B)$, since $(\log d)^2/d\to0$.

### Why the limits have no atoms

Group descendants by the time $k$ of immigration. Under independent reproduction these families are independent. Let $V_k$ be the limit of the size of family $k$ at time $d$, divided by $p_d$. This is a nonnegative martingale from $d=k$ onward. Its mean is $\eta_k/p_k$ and its second moment is $O(k^{-2})$. Indeed the initial second moment is $O(k^{-2})$. The expected family size at time $j-1$ is $O(j/k)$, so later increments contribute at most $\sum_{j>k}O(1/(kj^2))=O(k^{-2})$.

The limiting martingale is the sum of the initial family's normalized limit and the independent centered terms $V_k-\eta_k/p_k$. To justify passing to the sum, the variance of the centered tail after $m$ is uniformly $O(1/m)$, by the same second-moment bound at finite times. The initial family has finite second moment by the martingale estimate.

For all large $k$, the probabilities of $V_k=0$ and $V_k>0$ are both bounded away from zero. The first follows from $\Pr(Z_k=0)=(1-r_k)^{k-2}(1-r_k^2)\to e^{-1/2}$. The second follows from Cauchy–Schwarz using $\mathbb E V_k\asymp1/k$ and the second-moment bound.

For clarity, each such law can be sampled with a fixed probability $\rho>0$ by a fair choice between zero and a positive draw from its conditional positive law, and otherwise by the residual law. Choose $\rho$ smaller than twice each of the two uniform lower bounds. Among $m$ independent families the number $l$ of fair choices tends to infinity in probability. Condition on their locations, all positive draws and all other randomness. The subsets of the $l$ positive weights giving any particular sum form an antichain. By the elementary Sperner bound their probability is at most $2^{-l}\binom l{\lfloor l/2\rfloor}\to0$. The bound follows by intersecting an antichain with the nested initial segments of a uniformly random ordering. Averaging and letting $m$ grow proves absence of atoms.

Also $\Pr(Y\le u)>0$ for every finite $u$. With positive probability all immigration through a chosen fixed time $m$ vanishes. For the process started at zero the resulting limit is $c(B-\sum_{k=2}^m\eta_k/p_k)$ plus an independent centered tail of variance $O(1/m)$. The deterministic part tends to minus infinity, proving the assertion.

### The constant

Set $u_*=(\log 2-1)/2$ and

$$
K=(1+r_1)\Pr(Y\le u_*)-r_1\Pr(Y'\le u_*).
$$

This definition uses only the explicit branching laws, independently of the counts $a_n$. Coupling and the preceding support argument give $0<K\le1+r_1$. For $d=x+O(\sigma)$ of the right parity and $h=(n-d)/2$,

$$
h/d-\tfrac12\log d=(n/d-1-\log d)/2\to u_*.
$$

Indeed $n\sigma/x^2=O(\log n/\sqrt n)$. By continuity, (1) tends to $K$ uniformly on each fixed bounded window in $(d-x)/\sigma$. Uniformity follows by applying the argument along any sequence in that window.

## Summation at the saddle

Define $w_d=C_d\lambda_d^{(n-d)/2}$ even at indices of the other parity. Put

$$
f(v)=\tfrac12(n-v)\log(2v)+v/2,\quad v>0.
$$

Then $f'(x)=0$, $f''(v)=-(n+v)/(2v^2)$ and $f''(x)=-1/\sigma^2$. The defining recurrences give

$$
\log(C_{d+1}/C_d)=\tfrac12+O(\log d/d),\qquad
\log(\lambda_{d+1}/\lambda_d)=1/d+O(\log d/d^2).
$$

Thus for $x/2\le d\le 2x$,

$$
\log(w_{d+1}/w_d)=f'(d)+O(\log^2 n/x).
$$

The error is $o(1/\sigma)$. Replacing $f'(d)$ by $f(d+1)-f(d)$ costs $O(1/\sigma^2)$ there. Summing from $d_0$ and using Taylor's theorem gives, uniformly for bounded $z=(d-x)/\sigma$,

$$
w_d/w_{d_0}=\exp(-z^2/2+o(1)).
$$

Here $\sup |f'''|\sigma^3=O(n^{-1/2})$ on that interval. Throughout the interval $-f''$ is bounded below by a fixed positive multiple of $1/\sigma^2$. The accumulated comparison error is $o(1)(1+|z|)$, so $w_d/w_{d_0}\le A e^{-a z^2}$ for fixed $A,a>0$.

Outside the interval, $\log C_d=d/2+O(\log^2(d+2))$ and $\lambda_d\le2d+1$ imply $\log w_d\le f(d+1/2)+O(\log^2(n+2))$, including $d=0$. At the center $\log w_{d_0}=f(x)+O(\log^2 n)$ by $\lambda_d=2d+O(\log d)$. The loss in $f$ outside the interval, even allowing the half-step, is at least a fixed multiple of $n$ for large $n$. This follows by integrating the curvature over a distance comparable to $x$ inside the interval and then using monotonicity. Hence even polynomially weighted outer tails are negligible.

Finally $a_n$ is the sum of $b_{(n-d)/2,d}$ over the allowed parity. By (1), the central approximation and the integrable bound, the Riemann sum with mesh $2/\sigma$ gives

$$
\frac{2a_n}{\sigma w_{d_0}}\to K\int_{-\infty}^\infty e^{-z^2/2}\,dz=K\sqrt{2\pi}.
$$

Restricting the sum at any fixed normalized endpoint gives the normal distribution function after normalization. Inserting $|z|^p$ works by the same bound for every fixed $p>0$. This also gives convergence of the first signed moment by uniform integrability. Since the central coefficient itself is asymptotic to $K w_{d_0}$, a version avoiding the constant is $a_n\sim \sqrt{\pi/2}\,\sigma b_{(n-d_0)/2,d_0}$.

## Finite checks and scope

Run `python3 -I -B verify.py`. Direct generation tests all allowed last ranks and compares counts by ascent number through size 11. The probability calculation uses 65-digit decimal arithmetic for 3,240 comparisons of (1) with the integer recurrence. Absolute discrepancies must be below $10^{-52}$. Sample standard deviations for $n=60,120,240$ are 2.6121, 3.3010 and 4.1989, compared with the respective saddle scales 2.7414, 3.4062 and 4.2834. These are numerical diagnostics. The limiting arguments are written proofs and have no Lean certification.
