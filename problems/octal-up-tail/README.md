# A common infinitesimal tail resolves three octal games

Kai Liang, [§6.3, p.15](https://arxiv.org/pdf/2612.33204v1#page=15), leaves the formula for 0.72:0.31 open. [Problems 8.1–8.2, pp.19–20](https://arxiv.org/pdf/2612.33204v1#page=19) ask about 0.53:0.31 and 0.55:0.31 among other cases. **The conjectured formula is true. Both other games are in alternative (iii), and both have one-counter semilinear outcomes.**

Play is normal. A move removes $k$ from a heap and the digit at index $k$ permits leaving zero, one or two nonempty heaps by bits 1, 2 or 4 respectively. The two codes give Left's and Right's permissions. Write $G(h)$ for the short-game value of a heap of size $h$.

## The values

Put $S=*=\{0\mid0\}$, $U=\uparrow=\{0\mid S\}$ and $V=U+S=\{0,S\mid0\}$. Set $E_t=tV=tU+(t\bmod2)S$. Use three small games

$$
A=\{0\mid -V\},\qquad B=\{0\mid A\},\qquad C=\{0,S\mid -U\}.
$$

| Codes | $d$ | $G(1),\ldots,G(d-1)$ | $G(h)$ for $h\ge d$ |
| --- | ---: | --- | --- |
| 0.72:0.31 | 4 | $S,-U,C$ | $E_{h-4}$ |
| 0.53:0.31 | 4 | $S,-V,A$ | $E_{h-4}$ |
| 0.55:0.31 | 5 | $S,-V,A,B$ | $E_{h-5}$ |

In the first row, $C$ and $S$ are fuzzy with zero, meaning the next player wins. Both are outside $\mathbb Z U$, as is every odd tail term since $S$ is fuzzy while all multiples of $U$ are comparable with zero. Thus $D_{\uparrow}$ is exactly the even heaps. In particular $G(2)=-U$, $G(4)=0$ and $G(2m)=(2m-4)U$ for $m\ge3$.

## A recurrence for the tail

We use the order of short games. The inequality $X\le Y$ holds exactly when no Left option of $X$ is at least $Y$ and no Right option of $Y$ is at most $X$. In particular a Left option cannot be at least its parent, and a Right option cannot be at most its parent. Addition preserves the order.

Here $U>0$, $S$ and $V$ are fuzzy, and $E_t>0$ for $t\ge2$ by the small comparisons $E_2,E_3>0$ and $E_{t+2}=E_t+2U$. We claim

$$
E_t=\{0\mid E_{t-1}\}\qquad(t\ge2).
$$

Write the right side as $R$. It is positive since its Right option is never at most zero. We have $R\le E_t$ because $0<E_t$ and every Right option of the sum of $t$ copies of $V$ equals $E_{t-1}$, which cannot be at most $R$.

To prove the converse, first show that both $E_s$ and $E_s+S$ are at most $R$ for $0\le s\le t-2$, by increasing $s$. Neither can be at least $E_{t-1}$, since their differences from it, subtracted in that order from $E_{t-1}$, are a positive multiple of $U$ with an optional star, hence positive or fuzzy. The remaining test is that no Left option is at least $R$. For $s=0$ this uses $0<R$. At larger $s$, earlier terms of either kind are never at least $R$. Indeed at index zero this follows from positivity of $R$ and the Right option zero of $S$. At positive indices they have a Right option of the preceding index at most $R$. The same argument excludes $E_s$ itself as a Left option of $E_s+S$ once $E_s$ is handled. This proves the induction. Now each Left option of $E_t$, namely $E_{t-1}$ or $E_{t-1}+S$, has a Right option at index $t-2$ at most $R$. The Right option of $R$ cannot be at most $E_t$, because it is also a Right option of $E_t$. Hence $E_t\le R$.

## Induction on heap size

The finite certificate checks the table through $2d+1$ by direct recursive comparisons of raw games. It also checks $G(i)\not\ge E_{i+k}$ for $1\le i<d$ whenever Left may split after removing $k$.

Let $h\ge2d+2$ and $t=h-d$. Right can only leave $h-1$, giving $E_{t-1}$. Left has an option at least zero by removing one and splitting into $1,h-2$, worth $S+E_{t-2}>0$. No Left option is at least $E_t$.

* Leaving one heap removes $k=1$ or 2. The difference from the target is $E_k$, fuzzy or positive.
* In a split after removing $k$, if both parts are at least $d$, the sum is $E_{t-d-k}$, strictly below the target.
* Otherwise one part $i$ is smaller than $d$ and the other is at least $d$. Subtracting the larger part's value reduces the comparison exactly to $G(i)\not\ge E_{i+k}$.

By the comparison criterion these facts imply $G(h)=\{0\mid E_{t-1}\}=E_t$. In both directions the shared Right option takes care of its own comparison. This avoids any assumption that translating option sets translates a game.

## Why rows two and three are neither regular nor budgetary

Both $A$ and $B$ are positive, and the remaining entries are zero, positive or fuzzy. No single heap wins for Right regardless of the starter, ruling out a mixed budget. Compare $m$ blocks consisting of two size-two heaps each against $n$ heaps of size $d+2$. The value is $2(n-m)U$. The second player wins exactly at equality. A DFA on unary heaps with separators would therefore recognize the nonregular equal-count language on these two blocks.

## One counter for rows two and three

Here is the full outcome rule. Write $Y=B-V$. Each position sums to

$$
D+kU+eS,\qquad D=mA+nY,
$$

where $m$ counts threes and $n$ counts exceptional fours in the third row only. Replace every exceptional four by $Y+V$, every two by $-V$, each tail heap by $(h-d)V$, and each one by $S$. This determines the integer $k$ and parity $e$. The letters L and R mean that the indicated player always wins. N means the starter wins and P means the second player wins.

| $k$ | $e=0$ | $e=1$ |
| --- | --- | --- |
| $\le-2$ | R | R |
| $-1$ | R | N |
| $0$ | P if $m=n=0$, else L | N |
| $1$ | L | L if $n>0$ or $m\ge2$, else N |
| $\ge2$ | L | L |

One signed counter tracks $k$. Finite control tracks parity, the two bounded multiplicity tests, and progress through a unary heap up to $d$. Each additional token contributes one to $k$ and flips parity. The table uses only semilinear counter tests.

### Proof of the table

Both $A$ and $Y$ are positive. For $Y$ this follows from $B>V$ by the comparison test, since $B>0$, neither $0$ nor $S$ is at least $B$, and $A\not\le V$ due to the Right option zero of $V$. Put $W=U+V=2U+S$. We prove simultaneously for all $n,m$ that

$$
D<U,\qquad D<W,\qquad D\text{ is fuzzy with both }S\text{ and }V.
$$

Use lexicographic induction on $(n,m)$. For $D=0$ the assertions follow from the small comparisons, including $W>0$. In any other case $D$ has a Right option $D'-V$ with earlier indices. Take an $A$ to $-V$ if present, else take the $B$ inside $Y$ to $A$. The inductive inequalities $D'<U,W$ and $D'<2U,3U$ show this option is at most each of $S,U,V,W$, respectively, since adding $V$ to those four gives $U,W,2U,3U$. Thus $D$ is at least none of the four. Also $D\not\le S,V$ since each has Right option zero.

To get $D\le U,W$, their Right options are respectively $S$ and $U$ (use the sum $U+V$ for $W$), already excluded as being at most $D$. Moving Left in an $A$ yields an earlier sum, below both targets. Moving Left in a $Y=B-V$ either gives $D+V$ or $D''-V$ with $D''=D-Y$ earlier. The former is at least neither target because $D$ is at least neither $S$ nor $U$. The latter is at least neither because $D''<W,3U$. This proves the induction.

These comparisons settle the table except for $D+V$. If $n>0$, then $D+V\ge B>0$. Otherwise $V$ and $A+V$ are fuzzy, while $2A+V$ is positive by direct comparison. Adding more positive $A$ preserves positivity.

## Verification

Run `python3 -I verify.py` to check the finite premises by the recursive short-game order, without canonical simplifications. It also tests the outcome table on bounded sums. Run `lean Tail.lean` for the unbounded index arithmetic in the split and parity arguments. The order inductions and language arguments appear above.
