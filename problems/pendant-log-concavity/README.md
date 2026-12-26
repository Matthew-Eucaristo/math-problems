# Log-concavity survives uniform pendant extensions

[Baylar, arXiv:2612.40931v1, §7, p. 17](https://arxiv.org/pdf/2612.40931v1#page=17) asks what remains when attaching at least three pendant hyperedges per vertex destroys real-rootedness. **For every real-rooted input, the entire new coefficient sequence is log-concave and hence unimodal.** The hypothesis concerns the original strong independence polynomial. This does not settle unimodality for arbitrary hypertrees.

A strong independent set meets each hyperedge at most once. Write $I(x)$ for its size-generating polynomial on an $n$-vertex hypergraph. At each old vertex attach $b\ge3$ pendant edges, each containing that vertex and $a\ge1$ private new vertices. Let $J(x)$ count the resulting strong independent sets.

## Why extra binomial factors matter

With one isolated old vertex, $a=1$ and $b=3$, the polynomial is $(1+x)^3+x$, with coefficients $1,4,3,1$. In general an individual factor $(1+x)^3+7x$ fails log-concavity since $3^2<10$. Yet a seven-vertex clique producing this factor also supplies eighteen surplus factors $1+x$. The argument assigns enough of these surplus factors to each large linear term.

Since $I(0)=1$ and the coefficients are nonnegative, real-rootedness gives
$I(x)=\prod_{i=1}^d(1+\lambda_i x)$ with $\lambda_i>0$. The linear coefficient is $n$, and the leading coefficient is a positive integer. Thus

$$\sum_i\lambda_i=n,\qquad \prod_i\lambda_i\ge1.$$

By Theorem 3.2 of the source, each unselected old vertex permits $b$ independent choices of either no new vertex or one of $a$ new vertices. Setting $y=ax$ gives

$$J(y/a)=(1+y)^{b(n-d)}\prod_{i=1}^d\big((1+y)^b+c_i y\big),\qquad c_i=\lambda_i/a.$$

Scaling the variable by a positive factor preserves coefficient log-concavity. For $c_i\le4$ the bare factor is log-concave. Only the inequality at index two can weaken, and
$\binom b2^2\ge(b+c_i)\binom b3$ is equivalent to $2c_i(b-2)\le b(b+1)$, true for $b\ge3$ and $c_i\le4$.

For $c_i>4$, assign $r_i=\lfloor bc_i/4\rfloor$ surplus factors. There are enough. Indeed, $u-1-\log u\ge0$ for $u>0$, and for $u\ge4$ this expression is at least $u/4$ since $\log u\le u/2$. Therefore

$$\sum_{c_i>4}r_i\le b\sum_i (\lambda_i-1-\log\lambda_i)\le b(n-d).$$

## The coefficient estimate

We prove the following sufficient condition for each padded factor. Let $b\ge3$, $r\ge0$ be integers and $c\ge0$. If $bc\le4(r+1)$, then

$$(1+y)^r\big((1+y)^b+cy\big)$$

has log-concave coefficients. This covers the above allocation.

Put $N=b+r$, $A_j=\binom Nj$, $B_j=\binom r{j-1}$, using zero outside the binomial range. The coefficient sequence is $A_j+cB_j$. For $1\le j<N$ the constant part of its log-concavity determinant is

$$D_j=A_j^2-A_{j-1}A_{j+1}=A_j^2\frac{N+1}{(j+1)(N-j+1)}.$$

The quadratic part $c^2(B_j^2-B_{j-1}B_{j+1})$ is nonnegative. Write $C_j=2A_jB_j-A_{j-1}B_{j+1}-A_{j+1}B_{j-1}$ for the linear coefficient. If $j>r+2$ all three relevant $B$ terms vanish. Otherwise put $s=r-j+2\ge0$, $H=N-j+1=s+b-1$ and $V=(N-j)_{b-2}/(N)_b$, with falling factorials.

Dividing $B_{j-1},B_j,B_{j+1}$ by $A_j$ gives respectively $j(j-1)V, jsV, s(s-1)V$, including the boundary cases. Consequently

$$
\begin{aligned}
C_j/A_j^2
&=jV\left(2s-\frac{s(s-1)}H-\frac{(j-1)(H-1)}{j+1}\right)\\
&\ge -\frac{jV(b-1)(b-2)}H.
\end{aligned}
$$

Indeed replacing $(j-1)/(j+1)$ by one lowers the bracket, and the resulting numerator over $H$ is $2s-(b-1)(b-2)$.

Dividing by $D_j$ and rewriting the factorials yields

$$
\frac{-cC_j}{D_j}
\le \frac{c j(j+1)(b-1)(b-2)V}{N+1}
=\frac{2c(b-2)}{b(r+1)}
\frac{\binom{j+1}{2}\binom{N-j}{b-2}}{\binom{N+1}b}\le1.
$$

The binomial ratio is the probability that a uniformly chosen $b$-subset of $N+1$ objects contains exactly two of $j+1$ marked objects. The first factor is at most one by $bc\le4(r+1)$ and $8(b-2)\le b^2$. This proves $D_j+cC_j\ge0$ and the coefficient estimate.

## Reassembling the product

All padded and unpadded factors have positive coefficients throughout their supports. Convolution preserves log-concavity for such sequences. To see this, extend each sequence $u$ by zeros and take the upper triangular matrix with entries $u_{j-i}$. All its two-by-two minors are nonnegative by the decreasing successive coefficient ratios, with zeros at the boundaries harmless. Matrix multiplication performs convolution, and Cauchy–Binet preserves nonnegative two-by-two minors. Finite truncations suffice for each coefficient. Adjacent minors give the desired log-concavity. Applying this to the factors and any unused binomial power completes the proof.

## Verification boundary

[Factors.lean](Factors.lean) checks the rational polynomial inequalities for small factors, the mixed determinant and its absorption. The real-variable proof, binomial identities and allocation are above. [verify.py](verify.py) uses exact Sturm arithmetic to filter real-rooted input graphs through order five. It checks 11,520 graph extensions, nine larger clique extensions and 620 padded factors.

```sh
lean -DwarningAsError=true Factors.lean
python3 verify.py
```
