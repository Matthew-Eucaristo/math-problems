# One counter decides four partizan octal games

Kai Liang, [The Budgetary Hierarchy of Partizan Octal Games](https://arxiv.org/abs/2612.33204v1), [Problems 8.1 and 8.2, pp. 19–20](https://arxiv.org/pdf/2612.33204v1#page=19), reports four candidate rules tested through total size 24. **All four rules hold at every size.** Each game falls in alternative (iii) of Problem 8.1. Its outcomes admit a one-counter semilinear automaton, have no outcome DFA and admit no mixed budget. This leaves the other 41 entries of the paper's 45-game question outside our claim.

| Left and Right codes | Effective size of a physical heap of size $h$ |
| --- | --- |
| 0.45:0.23 | $h$ |
| 0.47:0.22 | $h$ |
| 0.47:0.23 | $h$ |
| 0.57:0.33 | $h+1$ |

The proof includes the known case 0.45:0.22 of Example 8.3 with effective size $h$.

## Rule

Use effective heap sizes throughout. Write $n_j$ for their multiplicities and put

$$
p=n_2\bmod 2,\qquad q=n_3,\qquad D=p+q,\qquad
C=\sum_{j\ge4} n_j\left\lfloor\frac{j-4}{2}\right\rfloor,\qquad W=C-D.
$$

Call a heap large if its effective size is at least four. If there is no large heap and $D=0$, the second player wins. Call this the exceptional case. Otherwise the outcome is as follows.

| Condition | Winner |
| --- | --- |
| $W\ge0$ | Left |
| $W=-1$ | Whoever moves first |
| $W\le-2$ | Right |

For example, in 0.57:0.33 a physical heap of five and a physical heap of two are effective heaps of six and three. Their contributions cancel and the large heap gives Left the win in either turn order.

## Proof from the moves

Normal play removes one or two physical tokens on each turn. In a code digit the bits 1, 2 and 4 respectively permit leaving zero, one and two nonempty heaps. For 0.57:0.33 each output heap receives its own shift. Thus a split of an effective heap $j$ into $a,b$ has $a+b=j$ or $j-1$ in the shifted game, with $a,b\ge2$. In the unshifted games it has $a+b=j-1$ or $j-2$, with $a,b\ge1$. A heap of effective size one, where present, is inert.

Induct on total physical size. The proposed rule says Left wins moving first exactly outside the exception with $W\ge-1$. Right wins moving first exactly when $W<0$. We check the two recurrences.

**Left's turn.** A winning move must leave $W'\ge0$. No move by Left can raise $W$ by more than one. A split of a large heap cannot increase $C$, since the two nonnegative contributions together are at most the old contribution. Only the parity term can improve the score there. A one-heap reduction likewise cannot increase $C$. For smaller heaps Left can eliminate an effective two or neutralize a three, improving $W$ by at most one. From the exception only the first of these moves is possible and it leaves $W'=-1$.

Conversely, if $W\ge-1$ and $q>0$, neutralize a three by splitting it into two ones in an unshifted game or taking it whole in the shifted game. If $q=0$ and $p=1$, take a two. Either move raises $W$ by one. Otherwise, outside the exception, choose a large heap. At four leave two ones if unshifted or two twos if shifted. At five leave two twos. At $j\ge6$ leave $1,j-2$ if unshifted or just $j-2$ if shifted. In each case $D'=0$.

**Right's turn.** A winning move must reach the exception or $W'\le-2$. Every move decreases $W$ by at most one. At size at least six the remainder still has size at least four and the loss in $C$ is at most one. At four or five only one new small heap can contribute to $D$. A move on a smaller heap can increase $D$ by at most one. Reaching the exception requires $W<0$ beforehand. Indeed no other large heap can remain, and the moved heap has size at most five. Moving a three already requires $q>0$, and removing a two or reducing a four to two must start with odd parity to finish even. The only other small remainder from a large heap is a three, which precludes the exception.

Suppose now $W<0$. With a large heap, reduce a four by one or a larger heap by two. This lowers $W$ by one. Without large heaps, $C=0$ and $D>0$. If $p=1$ and $q\ne1$, neutralize a two by leaving an inert one or taking it whole, according to the shift. This leaves $D'=0$ or $D'\ge2$. In the remaining cases $q>0$. When $D=1$, neutralize a three by removing two physical tokens. Otherwise reduce a three to a two. For $p=0$ this preserves $D\ge2$, and for $p=1$ the remaining case has $q=1$ and gives $D'=0$. This completes both recurrences.

## Classification

Use the paper's Example 8.3 and Proposition 8.4 argument with effective sizes. For unary heaps separated by delimiters, finite control tracks the parity of the number of twos, whether a three or a large heap has occurred, and the current heap size up to four followed by its parity. Add a counter unit on reaching each even effective size from six onward. Subtract a unit at the end of a three and alternately subtract and add a unit at the ends of twos. The total is $W$. The exception is detectable in the finite state. The remaining acceptance tests are integer half-lines and a singleton, all semilinear.

Restrict to $n$ effective sixes followed by $m$ effective threes with $n,m\ge1$. Left wins in both turn orders exactly if $n\ge m$. Any two different positive counts of sixes can be distinguished by appending as many threes as the larger count, ruling out a finite-state outcome machine. Finally, no single heap has outcome Right in both turn orders. A negative weight in a mixed budget would require exactly such a heap by §2.3. So these games lie outside all three levels.

## Verification

Run here with Lean 4.37.1 and Python 3.10 or later.

```sh
lean -DwarningAsError=true Counter.lean
python3 verify.py
```

[Counter.lean](Counter.lean) encodes effective heaps and all legal replacements. In `Code.base A B`, flag A allows Left to leave one heap after removing two tokens (0.47), and B allows Right to take a two whole (0.23). `Code.shift` is 0.57:0.33. `Octal.counter` proves both recurrences. `Octal.outcomes` identifies the predicates with recursive normal play on arbitrary finite lists, allowing any permutation when choosing a heap. The code-to-move translation and the automaton and budget arguments are written proofs.

[verify.py](verify.py) instead interprets the octal digits directly on physical heaps and recursively evaluates both turn orders. It checks all 28,629 multisets through total physical size 30 for each of the five codes, including the empty position.
