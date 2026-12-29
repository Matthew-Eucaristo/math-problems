# One unused point breaks a proposed Kneser classification

**Q361.** [Huajun Zhang, Conjecture A, p. 18](https://arxiv.org/pdf/2612.43430v1#page=18) proposes a form for **every** maximum union of $r$ intersecting families of $k$-sets on $n$ points, when $r\ge2$ and $n\ge2k+r$. The proposed answer here is **no**. It fails for
$$
 k=r,\qquad n=3r+1,\qquad r\ge8,
$$
and also at the three parameter choices with $r=3,4,5$ below. The argument leaves the exact unrestricted maximum open. It concerns the structural quantifier in Conjecture A, separate from Conjecture B at $n=2k+r-1$.

**Related work.** [Naserasr and Wang, §§2.1.2–3](https://arxiv.org/pdf/2612.42004v1#page=7) discuss majorities on disjoint triples, including a construction of Kiselev and Kupavskii, and a spare point at a different parameter. We use the same elementary ingredients. Our comparison is with the best of *all* Zhang parameter lists at $n=3r+1,k=r$ and with their point frequencies. The unused point simply gets weight zero in [the broader weighted setting](https://arxiv.org/pdf/2612.42004v1#page=4). This counterexample leaves the weighted conjectures there untouched.

## The short disproof on 25 points

Two vertices of the Kneser graph are adjacent precisely when their $k$-sets are disjoint. Thus a union of $r$ intersecting families can be colored with $r$ colors. When more than one family accepts a set, give it the first available color.

1. Split 24 points into eight triples. Leave a point $u$ unused. Accept an 8-set if it takes a majority of some triple. Two majorities of a triple intersect, so this is a valid union of eight colors.
2. An omitted set uses at most one point from each triple. Without $u$ there are $3^8$ such sets. With $u$ there are $8\cdot3^7$. Altogether **24,057** of the $\binom{25}{8}=1,081,575$ vertices are omitted.
3. The best construction of the proposed form also omits 24,057 vertices. But there the **largest** number of omissions through a single point is 12,393. Our point $u$ occurs in **17,496**. No relabelling can reconcile them.

Here is the logic of the tie. If every maximum union had the proposed form, some such union would attain the true maximum. Its size could then be no greater than $1,081,575-24,057$. The union in step 1 would itself be maximum, contradicting step 3. If a larger union exists, the proposed form already misses it.

## Checking every allowed form

The paper partitions **all** $n$ points into $r$ nonempty blocks. In a block of size $m$ choose a point $z$ and a threshold $1\le h\le\lfloor(m+1)/2\rfloor$. A set wins this color if it takes at least $m-h+1$ points, or takes at least $h$ including $z$.

Count losing traces instead. For $j<h$ any $j$ points lose. For $h\le j\le m-h$ they must avoid $z$. Beyond this nothing loses. The polynomial is
$$
 P_{m,h}(x)=
 \sum_{j=0}^{h-1}\binom mj x^j+
 \sum_{j=h}^{m-h}\binom{m-1}j x^j .
$$
The omitted count is the coefficient of $x^k$ in the product of the $r$ polynomials. It depends only on the list of $(m,h)$ pairs. For step 3, enumerate nondecreasing lists of length eight with total block size 25. The only minimizer among the 5,960 lists has seven $(3,2)$ blocks and one $(4,2)$ block. This is a small finite check in [verify.py](verify.py).

On the 4-block, a losing pair must avoid $z$. Thus the omissions containing $z$ number $3^7$. Each other point of that block is in $3^7+2\cdot7\cdot3^6=12,393$ omissions. A point in a triple occurs in at most one third of all omissions by symmetry and the one-point restriction. This proves the claimed discrepancy. The script also checks both omission counts and all 25 frequencies by visiting the 8-sets directly.

## An infinite sequence

Use $r$ triples and the unused point $u$. Again the union is legal and the number omitted is
$$
 T_r=3^r+r3^{r-1}.
$$
The block system with $r-1$ copies of $(3,2)$ and one $(4,2)$ gives the same count, since
$$
 P_{3,2}=1+3x,\qquad P_{4,2}=(1+x)(1+3x).
$$
Its distinguished point occurs in $3^{r-1}$ omissions and each ordinary point of the 4-block in $3^{r-1}+2(r-1)3^{r-2}$. Each triple point is in at most $T_r/3$. All these are less than $r3^{r-1}$ for $r\ge8$. It remains to show this parameter list uniquely minimizes the omissions within the proposed class.

### A reduction for the finite range

Call $w=m-1$ the cost of a block. The total cost is $2r+1$. Write $w=2a+\eta$, $\eta\in\{0,1\}$. At the largest threshold $h=a+1$, Pascal's identity gives
$$
 P_{m,h}=(1+x)^\eta Q_a,\qquad
 Q_a=\sum_{j=0}^a \binom{2a+1}{j} x^j .
$$
At threshold one $P_{m,1}=(1+x)^w$. Thus all linear factors may be pooled. For the other thresholds $2\le h\le a$ a coefficientwise lower bound is
$$
 U_w=1+(w+1)x+\sum_{j=2}^{a+1+\eta}\binom wj x^j .
$$
Indeed $m-h\ge a+1+\eta$. All coefficients are nonnegative.

For $9\le r\le25$ the following finite certificate even drops the restriction on the number of blocks.

* Enumerate multisets of $Q_a$ of cost $2a$ for $a\ge1$ and $U_w$ of cost $w$ for $w\ge4$, stopping at cost $2r+1$. Fill the remaining cost with linear factors $1+x$.
* Compare the coefficient of $x^r$ to $T_r$. Across the 17 orders this gives 2,038,256 comparisons. Only $Q_1^r(1+x)$ attains equality in each order, and none is smaller.

Restoring the original $r$ blocks, all $r$ must supply a $Q_1$. Exactly one must supply the extra linear factor as well. This gives the stated unique list. The case $r=8$ uses the direct check above. An independent [C++17 check](profiles.cpp) retains every intermediate polynomial exactly and covers all $8\le r\le25$.

### A proof without enumeration for every $r\ge26$

Keep the notation $w=2a+\eta$ and call a block full if $h=a+1$. Every other block has $a\ge1$. Let $q=10/9$ and define
$$
 L_a=\frac{\binom{2a+1}{a}}{3^a}.
$$
We have $L_0=L_1=1$ and $L_a\ge q^{a-1}$ for $a\ge1$, since $L_{a+1}/L_a=(4a+6)/(3a+6)\ge q$ there.

Use the following two coefficientwise estimates.

* In a full block keep just $(1+x)^\eta$ times the top term $3^a L_a x^a$ of $Q_a$ and, if $a>0$, also one third of that coefficient at degree $a-1$. The actual ratio of these two coefficients in $Q_a$ is $a/(a+2)\ge1/3$.
* In every other block keep
$$
 3^{a-1}L_{a-1}x^{a-1}(1+x)^{2+\eta}.
$$
  To verify this, the losing coefficients through $a+1+\eta$ are at least $\binom{2a+\eta}{j}$. For $\eta=0$ the three coefficients at $a-1,a,a+1$ are at least $\binom{2a}{a}/2$ times $1,2,1$, since $a/(a+1)\ge1/2$. Multiplication by $1+x$ proves the same estimate for $\eta=1$ by Pascal's identity. The prefactor is $\binom{2a}{a}/2=3^{a-1}L_{a-1}$.

Write $\sum\eta=2t+1$, let $b$ count the blocks that are not full and put $d=t+b$. For each block put $v=a$ if full and $v=a-1$ otherwise. Then $\sum v=r-d$. Let $p$ count the full blocks with $a>0$, and put $E=\sum\max(v-1,0)$. At most $p+b$ of the $v$ are positive, so
$$
 E\ge r-p-2d.
$$

The retained polynomial has a factor $(1+x)^{2d+1}$, a power $x^{r-d}$, a constant $3^{r-d}\prod L_v$, and the factor $(1+x^{-1}/3)^p$. In extracting $x^r$, keep the contributions with zero, one and two downward steps. The required binomial coefficients at $d$ and $d+1$ are equal, and the one at $d+2$ has ratio $d/(d+2)$. Thus the omitted count divided by $3^r$ is at least
$$
 L_d q^E B,\qquad
 B=1+\frac p3+\binom p2\frac{d}{9(d+2)} .
$$

**If $p<10$**, then $1+p/3\ge q^p$ (check the ten integers). The lower bound is at least $q^r L_d q^{-2d}$. The ratio formula for $L_d$ shows that $L_d q^{-2d}$ is minimized at $d=5$. At $r=26$ we have $q^{16}L_5>29/3$. Each further step multiplies this bound by $q$, faster than $1+r/3$ grows.

**If $p\ge10$ and $d\ge1$**, then $B\ge1+p/3+5/3\ge6$. Since $L_d q^E\ge 1+(d-1+E)/9$, the bound is at least
$$
 1+p/3+5/3+2(d-1+E)/3>1+r/3,
$$
using $r\le p+2d+E$.

**If $p\ge10$ and $d=0$**, then $E=r-p$ and $B=1+p/3>3$. Hence $q^E B>1+r/3$ unless $E=0$. Equality requires $p=r$, all blocks full, each $a=1$, and exactly one $\eta=1$. This is precisely the proposed minimizer. The argument for all $r\ge26$ is complete.

## Three smaller color counts

Use strict majority in each listed odd block and again ignore one point. For every minimizing parameter list of the proposed form we count omissions through one fixed point by replacing its block factor by the polynomial of losing traces containing that point. This distinguishes the families even if the blocks can be renamed.

| $(r,k,n)$ | Odd sizes | Lists tested | Minimum omitted in proposed form, also attained here | Largest point frequency there | Frequency at $u$ here |
|---|---|---:|---:|---:|---:|
| $(3,16,36)$ | 11, 11, 13 | 13,023 | 1,164,215,052 | 556,448,508 | 797,945,148 |
| $(4,12,29)$ | 7, 7, 7, 7 | 15,553 | 5,102,125 | 2,443,875 | 3,601,500 |
| $(5,10,26)$ | 5, 5, 5, 5, 5 | 12,246 | 350,000 | 170,000 | 250,000 |

## Reproduce

Run `python3 -IB verify.py`. For polynomial multiplication the script evaluates at $2^{52}$ and reads off the digits. Of a trace and its complement **inside a block** exactly one wins by the threshold rule. Hence the sum of losing coefficients is $2^{m-1}$. All products used have cost at most 51, so digits never carry. The lower polynomials satisfy the same upper bound.

For an optional second calculation run `c++ -O3 -std=c++17 profiles.cpp -o profiles` and `./profiles`. It uses coefficient arrays and computes all 38,230,290 exact reduced profiles through order $r=25$ starting at eight. Both programs check the proposed class. Neither assumes that class contains a true maximizer.
