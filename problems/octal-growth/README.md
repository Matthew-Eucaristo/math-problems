# Thirteen nonregular octal outcome languages and seven classifications

Kai Liang, [Problem 8.1, pp.19–20](https://arxiv.org/pdf/2612.33204v1#page=19), asks which of three alternatives holds for each listed pair. The following **thirteen pairs have no outcome DFA**. For seven we also exclude mixed budgets, proving alternative (iii). For the last six alternative (i) versus (iii) remains open here.

In normal play, a digit in place $k$ gives permission to remove $k$ tokens, leaving zero, one or two positive heaps according to bits 1, 2 and 4. Codes on opposite sides of the colon specify Left and Right, respectively. Let $G(h)$ be the short-game value of a size-$h$ heap and $U=\uparrow=\{0\mid *\}>0$.

## Finite certificates imply an infinite state requirement

In each row the blocks list heap sizes. Let $X$ be the sum of the positive block and $-Y$ that of the negative block. Exact finite comparisons give

$$
U\le X\le 8U,\qquad U\le Y\le 8U .
$$

| Pair | Positive block | Negative block | Conclusion |
| --- | --- | --- | --- |
| 0.31:0.17 | 2, 2 | 5, 5 | (iii) |
| 0.53:0.33 | 7 | 2, 2 | (iii) |
| 0.54:0.32 | 10 | 3, 3 | (iii) |
| 0.55:0.17 | 3 | 4, 4 | (iii) |
| 0.57:0.31 | 5 | 2, 2 | (iii) |
| 0.72:0.55 | 3, 3 | 2, 2 | (iii) |
| 0.74:0.32 | 7, 7 | 3, 3 | (iii) |
| 0.35:0.33 | 10, 10 | 5, 5 | (i) or (iii) |
| 0.51:0.17 | 3 | 4, 4 | (i) or (iii) |
| 0.55:0.33 | 9 | 2, 2 | (i) or (iii) |
| 0.76:0.31 | 4, 4 | 2, 2 | (i) or (iii) |
| 0.76:0.33 | 7, 7 | 2, 2 | (i) or (iii) |
| 0.76:0.55 | 3, 3 | 2, 2 | (i) or (iii) |

Consider prefixes of $1,65,65^2,\ldots$ positive blocks, using the paper's unary heaps with separators. For distinct lengths $k<m$ in this sequence append the same suffix of $8k$ negative blocks. The shorter result has value at most $8kU-8kU=0$. The longer has value at least $(m-64k)U>0$. Thus the two prefixes lead to different outcomes after a common suffix. This gives infinitely many distinguishable states. If heaps must be sorted, use the block with smaller heap size as prefix and interchange the signs throughout when necessary.

The finite inequalities are checked directly from the game trees. For games $P,Q$ the recursion $P\le Q$ excludes every Left option of $P$ that is at least $Q$ and every Right option of $Q$ that is at most $P$. The verifier forms sums by allowing one move in either summand and forms negatives by interchanging the players at every node. It uses $8(U+*)=8U$ because two stars cancel.

## Seven games have no mixed budget

A mixed budget requires both a positive and a negative **single heap**, since either sign must predict the winner for the corresponding one-heap position. L means a Left win from either start, R the analogous Right win, N a starter win and P a second-player win.

Direct minimax through the following finite cutoffs verifies that the absent outcome does not occur up to the cutoff, and that every size from the indicated start through the cutoff has the stated winner.

| Pair | Absent | Tail winner | Start | Cutoff |
| --- | --- | --- | ---: | ---: |
| 0.31:0.17 | L | R | 11 | 12 |
| 0.53:0.33 | R | L | 7 | 8 |
| 0.54:0.32 | R | L | 10 | 17 |
| 0.55:0.17 | R | L | 21 | 42 |
| 0.57:0.31 | R | L | 3 | 4 |
| 0.72:0.55 | L | R | 16 | 32 |
| 0.74:0.32 | R | L | 5 | 6 |

Here is the induction past each cutoff.

* **0.31:0.17.** Left can only leave $h-1$ and Right can leave $h-2$. Both are R.
* **0.53:0.33 and 0.57:0.31.** Left can leave $h-2$ and every Right move leaves $h-1$ or $h-2$. All are L.
* **0.74:0.32.** Left can leave $h-1$ and all Right moves again leave one of the previous two sizes, both L.
* **0.54:0.32.** Left can remove one and split into $7,h-8$. The seven is P, hence zero, and the other heap is L. Right can only leave one of the preceding two sizes, both L.
* **0.55:0.17.** Left can remove one and split into $3,h-4$, both L. Right can reduce by two, leaving L, or split after removing two. Since $h\ge43$, at least one part is at least 21 and is L. The other has no R outcome. Adding a positive game to a game that is not negative yields a position where Left wins starting. Indeed if the other value is zero this is immediate, and if it is positive or fuzzy the sum cannot be at most zero.
* **0.72:0.55.** Right can remove one and split into $2,h-3$, both R. Left can reduce by one or two, leaving R, or split after removing one. For $h\ge33$ at least one part is at least 16 and is R. The other has no L outcome. By the sign-reversed argument Right wins starting.

This establishes the tail and hence the missing sign in each case. The first table uses repeated heaps where necessary. A negative sum of two copies can exist even when the single heap is fuzzy, so these state witnesses do not automatically supply a mixed budget.

## Verification

Run `python3 -I verify.py` for the finite game-order comparisons and the independent minimax prefixes. Run `lean Growth.lean` for the separation arithmetic and long-split size thresholds. The short-game order, automaton and tail inductions are justified above.
