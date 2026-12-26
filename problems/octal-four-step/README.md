# Four more tokens settle two octal classifications

Kai Liang's [Problem 8.1, pp. 19–20](https://arxiv.org/pdf/2612.33204v1#page=19) lists **0.55:0.33** and **0.76:0.33**. We propose alternative (iii) for both. Neither has a mixed budget on any support, and neither has a finite outcome automaton. The [earlier nonregularity argument](../octal-growth/README.md) left the budget issue open. Here a single argument establishes both conclusions.

## Why a small discrepancy matters

A budget assigns integer weights to the allowed heap sizes. The sign of the total specifies an unconditional Left win, a second-player win or an unconditional Right win. In a mixed budget at least one heap has positive weight and another has negative weight. Repeating each of these two heaps a suitable number of times must therefore yield a second-player win.

For these games there is just one negative heap value, namely $-U$, where $U$ is the positive short game called up. Doubling any positive heap gives an integer multiple of $U$ with a strictly signed discrepancy. No matter how often we repeat that discrepancy, its magnitude stays below $U$. So exact cancellation is impossible.

| Codes | Negative size | Positive sizes | Discrepancy after doubling |
|---|---|---|---|
| 0.55:0.33 | 6 | 3, 4 and every $h\ge9$ | positive |
| 0.76:0.33 | 2 | every $h\ge11$ | negative |

For instance, twice a size-11 heap has value **just above** $4U$ in the first row and **just below** $4U$ in the second. Add four copies of the respective negative heap. Left wins from either start in the first game, Right in the second, even after any number of repetitions.

## Games and comparisons

A heap has value $G_h$ under normal play. In either code the digit at place $r$ allows removing $r$ tokens and leaving zero, one or two positive heaps according to bits 1, 2 and 4. Use the first code for Left, the second for Right.

Write $\{L\mid R\}$ for a short game with the given sets of options. We use the standard short-game order. The relation $a\le b$ means no Left option of $a$ is at least $b$ and no Right option of $b$ is at most $a$. Equality is mutual comparison. Addition preserves the order, negation exchanges the players, and options of a sum move in one component. A positive value is a Left win from either start, a negative value a Right win, and zero a second-player win. Incomparable values need care here.

Use the following small games.

$$
S=*=\{0\mid0\},\quad J=*2=\{0,S\mid0,S\},\quad U=\{0\mid S\},\quad V=U+S.
$$

Define the constants separately for each row.

| Game | $F$ | $T$ | $X$ |
|---|---|---|---|
| 0.55:0.33 | $V$ | $\{0,V\mid0\}$ | $\{0,V\mid0,T\}$ |
| 0.76:0.33 | $\{0,S\mid0,J\}$ | $\{0,S\mid0,F\}$ | $\{0,S\mid0,T\}$ |

Put $D=\{0\mid -F\}$ and $H=\{0\mid X,X+T\}$. Finite order comparisons give $D>0$, $H=2X>0$, and no Left option of $X$ is positive. Every finite comparison used below is implemented in [verify.py](verify.py). It generates options directly from the code, checking both inequalities before replacing a heap by a shorter representation.

## The four-token step

We claim

$$
G_{h+4}=G_h+H\quad(h\ge8),\qquad
G_j=\{0\mid G_{j-1},G_{j-2}\}>0\quad(j\ge11).
$$

The signs in the table and these identities are checked through size 25, including the two earlier positive sizes 9 and 10 in the first row. Assume them through size $h+3$, where $h\ge22$. Set $K=G_h+H$. We need four auxiliary comparisons.

$$
G_{h+2}\le G_h+X,\quad G_{h+3}\le G_h+X+T,\quad
G_{h-2}\le K,\quad X\le K.
$$

They hold directly for $18\le h\le21$. To pass from $h-4$ to $h$, add $H$ on each side of the first three inequalities. For the fourth, only the upper bound increases. All required shifts are already available.

