# Exactly 85 individual identifications in two additional probes

[Woo Chang Beom, §21.3, Question 6](https://arxiv.org/pdf/2612.31624v2#page=77) and [Appendix G.15](https://arxiv.org/pdf/2612.31624v2#page=119) ask whether more than 85 of 4,847 divisor lists can be singled out. **No.** We prove the upper bound by counting cells of a triangular array and give an independent five-color construction achieving it. The separate problem of minimizing the largest group under a discrepancy constraint is treated [here](../divisor-mismatch-125/README.md).

## The instance

In the pure-division problem on 100 ordered inputs, the exponent signs alternate starting positive for the first six and stay positive thereafter. The first probe doubles inputs 5 and 6. Retain the whole response and consider all lists where divisor 2 is unchanged. Each subsequent probe assigns colors to indices and reads one bit per division gap $i$, reporting whether its color differs from that at its right endpoint $e_i$. Colorings may depend on earlier responses.

Only five endpoints vary. From [§8.13, p. 36](https://arxiv.org/pdf/2612.31624v2#page=36), with $6\le t\le100$, the possibilities are

| Family | First five endpoints | First five response bits | Count |
| --- | --- | --- | --- |
| A | $(3,3,5,5,100)$ | 00111 | 1 |
| B | $(5,4,4,5,100)$ | 10011 | 1 |
| D | $(3,3,100,t,t)$ | 00001 | 95 |
| F | $(100,t,5,5,t)$ | 00111 | 95 |
| H | $(100,v,v,t,t)$ where $v=4$ or $t\le v\le100$ | 00001 | 4,655 |

A **singleton** is a final response record enjoyed by just one candidate. Within D or F each probe compares the variable endpoint to two fixed colors, giving at most three different patterns. Two probes give at most nine records for 95 lists, so at most eight are singletons in each family. A and B add at most two. It will suffice to show that H contributes at most 67, even when separated from D in advance.

## A triangular board

Order the rows $t=6,\ldots,100$ and the columns $v=6,\ldots,100,4$, treating 4 as a sentinel larger than 100. H consists of cells $t\le v$ in this order.

Probe two partitions rows by their two comparisons to positions 4 and 5, and columns by comparisons to positions 2 and 3. Call the classes $T_i,V_j$. A pair of distinct reference colors gives three labels, one per color and one for all others. If either side has fewer than three classes there are at most $6\cdot9=54$ final records. Otherwise, in each of the nine blocks $(i,j)$ probe three can choose its own partition into at most three row labels and three column labels. Write $S_{ij}$ for its singleton count. Always $S_{ij}\le9$.

Three facts about a block will be useful. Call a row or column active if it contains at least one cell in that block, and call its number of cells its degree.

1. **Nine singletons require exactly three active rows and three active columns forming a full rectangle.** All active rows meet the last active column. If two receive the same final label, a collision results. The first active row similarly meets all active columns.
2. **More than six singletons require a degree-three row and a degree-three column.** Some final row label must supply three singletons, one for each column label. By the same shared-last-column argument this row label has only one active row, of degree exactly three. The column statement follows symmetrically. In fact each extra singleton above six requires another such row, and another such column.
3. **If $T_i\subseteq V_i$, then $S_{ii}\le7$, and seven requires at least four active columns.** Row degrees in the diagonal block strictly decrease, since moving past any such row passes its corresponding column. There is at most one row of degree three. With at most three active columns the diagonal has at most $3+2+1=6$ cells. The transpose holds when $V_i\subseteq T_i$.

## A cut in the middle

Put a cut between 52 and 53. Let $x_i$ count rows of class $i$ to the left, and $y_j$ columns of class $j$ to the right. Each side has some class of size at least four there. For a single block write $x=x_i,y=y_j$. Its upper bound below depends only on the counts capped at four.

| $x$ versus $y$ | 0 | 1 | 2 | 3 | 4 or more |
| --- | --- | --- | --- | --- | --- |
| 0 | 0 | 3 | 6 | 9 | 9 |
| 1 | 3 | 5 | 7 | 9 | 8 |
| 2 | 6 | 7 | 8 | 9 | 7 |
| 3 | 9 | 9 | 9 | 9 | 6 |
| 4 or more | 9 | 8 | 7 | 6 | 6 |

To see this, among the $x$ rows let $a$ be the number of occupied final labels and $s$ the number represented just once. Among the $y$ columns define $b,u$ likewise. A pair of labels absent on both sides cannot occur, since a row to the right cannot meet a column to the left. A pair present on both sides contains a complete subrectangle across the cut. It can be a singleton only if both multiplicities are one. Thus the bound is

$$
a(3-b)+b(3-a)+su.
$$

Maximize over $a\le\min(x,3)$, $s\le a$, with $s<a$ if $x>a$, and similarly for $b,u$. This gives the displayed table, also checked by enumeration in the verifier.

Suppose a row count $x\le2$ and a column count $y\le2$ both occur. Select these and a class of size at least four on each side. Their four intersections total at most

$$
6+(9-y)+(9-x)+(3x+3y-xy)=28-(2-x)(2-y).
$$

In the remaining column, the two selected rows together give at most 15 by the table. The corresponding two entries in the remaining row give at most 15. Adding the last entry gives at most $28+15+15+9=67$.

Otherwise either all column counts or all row counts are at least three. A large row class in the former case, or a large column class in the latter, gives a whole line of three blocks with each entry at most six. Fix this line, contributing at most 18.

## How shared positions restrict the remaining six blocks

The two reference-color pairs either are disjoint or share a color.

**Disjoint.** Label each side's two special classes 0 and 1 and its remaining class 2. Then $T_0,T_1\subseteq V_2$ and $V_0,V_1\subseteq T_2$. The latter inclusion uses that the sentinel 4 belongs to $V_2$. Across blocks $(0,2),(1,2)$ at most one row has degree three, because degrees into $V_2$ strictly decrease across the union. By fact 2 these blocks give at most 13 together. Likewise $(2,0),(2,1)$ give at most 13 together. Whichever line was fixed, at least one pair is entirely outside it. The total is at most $18+13+4\cdot9=67$.

**Shared.** When both colors coincide as sets, label classes so $T_i\subseteq V_i$ for every $i$. When only one is shared, label the shared color 0 on both sides. Label the row-only color 1 on the row side and the column-only color 2 on the column side. Use label 2 for all remaining rows and 1 for all remaining columns. Then

$$
T_0\subseteq V_0,\qquad T_1\subseteq V_1,\qquad V_2\subseteq T_2.
$$

Here $V_0$ equals $T_0$ except possibly for the sentinel, which lies in $V_0$ or $V_1$. Every member of $T_2$ belongs to $V_1$ or $V_2$.

By fact 3 each diagonal entry is at most seven. Outside the fixed line are two such entries, so a total of 68 requires both to equal seven and all four other entries outside that line to equal nine. Let $i,j$ be the two diagonal indices. Both cross blocks $(i,j),(j,i)$ must therefore give nine.

* If $T_i\subseteq V_i$ and $T_j\subseteq V_j$, the diagonal of $i$ needs four active columns, whereas $(j,i)$ has exactly three. Thus the first row of $i$ precedes the first row of $j$. Interchanging them gives a contradiction. The transposed argument works for two inclusions in the other direction.
* For the pair 0 and 2 with one shared color, if the sentinel is outside $V_0$, then $V_0=T_0$ and the transpose applies. If it is in $V_0$, then $(2,0)$ includes every row of $T_2$, of which at least four are needed in the diagonal. Again nine is impossible.
* For the pair 1 and 2, block $(1,2)$ has exactly three active columns. The first row of $T_1$ precedes that of $T_2$, because $(1,1)$ has at least four active columns in $V_1$ while $(2,1)$ has only three. Hence the diagonal $(2,2)$ has at most three active columns. The first two rows of $T_2$ cannot be in $V_1$, since all three active columns in $(2,1)$ must come at or after its third row. Those first two rows therefore belong to $V_2$, and are the first two active columns in $(2,2)$. Their degrees are one and two. The last column supplies at most three singleton records, giving at most six in total, contradicting seven.

This proves the upper bound in every case.

## A coloring that attains 85

Here is a compact specification to reproduce the lower bound. Use five colors. In the D/H branch let positions 2 through 5 have distinct colors. Give 1 the color of 3. Among indices 6 through 100 assign the colors of positions 4, 5, 2, 3 respectively to the four groups

$$
\{6,7,8\},\quad\{9,10,11\},\quad\{14,94,95\},\quad\{96,97,98\}.
$$

Use the fifth color elsewhere. Bit 1 distinguishes D from H. Label the three row classes by $i=0,1,2$ for the first two groups and their complement, and the column classes by $j=0,1,2$ for the last two groups and their complement. In D use $j=0$.

For the last probe use the same reference colors but now assign them to four single indices. For the colors of 4 and 5 use $6+3i,7+3i$, except in $(2,2)$ where they go to 94 and 95. For the colors of 2 and 3 use the pair $(94,95),(97,98)$ or $(99,100)$ according to $j$. This gives eight singletons in D and the following matrix in H.

| $i$ versus $j$ | 0 | 1 | 2 |
| --- | --- | --- | --- |
| 0 | 9 | 9 | 6 |
| 1 | 9 | 9 | 6 |
| 2 | 7 | 6 | 6 |

For the A/F branch, copy the two row-color groups but give position 2 the color of 4 in both remaining probes. Use the fifth color on indices outside these row groups. Bit 1 distinguishes A from F in probe two. The three F groups have sizes 3, 3 and 89, and the last probe singles out the first two indices in each. This isolates eight F lists. Together with A and B the total is $67+8+8+2=85$.

## Verification

[verify.py](verify.py) reconstructs the lists by a stack, applies the decision tree using only earlier responses and checks all 4,847 final records by membership, obtaining 101 distinct responses and 85 singleton responses. It also enumerates the cut table independently and tests the structural bounds on 25,275 assignments of labels on six ordinary positions and one sentinel. Each small block allows every partition into at most three row groups and three column groups. [Singletons.lean](Singletons.lean) verifies the arithmetic bounds on label counts, the cut and case totals, and the numerical inequalities in the final conflicts. The arguments about the ordered board and the explicit color assignments are given above.

Run here with Lean 4.37.1 and Python 3.10 or later.

~~~sh
lean -DwarningAsError=true Singletons.lean
python3 verify.py
~~~
