# The full variance of the number of formal concepts

**Q426 · proposed answer to [Bodini, §7, p. 22](https://arxiv.org/pdf/2612.13217v2#page=22).** A formal concept is an all-one rectangle that cannot be enlarged by adding any row or column. Rows and columns need not be consecutive. In an $m$ by $n$ table of independent Bernoulli entries of fixed parameter $p\in(0,1)$, let $C$ count all concepts, $T$ count the ones, and $\mu=\mathbb E C$. Suppose $\ln m=\alpha\ln n+O(1)$ for fixed $\alpha>0$. Set
$$
 N=\ln n,\quad H=\ln N,\quad L=\ln(1/p),\quad
 X=\ln m/L,\quad Y=N/L,\quad
 v=\frac{1-p}{p}\frac{(XY)^2}{nm}.
$$
Then
$$
 \operatorname{Var}C\sim\mu^2 v,\qquad
 \frac{C-\mu}{\mu\sqrt v}
 =\frac{T-nmp}{\sqrt{nmp(1-p)}}+o_{L^2}(1).
$$
The limit is standard normal. The paper proves concentration from a restricted second moment. To pass to the full variance we must bound rare pairs on a much smaller scale than $\mu^2$. In particular, a small **mean** contribution alone does not justify discarding a family.

## 1. Reducing the range in mean square

Write $x,y$ for the numbers of columns and rows. The expected count at that size is
$$
 w(x,y)=\binom nx\binom my p^{xy}(1-p^y)^{n-x}(1-p^x)^{m-y}.
$$
This is the source's first moment, by testing one extra row or column at a time. The at most two empty-side concepts can be added separately. Evaluating at rounded $X,Y$ gives $\ln\mu\ge LXY-O(NH)$.

Restrict to the window
$$
 X-AH\le x\le N^B,\qquad Y-AH\le y\le N^B
$$
for large fixed $A$ and then $B>AL+4$. Call the count $Z$ and its mean $W$. Throughout, negligible relative to a reference quantity means smaller by a factor $O(n^{-D})$ for every fixed $D$.

* The column set determines the row set, and conversely. Below either lower cutoff the deterministic count is at most $\exp(LXY-AH\min(\ln n,\ln m)+O(H))$ times a constant. For large enough $A$ this is negligible relative to $\mu$.
* For each remaining size with $x\ge y$ and $x>N^B$, call its count $J$. Deterministically $J\le m^y$, so $\mathbb E J^2\le m^y\mathbb E J$. If $y>C_0 N$ for a sufficiently large constant $C_0$, the first moment bound $n^x m^y p^{xy}$ gives $\mathbb E J^2\le \exp(-Lxy/2)$. If $y\le C_0N$, a given row set has a binomial number of common columns of mean $np^y\le N^{AL}$. Thus $\mathbb E J^2\le m^{2y}(e N^{AL}/x)^x$, again negligible. Exchange rows and columns for the other order.

There are only polynomially many sizes. The triangle inequality in $L^2$ gives $\|C-Z\|_2$ negligible relative to $\mu$, hence $W\sim\mu$. The estimate $w(x,y)\le e^{LXY}$ follows by choosing just the smaller side when $x\le X$ or $y\le Y$, and otherwise using
$$
 n^x m^y p^{xy}=\exp(LXY-L(x-X)(y-Y)).
$$
Consequently $\ln\mu=LXY+O(NH)$.

## 2. Where the weights are

Use the distribution $w/W$ on the window. We need
$$
 x/X,y/Y\longrightarrow 1\text{ in every fixed moment},\qquad
 \mathbb E_w[(mp^x)^j+(np^y)^j]=O(H^j)
$$
for each fixed positive integer $j$. Here is a direct localization proof allowing arbitrary powers of $N$ as a saving, following the coordinates of the source.

Put $a_0=L(X-x)$, $b_0=L(Y-y)$, $\beta_x=\ln X/L$, $\beta_y=\ln Y/L$, $h(x)=x\ln x-x$ and $G=LXY-h(X)-h(Y)$. Both $\beta$'s are of order $H$. The binomial upper bound $(en/x)^x$, the tangent inequality for $h$ and the two maximality factors give, uniformly,
$$
 \ln w\le G+(\beta_x a_0-e^{a_0})+(\beta_y b_0-e^{b_0})-a_0b_0/L+o(1).
$$
Indeed $e^{a_0}=mp^x,e^{b_0}=np^y$ grow at most polynomially in $N$ on this window. At integers nearest to $a_0=\ln\beta_x$, $b_0=\ln\beta_y$ in the respective lattices, Stirling's formula and $\ln(1-z)=-z+O(z^2)$ give
$$
 \ln W\ge G+\sum_{i=x,y}(\beta_i\ln\beta_i-\beta_i)-O(H).
$$
Rounding changes each parenthesis by $O(H)$ and the mixed term there is $O((\ln H)^2)$.

For $a_0,b_0\ge0$ the mixed term is nonpositive. Deviating by $d$ from $\ln\beta$ costs $\beta(e^d-1-d)$ in that coordinate. If both are negative the upper bound is at most $G+o(1)$. For $a_0\ge0>b_0$ and $a_0\le\ln Y$, the $b_0$ and mixed terms together contribute at most zero. This loses an entire peak of order $H\ln H$. If $a_0>\ln Y$, instead use
$$
 \ln w\le\ln\binom nx\le G+h(Y)-a_0(Y-\beta_x)\le G-Y+O(H^2).
$$
The last remaining sign pattern follows by exchange. Thus for each $D>0$ a sufficiently large fixed box about the two peaks leaves normalized mass $O(N^{-D})$ outside, even after summing over the polynomially many sizes in **$N$**. All the desired moments follow because the quantities in question grow at most polynomially in $N$.

## 3. Overlaps that take up half a side

Consider ordered pairs of rectangles in the window, with sides $x,y$ and $x',y'$ and intersection sizes $a$ columns, $b$ rows. Positions are chosen independently and uniformly at fixed sizes. The probability of this intersection type is at most
$$
 (xx'/n)^a(yy'/m)^b/(a!b!).
$$
Count common subsets to see this. We first bound the **joint expectation** from $a\ge X/2$ or $b\ge Y/2$.

If $a\ge X/2$ and one of $x,x'$ is at most $5X/4$, choose the other concept first. Given it, there are at most $\exp(O(NH)) n^{3X/4}$ possible small column sets, since at most $3X/4$ columns are new and the first set has size at most $N^B$. Each determines its rows. Multiplying by $W$ is negligible relative to $W^2$. Apply the same argument to the row side. Hence on each side the overlap is either below half or both sizes exceed five quarters of the corresponding reference size.

For all pairs left, including the small overlaps used later, the joint probability divided by the product of the two marginal probabilities is at most
$$
 p^{-ab}\exp\!\left(O\left(
 np^{y+y'-b}+mp^{x+x'-a}+
 x'p^y+xp^{y'}+y'p^x+yp^{x'}\right)\right)
 =(1+o(1))p^{-ab}.
