# When two local antimagic total weights suffice

[Gee-Choon Lau, arXiv:2612.15117v2, Problem 3.1, p. 19](https://arxiv.org/pdf/2612.15117v2#page=19) asks for necessary and sufficient conditions for a bipartite graph, possibly disconnected, to have local antimagic total chromatic number two.

**A finite criterion.** For a simple graph with $n$ vertices and $m$ edges, start with the label set $R=\{1,\ldots,n+m\}$ and zero incident sums $s_v$. Process each edge once. For each possible unused label remove it from $R$ and add it to the sums at both endpoints. Merge states with identical remaining labels and sums. For each final state try each proper ordered bipartition $(X,Y)$ into nonempty classes. This allows each component its own orientation.

1. Set $a=\min R+\max_{v\in X}s_v$. Remove all $a-s_v$ for $v\in X$ from $R$ to obtain $R'$.
2. Set $b=\min R'+\max_{v\in Y}s_v$. Reject if $a=b$ or any proposed weight is smaller than the incident sum at that vertex.
3. Accept if the multiset of $a-s_v$ on $X$ together with $b-s_v$ on $Y$ is exactly the original remaining set $R$.

The answer is two **if and only if** some state and ordered bipartition pass. This test eliminates the permutation search over vertex labels and both target weights. It can still be exponential and gives no family-specific closed formula.

## Why the weights are forced

In any valid labeling, choose $X$ to contain the vertex with the least unused label. All vertices in $X$ have the same weight, so the least label pairs with the largest incident sum in $X$. This forces $a$ and every vertex label on $X$. The same argument on the remaining labels forces $b$. Conversely a passing state comes from a sequence of distinct edge labels. The final multiset test completes it to a bijection. Its two distinct weights are proper. One weight is impossible with any edge. For an edgeless graph with at least two vertices, distinct vertex labels alone rule it out.

For example, on a path of three vertices with edge labels 1 and 2, choose the endpoints as $X$. Their sums are 1 and 2, and the remaining labels are 3, 4 and 5. The two endpoint labels must be 4 and 3. The center gets 5, so the weights are 5 and 8.

## Reproduce

Run `lean -DwarningAsError=true Criterion.lean` with Lean 4.37.1. The theorem `TwoWeights.characterization` works for every finite vertex set indexed by `Fin n`, with one pair per edge. It includes the connected and disconnected families in the question. Run `python3 verify.py` for a comparison against all total label permutations on all labeled simple graphs with $n\le6$ and $n+m\le8$.
