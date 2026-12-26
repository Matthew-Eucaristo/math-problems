# Exactly 125 candidates after identifying the mismatches

Woo Chang Beom, [Recovering divisor intervals from output-preserving changes](https://arxiv.org/abs/2612.31624v2), [§8.14, p. 37](https://arxiv.org/pdf/2612.31624v2#page=37) and [Appendix G.4, pp. 114–115](https://arxiv.org/pdf/2612.31624v2#page=114), asks if the lower bound of 125 can be attained when the target can be chosen.

**Yes.** Choose the target with first five endpoints $(100,100,100,6,6)$. The second probe below identifies every endpoint that differs from the target. One of four third probes then leaves at most 125 lists, and some responses attain 125. The choice of target matters.

## The candidates

In the pure-division class on 100 inputs from §8.13, the first six signs alternate from positive and all later signs are positive. In the first probe double inputs 5 and 6. Consider the branch with first five bits 00001. The paper lists 4,750 candidates on this branch. Endpoints $e_i=i+1$ for $6\le i\le 99$ never vary, so write only the first five.

- D contains $(3,3,100,t,t)$ for $6\le t\le100$.
- H combines E and G. Its lists are $(100,v,v,t,t)$ with $6\le t\le100$ and either $v=4$ or $t\le v\le100$.

By Theorem 3.2 and §3.3 a coloring $c$ of positions 1 through 100 gives response bits $[c_i\ne c_{e_i}]$. To implement it take $B_0=1$, $B_j=2^{c_j-c_{100}}$ and multiply input $j$ by $(B_j/B_{j-1})^{s_j}$, using the original sign $s_j$. Each probe starts from the baseline.

## The design

Each row contains exactly 100 digits, one per position. Use the first row in round two. Write $b_1,\ldots,b_5$ for the first five response bits in that round. In round three use row $2b_4+b_3$ from the remaining four, numbered from zero.

```text
round 2   1310441010212000200000010000010001111010110010001110010101111111120211211222101012011001111201110023
row 0     0020101301303000013011221332120102101023321232012011013000012220022121211201200002002213032211023112
row 1     0020102010133133110311301201121213221200310200013100030220013203300222200122032213322221101032121202
row 2     0020102032102021010001003221131202001210210210221111302131222010010300100001302210222102032000230222
row 3     0020103203210332313032011030312133000202123003031022112121102130110310201031203232011120130213002002
```

The second probe makes $b_1=0$ exactly in D, since $c_1=c_3\ne c_{100}$. The colors at 100 and 6 are unique among the potential H endpoints and equal respectively to the colors at 2 and 5. Thus the discrepancy vectors are

$$
  (1,1,0,b_5,b_5)\text{ in D},\qquad
  (0,b_2,b_2,b_5,b_5)\text{ in H}.
$$

The two remaining bits split the large group where both shared endpoints differ. Only four second responses leave more than 125 candidates. Here are the final group sizes for each, in increasing order.

| Round two | Count | Round three group sizes |
| --- | ---: | --- |
| 11001 | 1,109 | 120, 122, 122, 123, 124, 124, 124, 125, 125 |
| 11011 | 1,115 | 120, 123, 123, 124, 125, 125, 125, 125, 125 |
| 11101 | 1,121 | 122, 124, 125, 125, 125, 125, 125, 125, 125 |
| 11111 | 1,120 | 123, 124, 124, 124, 125, 125, 125, 125, 125 |

The other eight branches already have at most 55 candidates each. In all there are 56 distinct final records. The colorings were found by balancing the four large counts and then optimizing each last coloring separately. The proof uses only the displayed certificate.

## Why the target matters

Here is the counting argument of Appendix G.4, with a refinement for particular choices of target. Write $v_0,t_0$ for the target's third and fifth endpoints. In H, setting $t=6$ allows every $v$, so the pair of bits at 2 and 3 must distinguish $v_0$ from every other $v$ by the second probe. This is necessary even for a target in D because its third endpoint is 100. Similarly, setting $v=100$ allows every $t$, so bits 4 and 5 must distinguish $t_0$ from every other $t$. Each pair compares two start colors with one endpoint color, giving at most three outcomes. Only two remain for each of the mismatching endpoints. Thus lists in H differing in both have at most four second responses and nine third responses per branch.

There are 4,655 lists in H. At most 95 have $v=v_0$, at most 96 have $t=t_0$, and exactly one satisfies both. Therefore at least $4{,}655-95-96+1=4{,}465$ lists use at most 36 final records. Since $36\cdot124=4{,}464$, 125 is unavoidable.

For a target in G the two counts subtracted are exactly $v_0-5$ and $102-t_0$. The number differing in both is then $4{,}559+t_0-v_0$. Consequently **any G target attaining 125 must have $v_0-t_0\ge59$**, since 36 records can hold only 4,500 lists at that bound. In particular, choosing equal shared endpoints could never attain the optimum.

## Verification

Run in this directory with Lean 4.37.1 and Python 3.10 or later.

```sh
lean -s 131072 -DwarningAsError=true Probes.lean
python3 verify.py
```

[Probes.lean](Probes.lean) starts with the two forms D and H and the paper's color-comparison rule. Each coloring is stored with a leading sentinel 1 to preserve initial zeros. `Mismatch.settles` checks the list count and discrepancy decoder. `Mismatch.optimum` checks the exact maximum by recursively partitioning the 4,750 records on their ten bits. Both proofs use kernel reduction. The lower bound, the translation to input multipliers and the derivation of the candidate forms are outside these formal claims.

[verify.py](verify.py) reads the same five colorings but independently rebuilds all 4,848 lists by the stack closures in §8.13. It evaluates every divisor change from the exact base-two exponents of the input multipliers using Lemma 3.1, selects the first-response branch, checks all 99 mismatches and tabulates the final groups.