$$
Indeed, keep both internal all-one tests and only maximality tests outside the union of the columns and outside the union of the rows. For each outside column the joint failure probability is $1-p^y-p^{y'}+p^{y+y'-b}$, and similarly for rows. Dividing out the dropped tests gives the last four terms. The exponent tends uniformly to zero since $x+x'-a$ is at least $3X/2-2AH$ or exceeds $5X/4$, and similarly for the rows.

Combining this with the intersection bound costs a factor at most
$$
 \exp(-L(aY+bX-ab)+O((a+b)H))
$$
relative to $ww'$. Here and below $w'=w(x',y')$. If only $a$ is large, $aY+bX-ab\ge aY/2+bX$, which suffices. Likewise if only $b$ is large.

When both are large write $s=x/X-1$, $t=y/Y-1$ and similarly $s',t'$. All four exceed $1/4$. Use $ww'\le\exp(LXY(2-st-s't'))$. With $\lambda=a/X,\nu=b/Y$, the combined loss in units of $LXY$ is
$$
 st+s't'+1-(\lambda-1)(\nu-1)\ge 3/4+(st+s't')/2.
$$
If both overlaps are above their reference sizes their excess product is bounded by each of $st,s't'$. If both are below, the product is at most $1/4$, and in the mixed case it is nonpositive. This bound absorbs the error $O((a+b)H)$ even for large sizes because $\lambda+\nu=O(1+st+s't')$ and $H=o(N)$. The loss of order $N^2$ also absorbs $O(NH)$ from the lower estimate on $W$. Summing over sizes and overlaps in the window leaves a negligible contribution.

