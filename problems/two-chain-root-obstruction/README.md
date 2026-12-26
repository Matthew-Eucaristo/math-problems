# The unique obstruction to pairing two odd increasing chains

Bouvel, Fertin and Vialette ask for structure behind the exceptional profiles at lengths 6 and 10 in [*Equitable Increasing Decompositions of Permutations*, §5.2, p. 33](https://arxiv.org/pdf/2612.05879v1#page=33). They also ask about [counting unordered realizations, p. 36](https://arxiv.org/pdf/2612.05879v1#page=36).

## Classification

Suppose a permutation of length 2m admits two increasing subsequences of length m partitioning its entries. If m is even then it admits m increasing pairs, by pairing within each subsequence. For **odd m ≥ 3**, it fails to admit m increasing pairs exactly for the single permutation

```text
m+1, m+2, ..., 2m, 1, 2, ..., m.
```

Indeed fix one decomposition into subsequences A and B. If any increasing pair joins the two, remove that pair. The remaining subsequences have even lengths, so pair consecutive entries in each. Otherwise all cross pairs are decreasing. An entry b of B cannot appear between two entries a and c of A, because we would have a < c and a > b > c. Exchanging A and B gives the same restriction. Thus there are two contiguous blocks, and all values of the first are larger. Conversely, no increasing pair can leave either displayed block, whose length is odd.

This proves uniqueness for all lengths twice an odd prime and also covers odd composite m. For example at length 10 the only obstruction is 6789(10)12345.

## Counting decompositions into two equal chains

Draw the inversion graph, joining two positions if their entries occur in decreasing order. An ordered split into two increasing subsequences is precisely a proper two-coloring. If the graph is not bipartite there are zero splits. Otherwise each connected component has exactly two orientations, including when it consists of one vertex. Write aᵢ,bᵢ for the sizes of the two classes of component i.

The number of unordered equal splits is

```text
½ [x^m] ∏ᵢ (x^aᵢ + x^bᵢ).
```

Choosing one term per factor specifies membership in the first color class, and selecting the coefficient enforces balance. Swapping all colors acts without fixed points. Equal exponents must retain their multiplicity. Building the graph and accumulating this coefficient takes O(m²) arithmetic operations on integers of O(m) bits. This addresses the counting question for two chains. Larger variable numbers of chains are outside the result.

Run `python3 -I -B verify.py` to compare against direct splits and perfect pairing searches on all permutations of lengths 2, 4 and 6. Run `lean -DwarningAsError=true Parity.lean` with Lean 4.37.1 for the parity repair and interleaving contradiction. The graph correspondence and counting formula are proved above.
