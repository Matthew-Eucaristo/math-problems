# Gluing two lattices and selecting a lattice by number

For the rank-three series, Left to Solve already credits [A322599 by @ivillar](https://github.com/lefttosolve2/open-math-agents/pull/48165). That formal target starts from the known cubic. The two questions on gluing and indexing come separately from the paper.

Two questions at the end of Jukka Kohonen's [2018 paper, Section 8](https://arxiv.org/pdf/1804.03679v3#page=13) ask for the number of rank-four graded lattices with prescribed layer sizes and for an enumerator that returns the $i$th rank-three lattice. We give a finite bivariate formula for the first question and an algorithm with [working code](verify.py) for the second. Along the way we derive the series for [A322599](https://oeis.org/A322599).

We count up to order isomorphism. Rank is distance from the bottom along a saturated chain. All maximal chains have the same length. The bottom and top are unique. Atoms are just above the bottom, coatoms just below the top. A lattice requires a least common upper bound (join) and a greatest common lower bound (meet) for each pair.

## Why two valid layers can fail

Label the middle level $M=\{1,\ldots,m\}$. An atom is specified by the nonempty set of middle points covering it. A coatom is specified by the nonempty set of middle points it covers. Each side must cover $M$. For instance, take the following two levels of neighborhoods.

| Below the middle | Above the middle |
|---|---|
| Atom A touches 1 and 2 | Coatom C touches 1 and 3 |
| Atom B touches 3 | Coatom D touches 2 and 3 |

Each half works as a rank-three lattice on adjoining its missing extremum. After gluing, A and B have no common middle point, yet both C and D lie above them. They have no join.

## Exact gluing test

Keep just the neighborhoods of size at least two on each side, called blocks. Denote the resulting families by $L,U$. The following three tests are necessary and sufficient. Apply each with the sides in **both** orders.

1. **Intersections.** Two distinct members on the same side share at most one point, including when comparing two copies. Thus large blocks cannot repeat.
2. **Point and block.** For $S\in L$ and $i\notin S$, at most one block of $U$ contains $i$ and meets $S$.
3. **Disjoint blocks.** For disjoint $S,S'\in L$, at most one block of $U$ meets both.

For necessity consider joins of two atoms, of an atom and an unrelated middle point, and of atoms with disjoint neighborhoods respectively. Two incomparable minimal upper bounds would destroy the join. Reverse the order for meets.

Singletons can be ignored in these tests. In test 2 a lower singleton reduces the test to intersections in $U$. An upper singleton cannot witness the incidence in question. In test 3 a lower singleton reduces the test to test 2, and two reduce it to test 1. An upper singleton cannot meet disjoint sets. Thus the tests remain true after restoring any singleton multiplicities needed for coverage.

For sufficiency, two middle points have at most one common coatom by test 1. Their join is that coatom if present, otherwise the top. An unrelated atom and middle point work the same way by test 2. Disjoint atom neighborhoods work by test 3. The remaining subtle case is two atoms sharing one point $i$. **Every common coatom lies above $i$.** Indeed a coatom missing $i$ and meeting both neighborhoods would violate test 2 with the sides exchanged. Hence $i$ is the join. Comparable pairs, pairs with an extremum and incomparable pairs involving a coatom are immediate. Reversing the proof gives meets.

## A formula valid for all positive layer sizes

For any family $F$ set
$$r(F)=|F|+\left|M\setminus\bigcup F\right|.$$
Besides the blocks, install one singleton at every uncovered point. This is the least possible size of the side. Arbitrary extra singleton counts at the $m$ points now give every completion exactly once.

Let $\sigma$ permute $M$, let $C$ run through its cycles and put $E_\sigma(t)=\prod_C(1-t^{|C|})$. With $a$ atoms and $c$ coatoms the answer is
$$\sum_{a,c\ge1}R(c,m,a)x^a y^c
=\frac{1}{m!}\sum_{\sigma\in S_m}
\frac{\displaystyle\sum_{L,U} x^{r(L)}y^{r(U)}}{E_\sigma(x)E_\sigma(y)}.$$
The inner sum runs over **compatible** pairs fixed setwise on each side by $\sigma$. It is finite and depends only on $m$ and $\sigma$.

Indeed the only labels are the middle points. An isomorphism permutes them simultaneously, carrying the two multisets of neighborhoods along. Conversely the multisets determine all covering relations, including multiplicities of indistinguishable singleton neighbors. To be fixed, the extra counts must be constant around each cycle, independently above and below. Summing their geometric series and averaging the fixed counts by Burnside's lemma proves the formula. Taking two independent orbit counts would lose the relative placement of the layers.

Here are coefficients for three middle points, with rows indexed by $c$ and columns by $a$.

| $c$ | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|
| 1 | 1 | 3 | 8 | 13 | 20 |
| 2 | 3 | 15 | 39 | 72 | 117 |
| 3 | 8 | 39 | 104 | 193 | 314 |
| 4 | 13 | 72 | 193 | 365 | 598 |
| 5 | 20 | 117 | 314 | 598 | 982 |

For fixed $m$, the result is eventually a quasipolynomial in both arguments with periods dividing $\operatorname{lcm}(1,\ldots,m)$. In fact, for a permutation with $d$ cycles and that common multiple $p$, its denominator in each variable divides $(1-t^p)^d$. Expanding the latter's reciprocal gives degree at most $d-1$ per variable on each residue class after the bounded numerator shifts. Only the identity can give degree $m-1$ in both variables. The coefficient of $a^{m-1}c^{m-1}$ is the number of compatible labeled pairs divided by $m!((m-1)!)^2$. The labeled counts for $m=1,2,3,4$ are $1,4,56,1999$.

**Extension to any fixed interior.** Fix the sizes of all ranks between atoms and coatoms, with at least one such rank. Label these interior ranks and enumerate their possible covering relations. Use blocks on the lowest and highest interior ranks, now testing the entire minimally completed order for the lattice property. There are only finitely many block choices since no two blocks on the same side can share two points. Removing surplus singleton atoms leaves a lattice. Such an atom cannot be the join of two remaining elements, and if two remaining elements lie above it they both lie above its unique cover. Conversely adding an atom covered only by $i$ preserves old joins and meets by the same observation. Its join with any old nonzero element $v$ is $i\vee v$, and its meet with an incomparable element is the bottom. The dual holds at the other end. Mandatory singletons keep the order graded throughout. Burnside therefore works over the product of the interior symmetric groups, fixing also the interior relations. Use just the cycles on the respective boundary ranks in the two denominators. This argument gives rationality with arbitrary fixed interior sizes. The code evaluates the one-interior-rank case.

## Four coatoms in rank three

With only the lower family present, the middle points become coatoms. The sole restriction besides coverage is test 1. Use the same average with $U$ and its entire series factor deleted. For $m=4$ the following table gives the coefficients of $\sum_{\sigma L=L} t^{r(L)}$ by cycle type.

| Cycles | Multiplicity | $t$ | $t^2$ | $t^3$ | $t^4$ | $t^5$ | $t^6$ |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1111 | 1 | 1 | 19 | 46 | 24 | 6 | 1 |
| 112 | 6 | 1 | 5 | 8 | 8 | 2 | 1 |
| 22 | 3 | 1 | 3 | 6 | 4 | 2 | 1 |
| 13 | 8 | 1 | 1 | 1 | 3 | 0 | 1 |
| 4 | 6 | 1 | 1 | 0 | 2 | 0 | 1 |

One way to reproduce the table is to include the four-point block alone, or take only two-point blocks, or take a single triple and an arbitrary subset of the three edges from its missing point. Keep just invariant choices. For example the identity fixes $1+64+4\cdot8=97$ families.

Divide each row polynomial by $E_\sigma(t)$, multiply by its multiplicity and average over 24. This gives Colin Barker's proposed generating function for A322599,
$$\sum_{n\ge0}a_n t^n=\frac{t+3t^2+8t^3+17t^4+21t^5+21t^6+16t^7+7t^8+3t^9}{\prod_{j=1}^4(1-t^j)}.$$
Here $a_0=0$. The denominator expands to $1-t-t^2+2t^5-t^8-t^9+t^{10}$, proving
$$a_n=a_{n-1}+a_{n-2}-2a_{n-5}+a_{n-8}+a_{n-9}-a_{n-10}\qquad(n\ge10).$$

The [Left to Solve statement](https://lefttosolve.com/p/oeis-a322599) starts instead from the known cubic quasipolynomial in [Theorem 7.5](https://arxiv.org/pdf/1804.03679v3#page=12). An independent proof for that definition is short. The residual in the recurrence is a cubic or lower on each class modulo 12. Four zeros in each class suffice. [Period.lean](Period.lean) checks all 48 residuals starting at 10, proves the fourth difference vanishes at stride 12, propagates the identity and computes the first ten coefficients of the product, all after scaling by 144. The conversion to rational formal series is the written coefficient argument above.

## Requesting the ith rank-three lattice

The following gives an explicit indexing for [the enumerator question on page 14](https://arxiv.org/pdf/1804.03679v3#page=14). It avoids generating all smaller indices. For fixed $m$ the expensive symmetry step is independent of $a$.

1. Take one representative of each orbit of block families $L$. Keep its stabilizer $H$ on $M$.
2. Group points by equal numbers of **extra** singletons. Sort groups by increasing count and record the zero-based group label $b_i$ at each point. Keep one representative of each such ordered partition under $H$.
3. For $d$ groups write their distinct counts as $v_0<\cdots<v_{d-1}$. Set $z_0=v_0$ and $z_j=v_j-v_{j-1}-1$ for $j>0$. Then
$$\sum_{j=0}^{d-1}w_jz_j=a-r(L)-\sum_i b_i,\qquad
w_j=\#\{i:b_i\ge j\}.$$
Every nonnegative solution gives one orbit. Indeed a permutation preserving the counts must respect their order, so precisely the family and partition symmetries already removed can identify assignments. Conversely the count levels recover the gaps uniquely.

For reproducibility the program uses lexicographically least sorted block masks, then increasing group count and lexicographically least label vectors. Visit gap vectors in descending lexicographic order. If $W(w,N)$ counts solutions for the remaining weights and total, the number with first gap at least $t$ is $W(w,N-w_0t)$ by subtraction. Binary search locates that gap. Subtract the number with strictly larger gap from the one-based index, remove the chosen contribution and repeat.

To evaluate $W$, use $\prod_j(1-t^{w_j})^{-1}$. For $p$ the least common multiple of the weights its numerator over $(1-t^p)^d$ has degree **less** than $pd$. On each residue class the coefficient at $r+kp$ is therefore a polynomial of degree at most $d-1$ in $k$ from $k=0$ onward. Each shift $s$ is at most $d-1$, so $\binom{k-s+d-1}{d-1}$ automatically vanishes for $0\le k<s$. A small coin-change table and finite differences evaluate this polynomial exactly. For fixed $m$ the number of arithmetic operations after precomputation is $O(1+\log a)$, with constants growing rapidly in $m$. This is compressed output. Listing the atoms individually would take at least linear time.

For example, in Python from this folder run `from verify import unrank` and `unrank(4, 2, 1)`. Bit $j$ means incidence with coatom $j+1$. The result is `((3, 12), (0, 0, 0, 0))`, corresponding to two disjoint pairs, {1, 2} and {3, 4}. The first tuple lists block masks and the second lists singleton multiplicities in coatom order. Indices run from 1 to the total count.

## Verification and context

Run `python3 -I -B verify.py` and `lean -DwarningAsError=true Period.lean`. A second enumeration allows repeated large sets, builds the full order and tests that intersections of principal filters and ideals are principal. It checks 59,494 pairs of covering multisets for $m\le3$ with $1\le a,c\le4$, plus $m=4$ with $1\le a,c\le2$ included in that total. It compares isomorphism counts and every small rank-three index against canonicalized orders. At a trillion atoms we check the total against the cubic and sample three compressed outputs for size only.

Kohonen already established the rank-three counting method and cubic. [Heitzig, Section 5](https://arxiv.org/pdf/2611.37094v1#page=11) explains how a frontier method applies to general graded lattices. The formulas here exploit fixed interior widths and allow unbounded outer layers. The proofs of the gluing test, orbit enumeration and indexing are written arguments. Only the scaled rank-three identities were checked in Lean.

This note adapts statements and formulas from the OEIS Foundation and contributors under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The derivations and checks were added here. No priority or upstream acceptance is claimed.
