# Extending a prescribed cycle family by finite parity tests

[Mohammad Javaheri, arXiv:2612.12044v1, Problem 7.2, p. 20](https://arxiv.org/pdf/2612.12044v1#page=20). Which infinite families of edge-disjoint cycles extend to a cycle double cover? A cycle in this paper is any finite even edge set. Repetitions in a cover are allowed. As in Theorem 1.4, all prescribed cycles below are nonempty. If an empty cycle is explicitly required, extension is impossible since every member of a cover must be nonempty.

## Answer

Number the vertices and the edges separately from zero. Give each edge $e$ demand $r(e)=1$ if a prescribed cycle uses it, and $2$ otherwise.

**The family extends exactly when there exists one sequence of natural numbers $b(0),b(1),\ldots$ that passes every finite test below.** There is no compatibility requirement on choices made during different tests. Each finite test takes the prescribed-use flags for its edges as input. Scanning an infinite list of cycles need not decide such a flag. The only additional data shared between tests are the numbers $b$. The test uses the incidence lists and the union of the prescribed edge sets. In particular, regrouping those edges into different disjoint cycles cannot affect extendibility.

For each $m\ge 0$ do the following.

1. Take vertices $0,\ldots,m$. Let $W$ consist of all incident edges together with edges $0,\ldots,m$. The palette of $e$ is $P_e=\{i\le b(e):e\le b(i)\}$. All the sets are finite.
2. Use a binary matrix with these vertices as rows and columns numbered $0$ through $\max_{e\in W} b(e)$. Start a table containing the zero matrix alone.
3. For each edge $e\in W$, choose $r(e)$ distinct columns from $P_e$. Toggle their bits in every row incident with $e$. The new table consists of all matrices reachable from the previous table over every such choice. Merge duplicates. Having no choices makes the table empty.
4. Pass if the zero matrix is in the final table.

For any proposed $b$, failure has a finite witness. The quantifier over $b$ and the requirement to pass for all $m$ are essential to the statement. This criterion gives no finite stopping rule for the general infinite input.

## Proof

Take an extension and remove one copy of each prescribed cycle. The remaining nonempty cycles form a countable multiset since each contains an edge and each edge occurs at most twice. Enumerate them as $C_i$, using empty slots if needed. Choose $b(j)$ at least as large as every edge number in $C_j$ and every index of a cycle containing edge $j$. Then $e\in C_i$ implies $i\in P_e$. On each edge choose precisely its remaining cycle indices. Every column has even incidence at every tested vertex, as required.

Conversely, use the successful table for each $m$ to recover choices on $W$. A fixed edge has only finitely many options. By Rado's selection lemma one can select a global assignment whose restriction to any finite set agrees with some test far enough out. For example, to check vertex $v$ request agreement on its incident edges and the edge numbered $v$. The chosen test then includes vertex $v$ itself. Hence each column has even incidence everywhere.

Let $C_i$ be the set of edges carrying column $i$. The second palette inequality forces $C_i\subseteq\{0,\ldots,b(i)\}$. Thus each column really is finite. Drop empty columns, then put back all the prescribed cycles. The residual demands give exactly two occurrences at each edge.

The proof works for arbitrary countably indexed, locally finite, loopless incidence data, including parallel edges. The graphs of Theorem 1.2 have these properties by the paper's definition of 2-connectivity and Lemma 2.1. No planar drawing or list of candidate cycles enters the parity computation.

## Example

In a one-sided ladder number the squares $0,1,\ldots$. Prescribe every odd square as its own cycle. Add square $0$ and the rectangular boundaries of the triples $[2j,2j+2]$ for $j\ge0$. Even horizontal positions are covered by two added cycles and odd positions by one added and one prescribed cycle. Each positive rung joins an odd and an even square and lies in one prescribed cycle and one added cycle. Rung zero lies in two added cycles. The prescribed cycles meet the boundary.

## Verification

`Parity.lean` proves `Extend.problem_7_2`, including preservation of the given cycles, the finite table recurrence, both directions of the infinite step and finiteness of the resulting cycles. Families are sequences of finite edge sets with empty positions ignored. The formalization takes the incidence lists as input. The planar embedding facts used to obtain them and the illustrative ladder are separate from the theorem.

```sh
(cd problems/f3-forest-edge-indifference && lake env lean -DwarningAsError=true ../infinite-cycle-extensions/Parity.lean)
python3 problems/infinite-cycle-extensions/verify.py
```

The independent check enumerates possible edge sets one column at a time and compares the reachable demands with the parity table. The methods agree on 3,492 windows, of which 220 pass. It also checks the first 600 ladder edges and 404 vertices.
