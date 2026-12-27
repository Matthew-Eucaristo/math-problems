# Equitable increasing partitions can force arbitrarily many mixed classes

**Proposed answer to the question after Example 3.16.** The function $\mu(m)$ of [Bouvel, Fertin and Vialette, page 27](https://arxiv.org/pdf/2612.05879v1#page=27) tends to infinity. More precisely, for every $k\ge3$ and every sufficiently large $m$ we construct a 321-avoiding permutation of length $km$ with a **unique** partition into $k$ increasing subsequences of size $m$, up to their order. Every one of the $k$ subsequences is mixed for **every** bipartition into two increasing subsequences.

The authors ask separately about polynomial-time recognition in [Section 6](https://arxiv.org/pdf/2612.05879v1#page=35). The construction rules out the proposed constant bound on the number of mixed classes. The complexity of recognition remains open here.

## What is being minimized?

Connect two entries by an edge when their relative order by position disagrees with their relative order by value. This is the inversion graph. An increasing subsequence is exactly an independent set. Suppose the graph admits a split into two independent sides. A class in an equal-size partition is *mixed* if it uses both sides. Minimize the number of mixed classes over both the size-$m$ partitions and the choices of sides, and then take the supremum over eligible permutations, allowing the number of classes to vary. This is $\mu(m)$.

[Their Lemma 3.12](https://arxiv.org/pdf/2612.05879v1#page=24) gives an upper bound of $m-1$ by collecting classes whose counts on one side add to a multiple of $m$. Their Example 3.16 forces three mixed classes at $m=5$. Our aim is to force a prescribed number $k$. We make one row per intended class. A special entry in each row restricts the large blocks it can use. A succession of smaller blocks prevents exchanges between rows.

## The array

Use rows $i=1,\ldots,k$. Read the column names from left to right as

$$X_{k-1},\ldots,X_2,X_1,A,H,B,Y.$$

Number them $-(k-1),\ldots,-1,0,1,2,3$ respectively. A block consists of one or more entries. Join every pair in consecutive columns for which the **left** entry has **larger** row index. There are no other edges. Entries of the same row can always stay together.

Choose the block sizes backwards from row $k$. Let $T_i$ count all entries outside column $A$ in rows strictly after $i$. Put $q_i=T_i+1$. Fill row $i$ as follows.

- A single pivot in $H$.
- $q_i$ entries in $B$, and $q_i$ in each of $X_1,\ldots,X_{i-1}$.
- $q_i$ entries in $Y$ if $i<k$. Leave the last $Y$ block empty.
- Leave all other $X$ blocks empty.

Set $M_k=1+T_0$. Choose any $m\ge M_k$ and fill $A$ to make each row have size $m$. There are fewer than $m$ entries outside $A$ in the entire array, so every $A$ block is positive and **every class of size $m$ must meet $A$**.

For $k=4$ and $m=376$ the counts are

| Row | $X_3$ | $X_2$ | $X_1$ | $A$ | $H$ | $B$ | $Y$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 0 | 0 | 0 | 125 | 1 | 125 | 125 |
| 2 | 0 | 0 | 31 | 282 | 1 | 31 | 31 |
| 3 | 0 | 6 | 6 | 351 | 1 | 6 | 6 |
| 4 | 1 | 1 | 1 | 371 | 1 | 1 | 0 |

For instance, the third row has six entries in $X_2$ because the entire last row has only five entries outside $A$. This one-entry margin is what makes the proof work.

## Realizing the graph by a permutation

For the position order, pair every even column with the next column to its right. For the value order, pair every odd column with the next column to its right. Pad the ends with empty columns as needed. In each order read the pairs from left to right. Within a pair, read by increasing row, left before right on a tie. Keep a fixed internal order within each block. Write each entry's rank in the value order at its place in the position order.

Two consecutive columns are paired in exactly one order and separated in the other. Their entries reverse order exactly for the edges specified above. All other comparisons agree. Thus this is the desired inversion graph. Column parity gives two independent sides, which implies 321-avoidance since a decreasing triple would be a triangle.

The graph is connected. Across any two consecutive columns, all edges lie in one component. Indeed the largest row on the left and the smallest on the right are adjacent and together touch every nonisolated vertex of this two-column graph. For every interior column there is a row with neighbors on both sides. In $X_r$ take row $r+1$ when $r<k-1$, and in $A,H,B$ take row 2. The consecutive components therefore join. Every entry has a neighbor. In $X_r$ use the next column to its right, in $Y$ use $B$, and in $A,H,B$ use a smaller row to the right or a larger one to the left. Here $k\ge3$ is used. Consequently every bipartition agrees with column parity up to swapping the sides.

## Why the partition is forced

Consider **any** equitable partition into $k$ independent classes of size $m$. Write $C_i$ for the class containing the pivot of row $i$. At first these classes might coincide. The pivot forces all $A$ entries of $C_i$ to have row at most $i$, and all its $B$ entries to have row at least $i$.

We will use one counting observation. Suppose $C_l,\ldots,C_i$ are distinct and contain no entries in rows below index $l$ (that is, with index less than $l$). They need $(i-l+1)m$ entries. Their only possible supply consists of

1. the $(i-l+1)m$ entries of rows $l$ through $i$,
2. at most $T_i$ further entries, since column $A$ is forbidden in later rows.

**Every block of size $q_i$ in row $i$ must contribute to these classes.** Missing even one such block would leave at most $(i-l+1)m-1$ places. This holds even when the partition can split any block.

Proceed by induction on $i$. We will force a representative in $C_i$ from every nonempty $B,X_r,Y$ block of its own row, and exclude all earlier rows.

### First force B

For every $h<i$, the already forced $B$ entry in row $h$ is adjacent to the pivot of row $i$. Hence $C_1,\ldots,C_i$ are distinct. Apply the observation with $l=1$ to $B$ in row $i$. No earlier $C_h$ can receive an entry from this block, as it contains a $Y$ entry in row $h$. Thus $C_i$ meets its own $B$ block.

### Move along the X columns

For $r=1,\ldots,i-1$, suppose the $X$ blocks up to $X_{r-1}$ have been forced in $C_i$. Consider only $C_r,\ldots,C_i$. None can use any entry from a row $h<r$. To see this, take $r\le j\le i$.

- The pivot in row $h$ belongs to the distinct class $C_h$. A $B$ entry there conflicts with the pivot of $C_j$, and a $Y$ entry there conflicts with its forced $B$.
- If $h<r$ then $r\ge2$, so $C_j$ contains $X_1$ in row $j$, blocking $A$ in row $h$.
- Every nonempty $X_s$ in row $h$ has $s<h$. It is blocked by the already forced $X_{s+1}$ in row $j$, since $s+1<r$.

Apply the observation with $l=r$ to $X_r$ in row $i$. Each $C_j$ with $r\le j<i$ is blocked. For $r=1$ it contains an $A$ entry of row at most $j$. For $r>1$ it contains $X_{r-1}$ in row $j$. Either conflicts with $X_r$ in row $i$. Only $C_i$ can take the required representative.

### Finish the row

The preceding exclusion argument now applies with $r=i$, so $C_i$ uses no earlier row. When $i<k$, the observation with $l=i$ forces a $Y$ entry in its own row. This completes the induction, including the first row where there are no $X$ columns to force.

Every pivot now belongs to a distinct class, and every class contains the pivot and a $B$ entry. These are on opposite sides of the unique bipartition. Moreover $C_k$ consists of the whole last row because it cannot use any earlier row. Removing it and working backwards shows that every class is its original row.

## Growth and checks

There are at most $(k+2)q_i$ entries outside $A$ in row $i$. Therefore $T_{i-1}+1\le(k+3)(T_i+1)$ and $M_k\le(k+3)^k$. In particular

$$m\ge(k+3)^k\quad\Longrightarrow\quad \mu(m)\ge k.$$

This proves divergence and gives $\mu(m)=\Omega(\log m/\log\log m)$ by taking $k=\lfloor\log m/(2\log\log m)\rfloor$ for large $m$. The actual sufficient thresholds $M_3,M_4,M_5,M_6$ are 64, 376, 2,596 and 20,596. These are construction sizes. We do not claim they are minimal.

From this directory, with Python 3.10+ and Lean 4.37.1, run

```sh
python3 -I -B verify.py
python3 -I -B verify.py --emit 4 --length 376
lean -DwarningAsError=true Guard.lean
uv run --no-project --with z3-solver==5.5.0.0 python -I -B independent.py
```

- [verify.py](verify.py) checks the margins, connectivity and the two orders for $3\le k\le25$ at two lengths each. It expands the permutations through $k=5$ and checks every comparison through $k=4$.
- [Guard.lean](Guard.lean) labels columns from right to left starting at zero. It proves the counting observation from list cardinalities and the strict margin, and checks the induction forcing distinct pivots, the indicated blocks and the exclusion of earlier rows. The hypotheses about the partition data, permutation construction, connectivity, backward uniqueness argument and asymptotic bound are justified in writing.
- [independent.py](independent.py) uses a separate generator and integer constraints. A variable counts the copies of one block assigned to a color. Adjacent blocks may not share a color. All colorings are allowed up to relabeling by first appearance on the pivots. If two pivots shared a color this ordering would still be possible. The program requires a feasible partition, then excludes the row partition and tests again at $k=3,4,5,6$ with $m=M_k$ and $M_k+17$. These finite checks are independent of the induction.
