# When does a coarsest positive partition exist?

**Q391 · proposed answer to [Păun, Problem 1.25](https://arxiv.org/pdf/2611.41266v3#page=14).** We give exact counts for both positivity tests on pairs of partitions. In the second part we interpret “the least fine partition” using the refinement order of [Definitions 1.17–1.19](https://arxiv.org/pdf/2611.41266v3#page=11). A greatest feasible row partition can fail to exist. We also give the counts for two other readings, maximal under coarsening and fewest blocks.

## From entries to witnesses

Let $P$ have nonnegative entries, with row set $M=[m]$ and column set $N=[n]$. For $V\subseteq N$ write

$$
 S(V)=\{i:\text{some }j\in V\text{ has }P_{ij}>0\}.
$$

Call a row partition $\Delta$ feasible for a column partition $\Sigma$ if each $V\in\Sigma$ has a witness, a block $U\in\Delta$ contained in $S(V)$. This is precisely $[\Delta]$-positivity on $\Sigma$. Refining the row partition preserves feasibility.

For any collection $L$ of allowed nonempty subsets of $N$, compute

$$
 D_L(\varnothing)=1,\qquad
 D_L(X)=\sum_{\substack{V\in L,\ V\subseteq X\\\min X\in V}}D_L(X\setminus V)\quad(X\ne\varnothing).
$$

In any partition exactly one block contains $\min X$. Hence $D_L(X)$ counts partitions of $X$ into allowed blocks, with no ordering factor.

## First count

For each row partition take $L_\Delta$ to consist of the nonempty $V$ with at least one witness in $\Delta$. The answer is

$$
 \boxed{\sum_{\Delta}D_{L_\Delta}(N).}
$$

This loops over just the row partitions and uses at most $3^n$ subset transitions per partition. The next count avoids looping over partitions entirely.

## A forced partition for the second count

Fix $\Sigma$. If some support $S(V)$ is empty, the answer for this $\Sigma$ is zero. Otherwise set

$$
 F=\{i\in M:\text{some }V\in\Sigma\text{ has }S(V)=\{i\}\}.
$$

Every feasible $\Delta$ has $\{i\}$ as a block for each $i\in F$. Conversely any two different indices outside $F$ can be placed together by merging just those singletons in the discrete partition. A support losing one of these singletons either contains both or has another singleton available.

Consequently the **only** possible greatest feasible partition consists of the singletons of $F$ and one further block $M\setminus F$ if nonempty. Call it $D(F)$. It is coarser than every feasible partition, so the sole remaining test is its own feasibility.

For an explicit total, range over $H\subseteq F\subseteq M$. Form $L(F,H)$ from all nonempty $V$ satisfying both conditions below.

1. $S(V)$ contains some block of $D(F)$.
2. If $S(V)=\{i\}$ then $i\in F\setminus H$.

The answer to the greatest-partition reading is

$$
 \boxed{\sum_{F\subseteq M}\ \sum_{H\subseteq F}
 (-1)^{|H|}D_{L(F,H)}(N).}
$$

Indeed for fixed $F$ the inner sum uses inclusion-exclusion to require that **every** index of $F$ occurs as a singleton support. Singletons outside $F$ are forbidden even if only one row is left over. Each column partition therefore contributes at exactly its true forced set, and there only if $D(F)$ works. The formula takes at most $3^{m+n}$ subset transitions, besides the preparation of the allowed sets. All counts use integers.

## Other interpretations

**Maximal.** A row block is essential if it is the unique witness for some $V$. A feasible partition is maximal precisely when at most one row block is inessential. Indeed merging an essential block with any other loses its unique task, since the other block is not contained in that support. Conversely two inessential blocks can be merged. If they were the only two witnesses for a support, their union still witnesses it. Any strict coarsening can be reached by pairwise merges, and a feasible final partition would make every intermediate refinement feasible too.

Thus in the first recurrence keep a set of marks, initially empty. Mark $U$ each time a chosen $V$ has $U$ as its unique witness. At the empty remainder count one exactly when at least $|\Delta|-1$ distinct blocks are marked.

**Fewest blocks.** For each fixed $\Sigma$ and subfamily $J\subseteq\Sigma$, allow as row blocks those nonempty $U$ contained in none of the supports $S(V)$ for $V\in J$. Compute the same subset recurrence on $M$ with these allowed blocks and an extra factor $z$ per step. Call the result $B_J(z)$. Then

$$
 B(z)=\sum_{J\subseteq\Sigma}(-1)^{|J|}B_J(z)
$$

counts feasible row partitions by their number of blocks, by excluding supports left unwitnessed. Take the coefficient at the smallest exponent with nonzero coefficient, or zero for the zero polynomial. Sum this over all $\Sigma$. Using $B(1)$ instead independently gives the first count.

## Example where the readings disagree

Take the matrix

$$
 P=\begin{pmatrix}1&1\\1&0\\0&1\\0&0\end{pmatrix}.
$$

For separate columns the two supports are $\{1,2\}$ and $\{1,3\}$. No singleton is forced and one block cannot work. The partition $1\mid234$ uses the fewest blocks. The partition $12\mid3\mid4$ is also maximal, since the first two blocks are essential.

| Column blocks | Feasible | Greatest | Maximal | Fewest blocks |
|---|---|---|---|---|
| Separate | 8 | 0 | 4 | 1 |
| Together | 14 | 0 | 7 | 7 |
| Total | 22 | 0 | 11 | 8 |

When the columns are together every partition with at least two blocks works, since some block omits row 4. Still no single feasible partition is coarser than all the others. When every matrix entry is positive, by contrast, the first count is the product of the two Bell numbers and each other count equals the Bell number of $n$.

## Verification

Run `python3 -IB verify.py` for the [recurrences](verify.py) and `python3 -IB independent.py` for [direct enumeration](independent.py). The first compares two evaluations of the feasible count on 840 matrices. The second tests each pair of partitions using actual row sums, then compares every feasible partition with every other by refinement and cardinality. All four totals agree on 4,936 binary matrices including every four-by-three case. Support suffices for all nonnegative entries. The proofs have no claim of formal verification or historical priority.