Let $W=G_{h+4}$ and $A=\{0\mid G_{h+3},G_{h+2}\}$. Both are positive. In each case the two Right options are positive. Left can reach zero in $A$. In $W$, Left can remove one and split into 3 and $h$ in the first game, or leave $h+3$ in the second, reaching a positive sum.

* **$W\le K$.** Each Left option of $W$ is also a Left option of $K$ in value. Translate the move to $G_h$ by shortening a remaining heap by four. For a split the larger part has size at least 12, so the inductive formula applies after shortening. For a one-heap move it applies directly. Right moves in the $G_h$ component of $K$ give exactly the Right options of $W$. The extra Right options from $H$ dominate these respective options by the first two auxiliary comparisons. No Right option of $W$ can be at most $W$.
* **$K\le A$.** Both Right options of $A$ occur in $K$, so neither is at most $K$. Two useful consequences are $G_{h-2}\le A$ and $X\le A$. Indeed both candidates are at most $K$ by the auxiliary comparisons, and none of their Left options is at least the positive game $A$. In the displayed short forms for $G_h$ and $H$, the only Left options of $K$ are $G_h$ and $H$. They have Right replies $G_{h-2}$ and $X$, respectively, at most $A$. Thus neither Left option is at least $A$.
* **$A\le W$.** The sole Left option zero is below $W$, and every Right option of $W$ is a Right option of $A$.

This closes the induction and proves the complete sign table.

## A finite test for a discrepancy that stays small

We prove $nD<U$ for every nonnegative integer $n$. Take a finite list of positive games containing $U$ with this property. For every member $b$ and every $t$ equal to $b$ or one of its Right options, some list member $a$ satisfies $a\le t+F$.

Such a list can be built starting with $U$. Process every member in turn, appending $t+F$ whenever no current member is at most it. The function `barriers` completes the list in two entries for the first row and six for the second. It also checks positivity and rechecks the final condition for every member.

Induct simultaneously on $n$ to show $nD<b$ for each member $b$. The base follows by positivity. For any indicated $t$, a Right move in $(n+1)D$ goes to $nD-F\le a-F\le t$, so $t$ cannot be at most $(n+1)D$. Taking $t=b$ gives one direction of strictness. Taking all Right options of $b$ gives the other comparison, since the only Left option of $(n+1)D$ is $nD<b$.

## No mixed budget and no finite automaton

For a positive size set $p_h=\max(0,\lfloor(h-7)/2\rfloor)$. Take $s=1$ in the first game and $s=-1$ in the second. The comparisons in the verifier give

$$
0<s(2G_h-2p_h U)\le 2(p_h+1)D
$$

for the isolated sizes 3 and 4 in the first row and the first four sizes of each positive tail. They also give $0<s(H-2U)\le2D$. With each four-token step the rank increases by two, so the discrepancy increases in the signed direction by at most $4D$. This proves the inequality at every positive size.

If $nG_h=mU$ for positive integers $n,m$, the signed discrepancy multiplied by $n$ would be an integer multiple of $U$ strictly between zero and $U$, impossible by the finite-list bound. The required cancellation for a mixed budget therefore cannot occur.

Finally, compare prefixes of $4i$ negative heaps for distinct $i\ge1$. Append $2i$ heaps of size 11 in the first row or $2(i+1)$ in the second. The prefix indexed by $i$ wins for Left, whereas any longer prefix indexed by $j>i$ wins for Right. This uses $p_{11}=2$ and the strict discrepancy bound. The prefixes are pairwise distinguishable even on sorted unary heap inputs with separators. Thus no finite automaton can report the outcome.

## Replay and scope

Run `python3 -I -B verify.py` for the exact finite comparisons. Run `lean -DwarningAsError=true Shift.lean` with Lean 4.37.1 for the abstract finite-list induction, split arithmetic, propagation of four base cases and the rank step. The application to short games, the shift proof and the classification are written arguments.
