# Möbius values and the shape of cycle intervals

The [last paragraph of Elizalde, Quail and Rombach](https://arxiv.org/pdf/2612.29990v1#page=33) suggests studying the Möbius function and topology of cycle-containment. We give a finite formula for **every interval**, a shorter calculation for consecutive cycle supports and some infinite families. In particular a gap of just two letters allows arbitrarily large Möbius values. The general topology remains open. The paper poses a research direction here. The computational question in this index is our precise formulation of one part of it.

## First examples

Write $T_n=(1,3,5,\ldots,2,4,6,\ldots)$, reading all odds up to $n$ and then all evens up to $n$. For every $m\ge4$,

| Open interval | Shape of its order complex | Möbius value |
| --- | --- | ---: |
| $(T_m,T_{m+2})$ | $m+1$ isolated points | $m$ |
| $(T_m,T_{m+3})$ | A connected graph with $2m$ independent cycles | $-2m$ |
| $(C,C\oplus C)$ for any single cycle of length at least two | Two contractible components | $1$ |

Here $\oplus$ places the second cycle on the next consecutive block of labels. The order complex has one vertex per interior element and a simplex for each nonempty chain. The Möbius value is its reduced Euler characteristic, as one sees by expanding the defining recurrence into alternating chains.

## Count occurrences, then correct for their overlap

In [Definition 2.1](https://arxiv.org/pdf/2612.29990v1#page=4), restriction $t|_S$ deletes letters outside $S$ from the cycles and renumbers survivors by rank. Allow the empty permutation. For $p\le t$ on $k$ and $n$ letters let $\mathcal O(p,t)$ be the family of $k$-subsets inducing $p$. Define
$$
D(p,t)=(-1)^{n-k}|\mathcal O(p,t)|,\qquad
C(p,t)=\sum_{\substack{\varnothing\ne F\subseteq\mathcal O(p,t)\\
                         \bigcup F=[n]}}(-1)^{|F|+1}.
$$
A missing letter in the union of all occurrences makes $C$ zero. The formula is
$$
\mu(p,t)=\sum_{r=0}^{n-k}(-1)^r
\sum_{p\le x_0<x_1<\cdots<x_r=t}
D(p,x_0)\prod_{i=1}^r C(x_{i-1},x_i).
$$
The $r=0$ term is $D(p,t)$. In particular one should not count all embeddings with just a sign. For $p=(1)(2)$ and $t=(1,2)(3,4)$, there are four occurrences but only two distinct middle elements, $(1)(2,3)$ and $(1,2)(3)$. The interval has value $2-1=1$.

**Proof.** Use ordinary upper triangular matrix multiplication on the finite interval. Write $\zeta(p,t)=1$ on comparable pairs and zero elsewhere. Grouping the subsets $S$ of the top by the standardized restriction gives
$$
(\zeta D)(p,t)=\sum_{S\subseteq[n]}(-1)^{n-|S|}
     [S\text{ contains some occurrence of }p].
$$
Transitivity of restriction holds because standardization preserves the relative order of the labels and deletion preserves the circular order in each surviving cycle. Expand the bracket by inclusion-exclusion. For a chosen nonempty family with union $U$, summing over $S\supseteq U$ gives $(1-1)^{n-|U|}$, hence precisely the covering rule. So $C=\zeta D$. Each diagonal entry of $C$ is one. Expanding the inverse of $I+(C-I)$ as a finite geometric sum gives $\mu=\zeta^{-1}=DC^{-1}$ and the displayed expression.

**Calculation.** Group the subsets by their induced permutation. For each group begin with coefficient 1 at the empty mask. For each occurrence $S$ take a snapshot of the coefficients and subtract each snapshot entry at $U$ from the current entry at $U\cup S$. These are the coefficients of the product of the factors $1-X^S$ with multiplication by union of masks. Subtract the full-mask coefficient from $[n=0]$ to get $C$. The table has at most $2^n$ entries even when the number of families is much larger. The implementation collects the chain sum by last edge using $\mu C=D$. This is an exponential algorithm.

The approach is related to the signed embedding term and correction in [Smith, Theorems 5.2–5.3](https://arxiv.org/abs/1705.08676v2). The direct argument above avoids needing hypotheses about how a pattern poset is encoded.

## When the supports are consecutive

Suppose each cycle of $t$ occupies an interval of labels. So does every restriction. List the standardized cycles in support order. A restriction deletes whole letters of this word or restricts individual letters to smaller nonempty cycles. Conversely all these choices can be made independently in the original blocks. Hence the principal ideal is a word ideal in generalized subword order over the alphabet of single cycles.

For clarity, the following is a specialization of [McNamara and Sagan, Theorem 1.1](https://arxiv.org/abs/1107.5070v2). Adjoin a zero to that alphabet, and let $\mu_0$ be its Möbius function. Align the lower word to the upper word $w$, inserting zeros so that each aligned letter $e_j$ is at most $w_j$. Sum, over these alignments, the products of
$$
\mu_0(e_j,w_j)+[e_j=0,\ j>1,\ w_j=w_{j-1}].
$$
The alphabet is locally finite, and adjoining zero gives $\mu_0(0,v)=-1$ for a singleton and zero for longer cycles, since there is a unique least nonempty letter. The formula above for general intervals supplies the single-cycle entries.

For equal numbers of blocks one simply multiplies the block values. For example the interval from $(1,2,4,3)$ to $(1,4,2,6,3,5)$ has six different middle cycles, obtained by deleting one letter. Their words starting with 1 are 12534, 13254, 13524, 14235, 14253 and 15243. Each contains the bottom. Thus repeating these two blocks $r$ times gives Möbius value $5^r$.

This description also proves the last row of the first table. A proper intermediate element must keep one entire $C$ and a nonempty proper restriction of the other. The two choices of intact block cannot be compared since both words have length two and their intact blocks are in opposite positions. Each part has a minimum, with the shorter block a singleton. Its complex is a cone. This gives disconnected intervals of arbitrarily large rank.

## Reading two ascending runs as a binary word

In a cycle count descents around the circle, including the return edge. Deletion cannot increase the number. Both $T_m$ and $T_n$ have exactly two for $4\le m\le n$, so every element between them does too. Cut the cycle at its descents, start at the minimum and call the two increasing runs 0 and 1. Now read the **labels in numerical order**, writing down the run of each. For example $(1,3,2,4)$ gives 0101.

Restriction corresponds exactly to binary subsequence containment up to interchanging the two symbols. Indeed, if two descents survive, both old increasing runs remain nonempty and their boundaries are still descents. Either run can now contain the least surviving label. Conversely a subsequence representing the smaller word, in either naming, selects the required cycle since the two increasing lists determine the cycle up to rotation. Every binary word containing an alternating subsequence of length $m$ encodes a cycle with two descents. That subsequence alone forces both boundaries to be descents.

Normalize the first bit to 0. Let $r$ be the number of constant runs of the **binary word** and $d$ the number of adjacent equalities, so its length is $r+d$. Its longest alternating subsequence has length $r$. Its shortest alternating superword up to exchanging bits has length $r+2d$, because each equal adjacency needs one spacer and inserting exactly those spacers suffices. Thus the interval condition is simply
$$
m\le r,\qquad r+2d\le n.
$$

Write $A_r$ for the alternating word with $r$ runs and $D_{r,i}$ for the word obtained by doubling its $i$th letter.

- For $n=m+2$, the middle elements are $A_{m+1}$ and the $m$ words $D_{m,i}$. This proves the first row.
- For $n=m+3$, those same elements form the lower level. Above them are $A_{m+2}$ and the $m+1$ words $D_{m+1,j}$. The vertex $A_{m+2}$ meets every lower vertex. Every $D_{m+1,j}$ meets $A_{m+1}$ by deleting one doubled letter. These edges form a spanning tree. Deleting a singleton at the start gives $D_{m,j-1}$ when $j>1$. Deleting one at the end gives $D_{m,j}$ when $j\le m$. Deleting an interior singleton loses two runs and falls below the threshold. These are all choices and give $2m$ additional edges. Contracting the tree gives a wedge of $2m$ circles.

## Checks and scope

Run `python3 -I -B verify.py` with Python 3.10+. It compares the signed-cover calculation on cyclic words with the ordinary interval recurrence on successor arrays for all 15,371 comparable pairs through size six, including diagonal and empty cases. It also checks the word-alignment formula on the 4,183 qualifying pairs, the two alternating families for $4\le m\le32$, all 33 choices of doubled cycles of lengths two through five and eight block products. These are finite cross-checks of written proofs. No formal verification or priority claim is made.
