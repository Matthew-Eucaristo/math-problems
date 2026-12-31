# Why the slices fluctuate together

**Q427 · proposed answer to [Bodini, §7, p. 22](https://arxiv.org/pdf/2612.13217v2#page=22).** In the model of §6 take fixed $d\ge3$, fixed $p\in(0,1)$ and independent Bernoulli entries. Each axis has size $n_i$ with $\ln n_i=\alpha_i\ln n+O(1)$ for fixed $\alpha_i>0$. A closed box is an all-one product of sets maximal under adding a single index in any direction. Let $C_d$ count these boxes and $T$ count the ones.

Write $N=\ln n$, $L=\ln(1/p)$, $V=\prod_i n_i$, $P_{ij}=(\ln n_i)(\ln n_j)/L^2$, $P=\max_{i<j}P_{ij}$ and $\mu=\mathbb E C_d$. Then
$$
 \operatorname{Var} C_d\sim \frac{1-p}{p}\frac{P^2}{V}\mu^2,\qquad
 \frac{C_d-\mu}{\mu P\sqrt{(1-p)/(pV)}}
 =\frac{T-pV}{\sqrt{Vp(1-p)}}+o_{L^2}(1).
$$
In particular the limiting law is standard normal. A tie between large pairs of axes does not divide the variance by the number of tied families. Their leading fluctuations all use the same total $T$.

We use the [two-dimensional estimate](https://matthew-eucaristo.github.io/math-problems/explore/q426.html) proved in the companion note. The paper establishes dominance of two active directions in expectation. We need a reduction in **mean square**.

## Step 1. Compare with a sum of slice counts

For each $i<j$, freeze every other coordinate at a single index. Sum the two-dimensional closed rectangle counts over all $V/(n_i n_j)$ parallel slices and call the result $S_{ij}$. Let $S=\sum_{i<j}S_{ij}$ and $W=\mathbb E S$. By the planar estimate
$$
 \ln W=LP+O(N\ln N).
$$
We prove that $\|C_d-S\|_2/W=O(n^{-D})$ for every fixed $D$.

A box with an empty side must have all other sides full if closed, so these contribute at most $d$. We consider only boxes with positive sides from here through Step 1. Boxes with at most one side of size greater than one occur at most polynomially often, since fixing all but one side determines the remaining side by maximality. The same polynomial bound holds for such rectangles counted in the slice sums. A closed box with exactly two sides of size greater than one occurs exactly once in $S$.

**Extra rectangles in the slices.** A slice rectangle with both sides larger than one that can grow in a frozen direction survives in a second parallel slice. It remains maximal in the entrywise intersection of those slices, since an extension would work in the first slice. For a fixed pair the intersection has independent Bernoulli entries of density $p^2$. By the planar result the $L^2$ norm of its count is at most $\exp(LP/2+O(N\ln N))$. Sum this bound over polynomially many choices using the triangle inequality. Independence between the various intersections is unnecessary.

**Boxes with at least three active directions.** Sort the side sizes as $x\ge y\ge x_3\ge\cdots\ge x_d\ge1$ and put $w=x_3\cdots x_d\ge2$. We allow all permutations of axes. For bounded $w$, fix the actual last $d-2$ sets, in polynomially many ways. Every such closed box projects to a maximal rectangle in an independent table of density $p^w$, formed by intersecting the indicated slices. The preceding norm bound still holds, uniformly over any fixed finite range of $w$.

For large $w$ use a different bound. Take $A>1+\max\alpha_i$ and $P\ge b N^2$ for some $b>0$ and all large $n$. For fixed sizes let $J$ count the boxes. Choosing all but the largest set gives $J\le\exp((d-1)ANy)$. If $y\le\epsilon N$, choose $\epsilon>0$ so that $(d-1)A\epsilon<Lb/2$. This deterministic bound suffices. Otherwise ignore maximality in the expectation and use
$$
 \mathbb E J^2\le e^{(d-1)ANy}\mathbb E J
 \le\exp\{ANx+2(d-1)ANy-Lxyw\}.
$$
For $w>(2d+1)A/(L\epsilon)$ this is at most $e^{-ANx}$. All excluded counts thus have negligible norm even after summing over the polynomial number of size vectors and axis orders. This proves the reduction, in particular $\mu\sim W$.

## Step 2. First combine parallel slices, then combine directions

Let $W_{ij}=\mathbb E S_{ij}$. In each slice subtract its mean and its leading linear approximation from Q426. The residual is centered and has norm little-oh of the slice mean times $P_{ij}/\sqrt{n_i n_j}$. The parallel slices are independent, so adding residuals multiplies this norm by the square root of their number. Each cell occurs once in this family. Hence
$$
 S_{ij}-W_{ij}=
 \frac{W_{ij}P_{ij}}{pV}(T-pV)+o_{L^2}(W_{ij}P_{ij}/\sqrt V).
$$
There are only finitely many pairs. Add these identities by the triangle inequality. If $\alpha_i\alpha_j$ is below the maximum product, the planar mean estimate gives $W_{ij}/W=\exp(-\Omega(N^2))$. For the remaining pairs $P_{ij}/P\to1$. Consequently $\sum W_{ij}P_{ij}\sim WP$.

The reduction costs $o(\mu P/\sqrt V)$ after centering because $V$ grows polynomially. This proves the approximation, the variance and the limit by the binomial central limit theorem.

## Check

`python3 -IB verify.py` checks every binary $2\times2\times2$ tensor and every $2\times2\times3$ tensor. It compares direct one-index extensions with maximality under the full inclusion order, checks how the slice sum overcounts, and verifies the identity for totals used in Step 2. These checks concern the finite combinatorics, not the asymptotics.
