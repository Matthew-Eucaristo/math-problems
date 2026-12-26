# A smaller admissible permanent factor at a nonuniform row

[The Nguyen, §11, Question 5, p. 19](https://arxiv.org/pdf/2612.40351v1#page=19) asks whether the random-order factor $R$ is minimal at nonuniform rows among symmetric functions $N$ invariant under padding by zeros and satisfying

$$
\operatorname{per} A\le\prod_i N(A_i)
$$

for every nonnegative square matrix. Here $\operatorname{per} A=\sum_\sigma\prod_i A_{i,\sigma(i)}$.

**Pointwise answer.** Set $t=201/200$, $a=(t,1,1)$ and $P=t^3+3t+2$. The smallest possible value at $a$ is $P^{1/3}$, strictly below $R(a)$. Our factor takes the row sum away from the distinguished ray. We make no claim of simultaneous improvement at all row vectors.

Specifically, a special row is any permutation of $c(t,1,1,0,\ldots,0)$ with $c>0$. Set $N=cP^{1/3}$ there, and $N=\sum_j a_j$ on every other row. This is symmetric, positively homogeneous and invariant under adding zeros.

## 1. A gap for sparse supports

Let $B$ be a square binary matrix with a perfect matching, all row degrees at most three, and no three rows containing the same three ones. Column degrees are unrestricted. We prove

$$
\operatorname{per} B\le \big[6^{1/3}(2/3)^{1/60}\big]^m
$$

for $m$ rows. The empty matrix satisfies this too.

Choose a uniform perfect matching $M$. Name column $M(v)$ by its owner $v$, and write $u\to v$ if row $u$ contains that column. Each vertex has a loop. Call $u$ bad when some arrow $u\to v$ lacks its reverse. Let $D$ count degree-three rows and $Z$ count bad rows.

### Switching gives an average of at least D/5 bad rows

Consider a degree-three row $u$ which is not bad. Its two other neighbors $v,w$ have arrows back to $u$. At least one arrow between $v,w$ is absent, since otherwise these three rows contain the same three ones. Order them deterministically so $v\not\to w$. Swap the columns matched to $u,v$. This gives another perfect matching. In its new naming,

* $w\to v$ since $w$ had an arrow to $u$,
* $v\not\to w$ since column $M(w)$ did not move,
* $v\to u$ since $v$ had a loop.

Thus we have produced a matching with a marked bad row $w$. Given this image, there are at most two non-loop choices for $v$ from $w$ and then at most two for $u$ from $v$. The inverse swap now determines everything. Counting marked matching pairs, the number with a good degree-three mark is at most four times the number with a bad mark. Since the remaining degree-three marks are bad, $D\le5\mathbb E Z$.

### Each bad row forces an entropy loss

Reveal the matching in an independent uniform row order. Let $K_u$ be the number of row $u$'s unused allowed columns at its reveal. The conditional entropy is at most $\log K_u$. Averaged over the order with the matching fixed, $K_u$ is uniform on $1,\ldots,d_u$, where $d_u$ is its degree, since the position of $u$ among the owners of its allowed columns is uniform.

For a bad $u$, fix one witness $u\to v$ with $v\not\to u$. Require all non-loop neighbors of $v$ to come before $u$, and $v$ to come after $u$. There are at most two such neighbors and neither is $u$. This event has probability at least $2!/4!=1/12$. At that history $v$ has just one possible column remaining, namely $M(v)$. Although counted in $K_u$, that column cannot be used by $u$ in any completion. This shortage is a property of the observed history, so the entropy bound improves by at least $\log(K_u/(K_u-1))\ge\log(3/2)$ there. We need only one such event per bad row.

By the entropy chain rule for the uniform matching,

$$
\log\operatorname{per} B
\le \sum_u\frac{\log(d_u!)}{d_u}
-\frac{\log(3/2)}{12}\mathbb E Z.
$$

The $D$ rows of degree three therefore cost at most $D(\log(6)/3-\log(3/2)/60)$ after the loss. The lower degrees already cost at most $\log(2)/2$ per row, which is smaller. Exponentiating gives the asserted gap.

## 2. The bound for arbitrary matrices

Expand the permanent over the choices in all nonspecial rows first. Only injective choices contribute. Their total weight is at most the product of their row sums. In each surviving square submatrix divide out the special row scales $c$. Each remaining row is a restriction of a permutation of $(t,1,1,0,\ldots)$.

If there are three rows sharing three nonzeros, they exhaust their three columns in every matching. Their permanent is at most $P$. Indeed, expand each of these rows as an all-ones row plus $t-1$ in one position. The contributions indexed by a set of chosen heavy positions are zero if columns repeat and otherwise $(t-1)^k(3-k)!$ for a set of size $k$. All contributions are simultaneously maximized with heavy entries on the diagonal, giving $P$. Factor out this block and delete its rows and columns. Repeat until no triple remains.

A remainder of order $m$ with no matching contributes zero. Otherwise its permanent is bounded by $t^m$ times the support permanent. Since $2\cdot201^{60}<3\cdot200^{60}$, the gap in Section 1 bounds this by $6^{m/3}\le P^{m/3}$. Restoring the scales and summing proves admissibility of $N$. Conversely the three-by-three matrix with diagonal $t$ and off-diagonal entries one forces every admissible symmetric factor to have value at least $P^{1/3}$ at $a$.

## 3. Why R is strictly larger

For a probability vector $p$ write $p(U)=\sum_{j\in U}p_j$. The paper defines

$$
\Lambda(p)=\sum_j p_j\,\mathbb E_\pi\log\frac{p(\pi_{\ge j})}{p_j},
\qquad
\log R(a)=\max_p\left(\Lambda(p)+\sum_j p_j\log a_j\right)
$$

with a uniform column order $\pi$ and $\pi_{\ge j}$ the suffix starting at $j$.

On the displayed three-by-three matrix choose a matching proportional to its weight. Let $p_i$ be row $i$'s marginal. As in Proposition 2.1 of the paper, reveal rows in uniform order. On the unused columns $U$, conditional entropy is bounded by cross-entropy against $p_i$ restricted and renormalized to $U$. Averaging gives $\sum_i\Lambda(p_i)$, since the induced column order for each fixed matching is uniform. Strict inequality holds if the two conditional laws differ at any positive-probability history.

Reveal row one first and observe column one. At row two, revealed next, the conditional odds for column two against column three are $t^2:1$. Its unconditional marginal odds on these two columns are $(t^3+t):(t+1)$, by summing matching weights. These differ since $t^2(t+1)-(t^3+t)=t(t-1)>0$. Consequently, writing $H$ for the matching entropy,

$$
\log P=H+\sum_{i,j}p_{ij}\log A_{ij}
<\sum_i\left(\Lambda(p_i)+\sum_j p_{ij}\log A_{ij}\right)
\le 3\log R(a).
$$

This proves the strict pointwise counterexample.

## Checks

[Switch.lean](Switch.lean) proves the switch, the two binary choices for recovery, the incidence arithmetic and the integer inequalities and three-row maximum. The entropy argument and its assembly are proved in prose. [verify.py](verify.py) independently tests small weighted row multisets and all matching-bearing full degree-three supports without repeated triples in orders four and five. It checks the preimage bound and the gap using integers.

```sh
lean -DwarningAsError=true Switch.lean
python3 verify.py
```

Use Lean 4.37.1 and Python 3.10 or later.
