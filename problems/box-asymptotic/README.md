# How far below the random box count can a coloring go?

**Q342.** [Problem 2 of Alm and Miller](https://arxiv.org/pdf/2611.19635v1#page=13) asks for the asymptotic behavior of the minimum $m(n)$ of the number of monochromatic boxes in a two-colored $n\times n\times n$ grid. Let $R_n=\binom n2^3/128$ be the expectation for independent fair colors. We have
$$
\frac{m(n)}{\binom n2^3}\longrightarrow\frac1{128},
\qquad R_n-m(n)=\Theta(n^5).
$$
**The limit is already implied by [Cooper, Fenner and Purewal, Theorem 3.1 and Lemma 3.2](https://arxiv.org/pdf/0810.3019v1#page=4).** We include a proof to make the error term visible. We then give balanced and explicit constructions. On the subsequence $n=2^k-1$ they give
$$
 19-O(1/n)\ \le\ n(1-m(n)/R_n)\ \le\ 25+O(1/n).
$$
These are bounds on the correction. The optimal coefficient remains undetermined.

## Lower bound by slicing

Let $p_j$ be the smallest fraction of monochromatic boxes in dimension $j$ for side $n$, with $p_0=1$. Take a fixed coloring in dimension $j$. For each of the $M=\binom n2^{j-1}$ base boxes, count separately the slices on which it is all red or all blue. The resulting $2M$ counts sum to at least $nMp_{j-1}$. Each count $s$ contributes $\binom s2$ full boxes. Convexity gives, for large $n$,
$$
 p_j\ \ge\ \frac{n p_{j-1}^2/2-p_{j-1}}{n-1}.
$$
The right side is increasing for $p_{j-1}>1/n$, as holds at each fixed step for large $n$ by induction. Write $p_j\ge d_j(1-c_j/n-O(n^{-2}))$, starting at $(d_0,c_0)=(1,0)$. Expanding gives
$$
d_j=d_{j-1}^2/2,\qquad c_j=2c_{j-1}+2/d_{j-1}-1.
$$
The three pairs are $(1/2,1),(1/8,5),(1/128,25)$. Thus the saving below $R_n$ is at most order $n^5$.

## A saving at every large size

Independently on every line parallel to the first axis, uniformly choose a string as evenly split as possible. For odd $n$ choose which color gets the extra point by a fair coin. For a specified color and two specified positions, the probability of seeing that color twice is $(1-1/(n-1))/4$ for even $n$ and $(1-1/n)/4$ for odd $n$. A box samples four independent lines. Summing the two colors gives
$$
m(n)\le R_n(1-1/n)^4.
$$
Consequently the saving is at least order $n^5$ as well. This proves the asserted order and the limit.

## An explicit family with coefficient 19

Let $q=2^k\ge8$, $n=q-1$. Index each axis by the nonzero elements of the field of order $q$. Take any nonzero binary linear functional $L$ on that field, and color $(x,y,z)$ by $L(xyz)$. The coloring uses the field only as a way to specify a binary array.

Consider two ordered pairs of distinct indices on the last two axes. Their ratios $u,v$ both avoid 0 and 1. Rescaling $x$ by the first $y z$ reduces the four tests to the coefficients $1,u,v,uv$. The map sending a coefficient $a$ to the functional $x\mapsto L(ax)$ is linear and injective, since multiplication by a nonzero element is onto. Thus the rank of these tests equals the binary dimension of the span of the four coefficients.

If their rank is $d$, the number of available all-zero $x$'s is $q/2^d-1$, excluding zero. The number of all-one $x$'s is $q/2^d$ unless some odd number of coefficients sums to zero, in which case it is zero. This is exactly the consistency criterion for the four equations. Choose two different $x$'s in either class.

Let $e=1$ when $k$ is even and $e=0$ otherwise. The possibilities are

| Case | Number of ordered ratios | Pairs of $x$ |
|---|---|---|
| Rank 4 | $(q-2)(q-8)+8e$ | $(q/16-1)^2$ |
| Rank 3, equal coefficients | $2(q-2)-4e$ | $(q/8-1)^2$ |
| Rank 3, triple summing to zero | $4(q-2)-8e$ | $\binom{q/8-1}{2}$ |
| Rank 2 | $4e$ | $\binom{q/4-1}{2}$ |

To verify the counts, the sum of all four is $(1+u)(1+v)\ne0$. An equality means $v=u$ or $v=1/u$. Each of the four possible triples gives one allowed $v$ for each allowed $u$, by solving its linear equation. Two triple relations imply an equality by subtraction. An equality together with a triple forces $u^2+u+1=0$, whose two roots are present precisely when $3$ divides $2^k-1$. These roots and the two choices for $v$ give the four rank-two cases for even $k$. Each lies on one equality and two triple relations. Removing those overlaps gives the table.

There are $(q-1)^2$ choices of starting indices for each pair of ratios. Divide by four to forget both orders. Summing the table gives the exact number in this coloring,
$$
 B_q=\frac{(q-1)^2}{1024}
 \left(q^4-26q^3+(240+8e)q^2-896q+1024\right).
$$
For comparison $R_{q-1}=(q-1)^2(q-1)(q-2)^3/1024$. Dividing gives $B_q/R_{q-1}=1-19/n+O(n^{-2})$, as claimed. For example the $15^3$ construction has 2,025 monochromatic boxes. It is an upper bound, with no assertion of optimality.

[verify.py](verify.py) counts boxes directly from binary layers at sides 7, 15, 31 and 63, checks the ratio table through field order 128, and tests the lower and upper estimates using rational arithmetic.
