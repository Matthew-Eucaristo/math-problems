# Two changes of lead in Litt’s game

[Vaios Laschos, arXiv:2612.29309v1, §12(2), p. 25](https://arxiv.org/pdf/2612.29309v1#page=25) asks whether the sign of the lead can change more than once for two equally likely words with unequal weighted self-overlap polynomials.

**Yes.** Use independent tosses with $P(H)=105/358$ and $P(T)=253/358$. Alice scores each occurrence of HTTTTH and Bob each occurrence of TTHHTT, counting overlaps. Both words have two H's and four T's. A self-overlap at shift four requires a two-letter border. Bob has TT there and Alice has no such border. The corresponding polynomial coefficients differ for this strictly positive letter law.

| Length | 81 | 82 | 85 | 86 |
| --- | --- | --- | --- | --- |
| More likely to win outright | Alice | Bob | Bob | Alice |

Each consecutive pair certifies a strict sign change. The second question in §12(2) asks for a bound depending only on pattern length. This example gives a lower bound of two at length six and leaves that general bound open.

## Proof by exact counting

Multiply every string probability at length $n$ by $358^n$. The integer count of an event then branches with weights 253 for T and 105 for H. In Lean, `tally` generates all strings by prepending bits, `hits` checks the prefix at every position, and `wins` counts the strict-win event. Theorem `normalization` checks that the total is $358^n$.

For a suffix already drawn, retain its longest prefix that is a proper suffix of either pattern. There are eleven choices including the empty word. Together with the score difference this is enough to count completions. The lemma `machine` proves that the transition and the two hit tests agree with the actual words. The induction `Value.correct` identifies each certified pair of counts with the full weighted enumeration. With zero tosses left, a positive difference gives the pair $(1,0)$, a negative one $(0,1)$ and a tie $(0,0)$. At every earlier step combine the two child pairs with the integer weights above.

The tactic `check_margin` shares repeated subproofs indexed by remaining length, suffix state and score difference. It constructs applications of the two constructors of `Value`. Lean's kernel checks the resulting derivations and final strict comparisons. No floating point or native evaluation enters the theorem.

## Reproduce

Run `lean -DwarningAsError=true Reversals.lean` with Lean 4.37.1. The result is `Litt.two_reversals`. Run `python3 verify.py` to see the four exact signed numerators. This independent calculation reads forward, stores the last five letters literally and checks direct enumeration through length 12.
