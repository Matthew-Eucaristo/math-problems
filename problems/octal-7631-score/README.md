# A signed counter decides 0.76:0.31

Kai Liang lists this game in [Problem 8.1, p.19](https://arxiv.org/pdf/2612.33204v1#page=19) of *The Budgetary Hierarchy of Partizan Octal Games*. **Alternative (iii) holds.** There is no mixed budget and no finite outcome automaton. A single signed counter with two bits of finite control at heap boundaries suffices, answering [Problem 8.2, p.20](https://arxiv.org/pdf/2612.33204v1#page=20) for this pair. The earlier [nonregularity argument](../octal-growth/README.md) left the mixed-budget question open.

## How to read the score

A position is a finite multiset of positive heap sizes. Players alternate. The first player without a move loses.

* Left may take a single-token heap. Left may also remove one or two tokens from a heap, leaving either one positive heap or two positive heaps.
* Right may take a heap of size one or two, or remove one token and leave a single positive heap.

Ignore singletons when adding up the score. Every two costs one point, every three is neutral, and each larger heap contributes the number of tokens above three.

$$
K=\sum_{h\ge2}(h-3)n_h,\qquad B=\sum_{h\ge2} n_h,\qquad N=\sum_{h\ge1} h n_h.
$$

Here $n_h$ is the number of heaps of size $h$. Only whether $B$ is zero and the parity of $N$ matter alongside $K$.

| Score | Even total | Odd total |
| --- | --- | --- |
| $K\ge1$ | Left | Left |
| $K=0$, some heap larger than one | Left | Starter |
| Only singletons, including the empty position | Second player | Starter |
| $K=-1$ | Right | Starter |
| $K\le-2$ | Right | Right |

For example, $(2,4)$ has score zero and six tokens, so Left always wins. If Left starts, reducing the two to a singleton raises the score to one. If Right starts, reducing the four produces $(2,3)$, where the score is minus one and the odd total favors the starter. Adding just one singleton to $(2,4)$ makes the original position a starter win.

## Proof by optimal play

Let $L$ mean Left wins when starting, and $R$ mean Right wins when starting. The table says

$$
\begin{aligned}
L &\iff (K\ge0\text{ and }B>0)\text{ or }(K\ge-1\text{ and }N\text{ odd}),\\
R &\iff K<0\text{ or }(K=0\text{ and }N\text{ odd}).
\end{aligned}
$$

Every move decreases $N$, so it suffices to verify the two move recurrences. A win requires a move to a position where the opponent loses starting. A prime denotes the new position's statistic.

### Left's turn

Left needs $K'>0$ or $K'=0$ with even total. The only way to raise the score is to reduce a two to a singleton. That adds one and flips parity. Reducing a larger heap never helps the score. In a split, giving a part size one contributes zero. Two parts of size at least two pay the three-point subtraction twice. Checking the two-singleton case separately, no split raises the score.

Thus $K\le-2$ loses, as does $K=-1$ with even total. An even collection of singletons also loses. Conversely the following moves cover every proposed win.

1. If a two exists, reduce it to a singleton. When $K=-1$ this wins because the original total was odd.
2. Otherwise $K\ge0$. If a three exists, leave a singleton when the total is even, or split into two singletons after removing one when odd. Both moves preserve the score and leave even total.
3. With no two or three, choose a heap of size at least four if present. Removing one loses exactly one point. This works whenever $K\ge2$ or the total is odd. In the remaining case $K=1$ with even total, that heap is a four. Remove two and split into two singletons, leaving score zero and even total.
4. With just singletons, take one from the odd collection.

### Right's turn

To win, Right must leave score at most minus two, score minus one with even total, or just an even collection of singletons. Reducing a heap of size at least three is the only way to lower the score. It subtracts one, flips parity and leaves a heap of size at least two. Hence no move succeeds from a positive score or from zero with even total. In particular a reduction from score one cannot leave only singletons.

For the converse, suppose $R$ holds. If a heap of size at least three exists, reduce it by one. The score drops, and when starting from zero the new total is even. Otherwise only singletons and twos remain. If there is a two, choose between taking it whole and leaving a singleton so that the new total is even. The remaining score equals minus the number of remaining twos. If only singletons were present initially, their number was odd and Right takes one.

This verifies both recurrences, including the empty position.

## Classification

**No mixed budget.** A second-player win occurs precisely for even collections of singletons. A mixed budget must have a positive heap and a negative heap, and the positive heap cannot be a singleton because that is a starter win. By taking the absolute value of each integer weight as the multiplicity of the opposite heap one obtains a zero-budget position containing a nonsingleton. Such a position would have to be a second-player win, a contradiction.

**Infinitely many distinguishable prefixes.** Write consecutive unary heaps with separators. Compare prefixes of $i$ and $j$ twos, with $1\le i<j$. Append $i$ fours to both. The first score is zero with even total and the second score is negative with even total. The winners are Left and Right respectively. No finite set of states can distinguish every such prefix.

**One signed counter.** Flip a parity bit at every token. Within each heap, contribute zero on the first token, minus one on the second, and plus one per token thereafter. Set a persistent bit upon reading any second token. At each separator reset only the within-heap state. The final counter is $K$, the persistent bit records $B>0$ and the parity bit records $N$ modulo two. The acceptance tests are integer intervals and singletons, hence semilinear.

## Verification

* Run `lean -DwarningAsError=true Score.lean`. The file defines the legal moves on lists of heaps, verifies both recurrences for arbitrary positions and proves that they uniquely determine the displayed outcome predicates. It also proves the second-player criterion, the obstruction to cancellation and distinguishability of all positive runs of twos. Zero entries are allowed as inert padding. The interpretation in terms of budgets and the construction of the automaton are given above.
* Run `python3 -I verify.py`. Independent minimax generated directly from the two octal codes agrees for both starters on all 11,732 multisets of total size at most 26, including the empty position.
