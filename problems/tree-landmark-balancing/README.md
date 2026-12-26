# Sharp branch-length bounds for random landmarks on trees

[Question 8.5 of arXiv:2612.35538v1, p. 30](https://arxiv.org/pdf/2612.35538v1#page=30) asks for sharper formulas or bounds in terms of terminal branches. Here the bounds are exact given **the order, the number of terminal branches at each branching vertex, and their total length there**. They hold for the whole stopping-time distribution.

## Two extremal trees

In a nonpath tree $T$ draw vertices independently and uniformly with replacement. Let $M$ be the first time that distances to the draws distinguish every pair of vertices. For each vertex $v$ of degree at least three, its terminal branches are paths to leaves with no intervening branching vertex, excluding $v$ from each path. Fix the connecting part of the tree and, at each $v$, the number $m_v$ and total length $L_v$ of these paths.

* For the **fastest** tree, make the lengths differ by at most one at each $v$.
* For the **slowest** tree, give all except one branch length one at each $v$ with any branches.

For every integer $j\ge0$,

$$\Pr(M_{\mathrm{fast}}>j)\le\Pr(M_T>j)\le\Pr(M_{\mathrm{slow}}>j).$$

The same bounds hold for the expectations. Equality of expectations at either end requires the indicated local shape at each $v$ with $m_v\ge3$. With two branches, **any** split of their fixed total has exactly the same distribution. Thus the inequalities also hold when the connecting part varies with the order and the specified local data fixed.

## Moving one vertex

By the resolving criterion in [Lemma 4.12 of the paper](https://arxiv.org/pdf/2612.35538v1), at most one terminal branch may be missed at each $v$. Consider two branch lengths $a+1$ and $b$ with $a>b\ge1$. Move one leaf $u$ from the longer branch to the shorter. Pair $b$ of the remaining long-branch vertices $P$ bijectively with the old short branch $Q$. Call the nonempty surplus $Z$.

| Branch | Before | After |
|---|---|---|
| Longer | $P\cup Z\cup\{u\}$ | $P\cup Z$ |
| Shorter | $Q$ | $Q\cup\{u\}$ |

A word of $j$ draws has probability $n^{-j}$. Count which words succeed. All requirements away from this pair stay fixed. If every other branch at $v$ is hit, a hit anywhere in the union suffices. If two or more others are missed, success is impossible. The only interesting case is one other missed branch, when **both** branches in the table must be hit.

In that case, for a word hitting $u$, missing $Z$, and hitting exactly one of $P,Q$, exchange paired letters throughout the word. Leave all other words unchanged. This rule is its own inverse, so it preserves the uniform distribution. Every formerly successful word is successful after transport. In particular the words that would lose their last hit in the long branch now hit $P$ and $u$.

If $m_v\ge3$, a word hitting $u$ and $Z$ but neither $P$ nor $Q$, missing exactly one other branch at $v$ and hitting every terminal branch elsewhere, exists at some finite length. It is fixed by the exchange and becomes successful only after the transfer. This gives strict gain for at least one time and therefore in the mean. The mean is finite since collecting all vertices suffices. When $m_v=2$ only the unchanged union test applies.

Repeated transfers terminate at balanced lengths because each decreases the sum of squares. In the opposite direction, moving vertices from any branch of length at least two to a longest other branch reverses such transfers, ending with all but one branch of length one. This proves sharpness and the equality assertions.

## Evaluating the bounds

For any proposed extremal lengths $b_{vi}$ let $A_{vi}=(1+x)^{b_{vi}}-1$ and $h=n-\sum_v L_v$. Use only vertices with $m_v>0$ in the product. As in the paper's Theorem 4.14, the number $R_s$ of resolving $s$-subsets is the coefficient of $x^s$ in

$$
(1+x)^h\prod_v\left(\prod_i A_{vi}+\sum_i\prod_{j\ne i}A_{vj}\right).
$$

Compute the numerical bound as $\sum_{s=0}^{n-1}\frac{n}{n-s}(1-R_s/\binom ns)$. At the time of discovering $s$ distinct vertices the set is uniform, and if unresolved the mean wait for the next new vertex is $n/(n-s)$. This also explains why changing the connecting part under the stated constraints does not matter.

For example a three-legged spider with lengths $(1,1,3)$ has seven resolving pairs. The balanced $(1,2,2)$ has eight. Both have six vertices.

## Checks

[Balance.lean](Balance.lean) proves the local implication and the involutive injection for arbitrary sample spaces equipped with the paired-letter swap. The construction on words and the tree interpretation are in the proof above. [verify.py](verify.py) directly computes all distance vectors for 244 transfers in spiders and trees with two branching vertices. It checks all subset sizes and strictness, without using the branch criterion to decide resolution.

```sh
lean -DwarningAsError=true Balance.lean
python3 verify.py
```
