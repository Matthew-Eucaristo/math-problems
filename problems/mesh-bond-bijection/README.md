# A direct bijection for right big descents on 123-avoiders

Alice L. L. Gao, Sergey Kitaev, Yun Li, Artem Pyatkin and Lu-Xin Zhang, [Distributions and Wilf-equivalence of mesh patterns of length two on 123-avoiding permutations](https://arxiv.org/abs/2612.33903v1), [§7.4, p. 24, following Corollary 7.3](https://arxiv.org/pdf/2612.33903v1#page=24), ask for a direct bijection retaining the descent and endpoint refinements.

## Result

For a permutation $p$ avoiding 123, let $D(p)$ consist of the upper **values** $x$ of descending bonds $x,x-1$. Let $M(p)$ consist of the upper values of adjacent pairs of left-to-right minima. Their sizes are the paper's $B_{186}$ and $B_{59}$ respectively.

We construct a bijection $F$ on each $\mathrm{Av}_n(123)$ with

$$
M(F(p))=D(p),\qquad
\big(A_2,\operatorname{des},A_{104}\big)(F(p))
=\big(\operatorname{rbdes},\operatorname{des},A_{104}\big)(p).
$$

Here $A_2$ counts entries that are not left-to-right minima, and $A_{104}$ is 1 if the permutation is nonempty and ends away from 1, and 0 otherwise. A right big descent is counted for every adjacent drop of at least two and once more if $A_{104}=1$. The empty permutation is fixed. The map uses one comparison of colours for each unmarked value.

## Encoding by value

Colour the left-to-right minima L, and the remaining entries U. Each colour appears in decreasing order. Indeed two increasing U entries together with a smaller entry preceding the first would form 123. Conversely any shuffle of two decreasing sequences avoids 123.

Split a nonempty avoider into maximal decreasing runs, with $t$ ascents between them. The runs have the following cells, in positional order.

$$
L_0\mid U_1 L_1\mid U_2 L_2\mid\cdots\mid U_t L_t.
$$

Once a minimum appears in a decreasing run, all subsequent entries in that run are minima. Each ascent must go from L to U because U entries decrease. Thus $L_0$ and all the $U_i$ are nonempty, as are the $L_i$ up to $L_{t-1}$. Only $L_t$ for $t>0$ can be empty. Every entry of $U_i$ exceeds the last entry of $L_{i-1}$, which is still the current minimum throughout $U_i$.

Read the colours in **decreasing value order**, from $n$ down to 1. Mark the last value of every nonempty cell, that is, its smallest value. The markers alone form a Dyck word with U as up and L as down, possibly followed by one extra L. Indeed the $i$th U marker precedes the $i$th L marker by the preceding inequality. Every unmarked value has a later marker of its own colour, and every unmarked U also has a later L marker.

These conditions characterize the code words. To recover the cells, project onto each colour separately and cut just after every mark. Number the L cells starting at 0 and the U cells starting at 1, then concatenate them in the displayed positional order. The marker condition ensures that even the smallest $U_i$ value exceeds the last $L_{i-1}$ value. Thus the boundaries are ascents, all the U entries are nonminima, and each L entry is smaller than all preceding entries. Each colour decreases, so the permutation avoids 123. This construction recovers the exact marks and colours, proving bijectivity of the encoding. The empty word encodes the empty permutation.

## The map and inverse

Keep every marked colour and every marker position. For each unmarked $x$, give it colour L if $x$ and $x-1$ have the same original colour, and U otherwise. Decode the result.

To invert the rule, recover the original colours in **increasing** value order. Leave marks unchanged. An unmarked L means copy the recovered colour of $x-1$, and an unmarked U means take the other colour. Value 1 is always marked.

Both maps preserve the code conditions. An unmarked position has a later L marker regardless of its new colour. If there is a later U marker then either colour is allowed. In the final segment after the last U marker, or in the whole word if there are no U markers, all letters are L. This segment stays all L under either rule. The marker word is unchanged. The two maps are therefore inverse on valid codes.

For example, using capitals for marks and lowercase for unmarked entries,

```text
2716543   →   U u u u U L L   →   U l l l U L L   →   6542713
values        7 6 5 4 3 2 1       7 6 5 4 3 2 1
```

The bond upper values $6,5,4$ become exactly the upper values of the adjacent pairs of minima. Both permutations have four descents and end away from 1.

## Why the statistics transfer

A descending bond lies in a single cell. It cannot cross an ascent. At a boundary from $U_i$ to $L_i$ the last value of $L_{i-1}$ lies strictly between the two values, ruling out a bond. Thus $x$ is a bond upper value exactly when it is unmarked and $x-1$ has its colour. Those two consecutive values then occupy consecutive positions within the same cell. The forward rule turns precisely these upper values into unmarked L entries. These in turn are exactly the upper values of adjacent pairs of minima, proving the set identity.

The number of U markers is $t$, so the descent count $n-1-t$ is preserved for nonempty permutations. Having the extra L marker is equivalent to ending in 1, so $A_{104}$ is preserved as well. There are $t+1-A_{104}$ L markers. All other L entries are unmarked. Hence for $q=F(p)$,

$$
A_2(q)=n-(t+1-A_{104}(q))-|M(q)|
=\operatorname{des}(p)-|D(p)|+A_{104}(p)
=\operatorname{rbdes}(p).
$$

The same map takes ordinary big descents to $A_2-A_{104}$. With arrays indexed by value and cell, both directions take linear time and space.

## Bijective enumeration

This also answers Sergi Elizalde, Johnny Rivera Jr. and Yan Zhuang, [Problem 4.1, p. 26](https://arxiv.org/pdf/2408.15111v2#page=26), which asks for bijective proofs of [Theorems 2.13–2.14](https://arxiv.org/pdf/2408.15111v2#page=15).

Write $q=F(p)=m_1w_1\cdots m_rw_r$ with successive left-to-right minima $m_i$ and put $m_0=n+1$. Use the Dyck bijection (1) in [Gao et al., §3.1](https://arxiv.org/pdf/2612.33903v1#page=6). For each $i$ draw $m_{i-1}-m_i$ up steps followed by $1+|w_i|$ down steps. The path stays nonnegative because the entries through this block are at least $m_i$. Conversely the runs recover the minima and block sizes. Filling the other positions with the unused values in decreasing order works by exactly these same inequalities. Thus right big descents correspond to $n-r$ on Dyck paths with $r$ peaks. An ending UD, as opposed to DD, corresponds precisely to $w_r$ empty, or $A_{104}=0$.

For completeness let $H(n,k)$ count paths with $n-k$ peaks. Interpret a Dyck path as the contour of a rooted plane tree, so peaks are leaves. The preorder list of child counts has $n+1$ entries summing to $n$, with $n-k$ zeros. Subtracting one from each gives total $-1$. Exactly one cyclic shift has all proper prefix sums nonnegative, namely the shift starting just after the first minimum of the partial sums. This is precisely the list that reconstructs a tree by filling the next available child slot in preorder, starting with one root slot. No shift repeats since the total is $-1$. Choosing the zeros and composing $n$ into $k+1$ positive parts gives, for $n\ge1$,

$$
H(n,k)=\frac{1}{n+1}\binom{n+1}{k+1}\binom{n-1}{k}
=\frac{1}{k+1}\binom{n-1}{k}\binom nk .
$$

For ordinary big descents $k$, paths ending UD have $n-r=k$, while those ending DD have $n-r=k+1$. Removing the final UD whenever present is a bijection with paths of semilength $n-1$ preserving semilength minus peaks. The two disjoint classes therefore have total size, for $n\ge2$,

$$
H(n-1,k)+H(n,k+1)-H(n-1,k+1)
=\frac{2}{n+1}\binom{n+1}{k+2}\binom{n-2}{k}.
$$

Out-of-range counts are zero. At sizes zero and one the unique permutation has no descent of either kind.

## Verification scope

[The Lean file](Bonds.lean) proves `MeshBonds.bijection` for all lengths in the marked-word representation, including validity, both inverse laws, the upper-label masks and the three statistics. The equivalence of that representation with 123-avoiders and the interpretation of the masks, as well as the enumeration corollary, are proved above in writing. [The independent check](verify.py) constructs actual permutations, tests avoidance, checks both directions and computes the label sets and statistics directly for all 6,918 avoiders through size nine, including the empty permutation.

Use Lean 4.37.1 and Python 3.

```sh
cd problems/mesh-bond-bijection
lean -DwarningAsError=true Bonds.lean
python3 verify.py
```
