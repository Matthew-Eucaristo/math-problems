# When one more star component wins

A star $S_a$ has one center and $r=a-1$ leaves. We count copies of $\ell$ disjoint stars in an $n$-vertex graph with no four-vertex path, allowing extra edges between the vertices of a copy. Should the host itself have exactly $\ell$ balanced star components?

**Answer to [Kittipassorn and Tulabadee, Section 6, first question](https://arxiv.org/pdf/2612.43713v1#page=19).** Fix $a\ge4$. The largest $\ell$ for which this host wins for all sufficiently large $n$ is the largest integer satisfying
$$\ell^{r\ell}<(\ell+1)^{r\ell-1}.$$
Every smaller positive integer works too. The [paper's Theorem 1](https://arxiv.org/pdf/2612.43713v1#page=2) proves the all-size result through $\ell=2^r-1$. The next table gives the **eventual** cutoff.

| Star size $a$ | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|
| Largest $\ell$ | 17 | 51 | 144 | 399 | 1,092 |

The paper already points out the comparison with $\ell+1$ components. The issue is why uneven components or a much greater number of components cannot beat both candidates near the threshold.

## An exact rule for every size

If $n<a\ell$ the answer is zero. Otherwise try each integer $\ell\le m\le\lfloor n/a\rfloor$. Write $n=mq+h$, $0\le h<m$. Take the **largest** of
$$[z^\ell]\left(1+\binom{q-1}{r}z\right)^{m-h}
\left(1+\binom{q}{r}z\right)^h.$$
All extremal graphs arise this way. For each maximizing $m$, take $m-h$ stars of order $q$ and $h$ of order $q+1$. The coefficient chooses the components, then the leaves.

### Why every optimum is balanced

Every connected component is a triangle or a star, including isolated vertices. Indeed, a cycle has length at most three and a triangle with any attached edge gives a four-vertex path. A remaining tree has diameter at most two. No component too small to supply a star can occur at a positive maximum. Moving all its vertices to an already used star creates new choices and loses none.

Fix two components with $t,u$ leaves and put $w(t)=\binom{t}{r}$. Their contribution, up to a constant, is
$$F(t,u)=A(w(t)+w(u))+B w(t)w(u).$$
Here $A,B$ count the ways to choose respectively $\ell-1,\ell-2$ stars elsewhere, with negative demands giving zero. At least one is positive. Suppose $r\le t\le u-2$.

A transfer from the larger to the smaller changes $F$ by
$$D(t)D(u-1)(u-1-t)
\left(\frac B r-A\frac{f(t)-f(u-1)}{u-1-t}\right),$$
where $D(j)=\binom{j}{r-1}$ and $f(j)=1/D(j)$. This follows by subtracting and using $w(j+1)-w(j)=D(j)$ and $w(j)/D(j)=(j-r+1)/r$.

The same transfer starting one step farther out, at $(t-1,u+1)$, uses $t-1,u$ in the divided difference. **That wider interval gives a strictly larger divided difference.** To see it, extend $f$ to real $x>r-2$ using
$$f(x)=(r-1)!\prod_{j=0}^{r-2}(x-j)^{-1}.$$
Its third derivative is negative by the product rule, so $-f'$ is strictly convex. The divided difference is its average over the interval. Widening about the same midpoint strictly increases the average, since the sum of values at symmetric points strictly increases with their distance from the midpoint.

If $A>0$, a nonnegative gain into $(t,u)$ therefore forces a strictly positive gain out of it. If $A=0$, both gains are positive. Thus $(t,u)$ cannot be optimal. Both comparison graphs are allowed, even if $t-1$ leaves would no longer supply a copy. This proves the rule.

## Taking the limit without losing large component counts

Normalize by $n^{r\ell}/(r!)^\ell$. For each fixed $m$ the normalized count tends to
$$b_m=\binom{m}{\ell}m^{-r\ell}.$$
It is always at most $b_m$ because each balanced component has fewer than $n/m$ leaves. Since $b_m\to0$, there is no escaping maximum at growing $m$. A unique maximum of the constants wins for every sufficiently large $n$.

The ratio $b_{m+1}/b_m$ exceeds one just when
$$\frac{-\log(1-\ell x)}{-\log(1-x)}>r\ell,\qquad x=\frac{1}{m+1}.$$
For $\ell>1$ the quotient strictly increases in $x$. In the log series it is the weighted average of $\ell^j$ with weights $x^j/j$ for $j\ge1$. Differentiating with respect to $\log x$ gives the positive covariance of $j$ and $\ell^j$ (pair the terms in either order). For $\ell=1$ the quotient is one. No adjacent equality is possible since it would give $(m+1-\ell)(m+1)^{r\ell-1}=m^{r\ell}$ with coprime $m,m+1$. Thus the constants increase up to a unique winner and then decrease.

Consequently $m=\ell$ wins eventually exactly when the first ratio is below one. Its logarithm at a real argument $s=\ell$ is
$$g(s)=\log(s+1)-rs\log(1+1/s).$$
For $1\le s\le r$ this is negative since $s\log(1+1/s)$ increases from $\log 2$ and $r+1<2^r$. For $s\ge r$, using $\log(1+1/s)<1/s$ gives $g'(s)>(1-r/s)/(s+1)\ge0$. Also $g(s)\to\infty$. This proves the cutoff.

## Rounding makes the winner switch back

For $a=4,\ell=18$ the exact optimum has this many components.

| Vertices | 72–4,387 | 4,388–4,389 | 4,390–4,397 | 4,398 onward |
|---|---:|---:|---:|---:|
| Components | 18 | 19 | 18 | 19 |

This last table has a short **computer-assisted** proof. Run `python3 -IB verify.py` for the [integer certificate](verify.py). It checks the exact rule from 72 through 9,999, pruning only by the decreasing upper bounds $b_m$. For $n\ge10000$ the lower bound $b_{19}(1-76/n)^{54}$ exceeds $b_{20}$ and hence all later bounds. The lower bound uses the smallest possible falling-factorial term in a balanced component of order at least $\lfloor n/19\rfloor$.

For any starting point $4398\le s<4398+342$, the difference between the 19- and 18-component counts at $s+342j$ is a polynomial of degree at most 54 in $j$, since both remainders are fixed. Its first 55 values suffice. Every forward difference of order zero through 54 at zero is positive. These are the coefficients of $\binom{j}{i}$ in Newton's formula, proving positivity for every integer $j\ge0$.

Run `python3 -IB independent.py` for a [separate enumeration](independent.py) of all allowed component profiles through 30 vertices for $4\le a\le8$, and a check of the two counts near the switches by multiplying the generating factors one at a time. The general balancing and threshold proofs do not rely on the computations.
