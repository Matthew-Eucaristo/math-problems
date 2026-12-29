# Four ways to grow a Latin tableau

A row of length $n$ must use $1,\ldots,n$ once each. Rows are left justified and no column may repeat a number. A filling with these rules is a Latin tableau of type $\lambda'$ in the source. Count fillings in their actual positions, even when two rows have the same length.

**Answer to [Conjecture 6.3](https://arxiv.org/pdf/2610.29291v1#page=12).** For $k\ge5$ the shape $(k,k-1,\ldots,5,4,3,3)$ has exactly
$$9\cdot4^{k-3}$$
such fillings. There are 144 starting tableaux at $k=5$. Each additional row has exactly four choices. We also give a criterion and a construction when the only repeated length is the shortest one.

## Start from the bottom

Choose the bottom permutation of 1, 2, 3 in six ways. The row above is one of its two cyclic shifts. The first three columns now lack one symbol apiece from $\{1,2,3\}$, and these missing symbols form a permutation.

The row of length four must put 4 in the first three columns. Otherwise all three columns contain 1, 2 and 3, leaving only two choices there for the next row. Choose the column for 4 in three ways. Fill the other two with their missing numbers and put the unused number $a$ in column four.

In the row of length five, $a$ must go immediately above the 4 in its column. The other two positions among the first three get 4 and 5 in either order. The last two positions get the two remaining small numbers in either order, automatically avoiding $a$ in column four. This gives
$$6\cdot2\cdot3\cdot2\cdot2=144.$$

## Add a row of length n at least six

Consider this example, with the new row at the top. Vertical bars separate the three portions of the new row. At length six the middle portion is empty.

```text
6 5 4 |   | 3 2 1
4 1 5   2   3
2 4 3   1
1 3 2
3 2 1
```

**First three positions.** In the first three columns, two lack just $n-1$ among $1,\ldots,n-1$, and one lacks just $n-2$. This holds after length five by construction. Thus the new row must put $n-2$ in the latter column and $n-1,n$ in either order in the others. The newly missing symbols are $n-1,n,n$, which proves the invariant. There are two choices.

**Middle positions.** In columns $4$ through $n-3$, the entries are forced to be $n-3,n-4,\ldots,4$. To see this inductively, earlier entries in column $j$ occupy exactly $[n-j]=\{1,\ldots,n-j\}$. Its first three entries, in rows of lengths $j,j+1,j+2$, are distinct members of $\{1,2,3\}$. All later entries there are $4,5,\ldots$ by the previous steps. Starting at column four, the larger remaining symbols have already been used to its left, so column $j$ must take $n-j+1$.

**Last three positions.** Only 1, 2 and 3 remain. Column $n-2$ contains the last entry of the row of length $n-2$ and the penultimate entry of the row of length $n-1$. These two differ and both differ from the last entry of the row of length $n-1$. Indeed the last entries at lengths four and five differ, and our rule now preserves that property. Put that previous last entry in column $n-2$. It is the only choice. Place the other two in either order in the remaining columns, where the only old entry is the number just placed. This gives two independent choices.

The recursion counts each filling exactly once, giving $144\cdot4^{k-5}$. The example at length six is the one printed in the paper. Exchanging 5 and 6 at the left or 1 and 2 at the right gives the other extensions of those five bottom rows.

## A criterion beyond the staircase

Suppose the shortest row length is $b$, possibly repeated, and all larger lengths are distinct. Then a Latin tableau exists **if and only if**
$$\sum_i\max(0,2b-\lambda_i)\le b^2.$$

Indeed, in the first $b$ columns there are just $b^2$ possible pairs of a column and a symbol at most $b$. A row of length $b+t$ needs at least $\max(0,b-t)$ of these pairs. We show that this count is sufficient.

1. List the $b^2$ pairs by cyclic shifts. With columns numbered $0,\ldots,b-1$, list $(j,1+((j+s)\bmod b))$ in increasing $j$ for shift $s=0$, then for shift 1, and so on through $b-1$. In increasing order of row length take the next $\max(0,b-t)$ pairs for each row. Rows of length $b$ get a whole shift. Any later chunk has length at most $b-1$ and has no repeated column or symbol. In fact the distance between successive uses of a column is $b$, and between occurrences of a symbol it is at least $b-1$.
2. In that row assign the symbols $\max(b,t)+1$ through $b+t$ in increasing order to vacant positions in the first $b$ columns. Put $u=\min(b,t)$. There are $u$ such positions. The $r$th of these symbols appeared in at most $u-r$ earlier rows because all earlier lengths above $b$ were distinct. At most $r-1$ positions have just been used. At least one position remains available.
3. Fill the last $t$ positions from left to right with the $t$ remaining symbols. At position $b+j$ at most $t-j$ earlier rows reached that far, and $j-1$ of the $t$ symbols have just been used. Again a choice exists.

These steps take place row by row, shortest first. Large symbols in the first $b$ columns and the reserved small-symbol pairs cannot interfere.

This also proves the wide partition conjecture on free matroids for this class. A partition is wide when every selection of rows in decreasing order dominates its conjugate. For a wide partition take just the $r$ rows of lengths below $2b$. If $r>b$, dominance gives a sum of at least $rb$ in the first $b$ rows of this selection, and each other row contributes at least $b$. This is exactly the required bound on the sum of deficits. If $r\le b$ it holds at once. Conversely, Latin tableaux imply width by [the elementary counting argument in the source](https://arxiv.org/pdf/2610.29291v1#page=2).

For comparison see [Chow and Fan, Proposition 7](https://arxiv.org/pdf/math/0205288v1#page=12) for several families with few distinct lengths and [Daugherty et al., Theorem 3.2](https://arxiv.org/pdf/2610.29291v1#page=6) for a different condition on one repeated pair. Our criterion includes the source's test case $(8,7,5,4,4,4)$, where $0+1+3+4+4+4=16$. One output of the construction is

```text
6 5 8 7 2 1 3 4
5 6 7 3 1 2 4
4 1 2 5 3
3 4 1 2
2 3 4 1
1 2 3 4
```

## Reproduction

Run `python3 -IB verify.py` and `python3 -IB independent.py`. The [generator](verify.py) checks all proposed tableaux through top length nine. A [separate counter](independent.py) tracks only the used symbols in each column and counts all legal extensions through length eleven, giving 589,824 there. It also finds concrete witnesses for all six test shapes listed after Conjecture 6.3. The two programs compare the construction and direct dominance on 16,384 shapes, 10,416 of them wide. The general statements follow from the proof. No formal verification or priority claim is made.
