# Counting distinct Dyck involutions by synchronized pivots

[Einar Steingrímsson, Question 1, p. 11](https://arxiv.org/pdf/2612.37690v2#page=11) asks how many distinct involutions arise from all choices of path orders in the area–bounce classes. We give a finite recurrence for **every** semilength, including a failure test, and evaluate it through seven. It requires no assumption that Conjecture 1 holds universally.

| Semilength | Distinct involutions |
|---:|---:|
| 0–4 | 1 each |
| 5 | 8 |
| 6 | 196608 |
| 7 | 1222733579296920738150424577085171966777753600000000 |

## Input rows

A Dyck path has east-step heights $j\le e_j\le n$ in nondecreasing order, $1\le j\le n$. Starting at $q=n$, repeat until $q=0$. Put $p=\#\{j:e_j<q\}$. In row $y$, starting at zero, put points

$$
(e_{p+r}-q+r-1,y),\qquad 1\le r\le q-p.
$$

Replace $q$ by $p$ and increase $y$ by one. The sums of the two coordinates give area $A$ and bounce $B$, respectively.

Assign the slots $0,\ldots,n-1$ bijectively to the points. For each point $(x,y)$ assigned slot $s$, choose an ordered list of $y$ nonnegative integers summing to $s-x-y$. A negative sum is impossible, and a list of length zero requires sum zero. Sort all positive entries together in decreasing order to form a partition. Each path gives one binary row, recording the parity of the number of occurrences of each partition. Columns run from the lexicographically largest partition down. These are the rules of §§1.2–1.3.

Within a class, process the rows in a chosen order. If a leading column has already been used, add its saved row modulo two and repeat. Otherwise save this residual row under its leading column, the path's label. A zero residual is failure. Match paths between $(A,B)$ and $(B,A)$ by equal labels.

## One small example

In the paper's Table 1, two classes at $n=7$ have the following rows on the columns $(2),(1,1)$.

| Path | (2) | (1,1) |
|---|---:|---:|
| P | 1 | 0 |
| Q | 1 | 1 |
| P′ | 1 | 1 |
| Q′ | 1 | 0 |

Either path in the first class can receive label $(2)$. The same is true in the second class. Four order pairs yield only two maps, since exchanging both orders gives the same matching. This is why the recurrence uses set union.

## The recurrence

First run elimination once in each class. If any run fails, or if a class and its transpose have different label sets, the answer is zero. Indeed the saved leading columns are precisely all possible leading columns of nonzero vectors in the span. In any nonempty sum of saved rows the earliest leading column survives. The saved rows span the input by triangular elimination, and success is equivalent to independence. These facts also prove that the test is independent of row order, as in Proposition 1 of the paper.

A diagonal class contributes one, since each path matches itself. For each $A<B$, call the two classes $L,R$ and list their common pivot columns $c_1,\ldots,c_m$ from largest partition down. A subset of $k$ paths on either side is **feasible** if the square binary minor on those paths and columns $c_1,\ldots,c_k$ is nonsingular. The empty subset is feasible.

For feasible $S\subseteq L,T\subseteq R$ of equal size, let $H(S,T)$ be a set of matchings. Initialize $H(\varnothing,\varnothing)=\{\varnothing\}$. Otherwise take the union over $u\in S,v\in T$ with both deletions feasible,

$$
H(S,T)=\bigcup_{u,v}
\{M\cup\{(u,v)\}:M\in H(S\setminus\{u\},T\setminus\{v\})\}.
$$

The answer is the product of $|H(L,R)|$ over the unordered pairs of distinct classes. The reverse matching is forced by involutivity, and choices in disjoint class pairs are independent.

### Why simultaneous deletion works

In any successful run, a row ending with label $c_i$ can only have used saved rows with labels $c_j$ for $j<i$. Each cancellation moves the lead strictly to the right. Replay the rows in order of their final labels. By induction all the required earlier rows have their original residuals, so exactly the same cancellations occur. The final column is still unused. Both sides of an attainable matching can therefore be processed in the **same label order**.

A set of $k$ paths has $k$ independent rows. Its elimination leads are among the global pivot columns by the span observation. Restricting to the first $k$ global pivot columns leaves full rank exactly when all its leads belong to those columns. Indeed, a later lead gives a zero restricted residual, whereas $k$ distinct earlier leads give a triangular basis. Thus a path order gives successive labels $c_1,\ldots,c_m$ precisely when every prefix set is feasible. For the reverse implication use that processing another path preserves all previous labels.

Deleting the last matched pair in synchronized order now yields exactly the recurrence. Conversely each permitted extension gives feasible prefixes in both classes, hence a realizable matching. Taking a union counts a map once however many synchronized orders witness it.

### Implementation and audit

[verify.py](verify.py) memoizes pairs of feasible subsets. Each matching is a list of target indices in fixed source-index order. Lists with shared continuations are stored in a trie with identical subtrees merged. To extend a matching, insert the new target at the position of its source index. Union groups lists by first entry and recurses on the tails. This avoids traversing every possible pair of initial path orders, although the set of distinct matching lists may still be large.

The program checks the path total against the Catalan number, reproduces the displayed example, and compares **each** off-diagonal factor through $n=7$ with the paper's literal elimination over all row orders on each side, pairing the resulting distinct assignments. Both computations share the input parity rows.

[Flags.lean](Flags.lean) proves the synchronization lemma for arbitrary successful binary elimination traces. It includes the strictly increasing lead after cancellation, preservation of the necessary saved rows, and replay in a common sorted order. The minor characterization, path encoding and counting argument are given above.

Run from this directory with Lean 4.37.1 and Python 3.10 or later.

```sh
lean -DwarningAsError=true Flags.lean
python3 verify.py
```