## 4. Small overlaps down to a single cell

From now on $a<X/2,b<Y/2$. For covariance we use the probability ratio **minus one**. Average this excess over positions and the two independent size weights $w/W,w'/W$.

**Both sides overlap.** At $(1,1)$ the excess is at most $1/p-1+o(1)$. Its weighted contribution is at most $(1/p-1+o(1))(\mathbb E_w xy)^2/(nm)\sim v$. For positive $a,b$ with $a+b$ above a sufficiently large constant, use $aY+bX-ab\ge 3(aY+bX)/4$ in the preceding exponential bound. This geometric tail is $o(v)$. The finitely many remaining pairs other than $(1,1)$ each cost at most a fixed power of $N$ times $n^{-a}m^{-b}=o(v)$ even with that power included.

**Columns only.** For $a>0,b=0$, outside column tests are exactly independent. Keep all column tests. In the crossed block of columns in the second set only and rows in the first, their entries are fresh for these column tests. The analogous reverse block is disjoint. Drop only row tests against rows in the other rectangle. The ratio is therefore at most
$$
 \exp(O(mp^{x+x'-a}+y'p^x+yp^{x'})).
$$
For $a=1$ the exponent is uniformly small. Multiply it by $xx'/n$ and average. By the moments in §2 and Cauchy–Schwarz this gives
$O(X^2(H^2+YH)/(nm))=o(v)$.
For $a\ge2$ the excess is at most $N^{O(1)}p^{-a}/m$, using the window bounds, and geometric summation against $(xx'/n)^a$ gives $N^{O(1)}/(n^2m)=o(v)$. Rows only follow by symmetry.

**Neither side overlaps.** All dependence is in the two crossed blocks. On a block of $x$ columns and $y'$ rows, let the bad events be that some full row exists and that some full column exists. Their joint probability is at most $xy'p^{x+y'-1}$ by counting the choices of the two lines. Complementing both events preserves covariance. The marginal probabilities of no full line in the respective directions tend uniformly to one, so the ratio for this block is at most $1+O(xy'p^{x+y'-1})$. Multiply by the analogous ratio for the other block. The averaged excess is $O(XY H^2/(nm))=o(v)$.

## 5. Why the upper bound is attained

We have proved $\operatorname{Var}Z\le(1+o(1))W^2v$. For a matching lower bound, use the total number of ones. Conditioned on a particular rectangle being a concept, $xy$ entries are forced to one. Each of the $n-x$ other columns has $y$ entries conditioned not to be all ones. Each of the $m-y$ other rows has the corresponding restriction on $x$ entries. The remaining cells are free. Therefore
$$
 \frac{\operatorname{Cov}(Z,T)}{(1-p)W}
 =\mathbb E_w\left[xy-(n-x)\frac{y p^y}{1-p^y}
 -(m-y)\frac{x p^x}{1-p^x}\right]\sim XY .
$$
The two losses are $O((X+Y)H)$. Dividing the squared covariance by $nmp(1-p)$ gives the matching lower bound. The residual after linear projection thus has variance $o(W^2v)$. Section 1 transfers the result to $C$, and the binomial central limit theorem finishes the proof.

## Independent checks

Run `python3 -IB verify.py`. It enumerates binary tables including empty-side concepts, compares the first moment and covariance with closed forms, and recomputes the second moment by inclusion–exclusion on every ordered pair. It checks finite dependencies, without testing a limit by simulation. The argument assumes fixed density and polynomially related dimensions.
