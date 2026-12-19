# Reconstructing a graph from a diameter path and k extra vertices

Monther R. Alfuraidan and Suliman Khan, [Characterization of trees with Laplacian eigenvalues of multiplicity n − d − 2](https://arxiv.org/abs/2612.21768), [Problem 1](https://arxiv.org/pdf/2612.21768#page=14). Characterize connected simple graphs of order n and diameter d having a Laplacian eigenvalue of multiplicity n − d − k ≥ 2 for k = 1 or 2.

## A construction and a recognition test

Put r = d+k. Choose **any** shortest path of length d. Keep its first d vertices and try adding k further vertices to form a set S of r vertices. The last vertex of the path is eligible. Only the following data are needed to predict all edges on the vertices outside S.

* Edges within S and the full degrees there.
* The neighborhood in S of each remaining vertex u, recorded as a row bᵤ with −1 at neighbors and zero elsewhere.
* A real parameter x. For recognition the finite list of candidates is given below.

Form the r by r matrix C with diagonal degree minus x and with −1 at edges of S and zero at other off-diagonal positions. Require C to be nonsingular. Solve cᵤ C = bᵤ for every outside vertex.

**Exactly the desired graphs arise from the following rule**, keeping connected simple outputs of diameter d with the chosen path and checking the indicated degrees.

* For distinct outsiders u and v, put an edge when cᵤ bᵥᵀ is −1, leave it out when the result is zero, and reject every other value.
* The resulting degree of each outsider u must equal x + cᵤ bᵤᵀ.

When recognizing a given graph, take any fixed r+1 vertices B. It suffices to try the real eigenvalues of the principal submatrix L[B,B] of the **full** Laplacian. Its diagonal uses the original degrees. There are at most r+1 candidates. Thus the same path and candidate list work for every choice of anchors. For k = 1 there are n−d choices of S, and for k = 2 there are (n−d)(n−d−1)/2.

Two outside vertices with the same neighborhood in S must be twins. They have identical neighbors away from the pair. In that case x is the degree of either vertex plus one if they are adjacent, or just its degree if they are nonadjacent. In particular repeated profiles force an integer parameter.

## Proof

Let A = L−xI. We seek rank r. The first d path rows are always independent. In the columns corresponding to the last d path vertices the diagonal consists of −1 entries, and entries above it vanish because an edge skipping a path step would shorten the path. Equivalently, test any proposed dependence at the vertex just beyond its last nonzero coefficient.

Extend those d independent rows to a basis of the row space, indexed by S. The square restriction to S is invertible. Indeed, a combination vanishing on S vanishes everywhere, since symmetry expresses each column as a combination of the columns indexed by S. Independence then forces all coefficients to vanish. Each outside row is now uniquely determined by its entries on S. Evaluating this combination off S gives exactly the two rules. Every principal block on r+1 vertices is singular after the shift, which supplies the finite list.

Conversely the invertible block gives r independent rows. The two rules and the defining systems express every other row in their span. Thus the rank is exactly r. Rank-nullity gives the stated eigenspace dimension, equal to the usual eigenvalue multiplicity for a real symmetric matrix.

## Verification

[Extensions.lean](Extensions.lean) uses Mathlib's simple graphs, diameter, Laplacian and real eigenspaces. `Laplacian.classification` works for every choice of path and sample B. `Laplacian.graph_test` constructs the needed choices for every connected input. `Laplacian.twins` proves the consequence for repeated neighborhoods. The argument works for any natural k satisfying the size condition. This algebraic description uses k extra vertices beyond the first d, with no enumeration of isomorphism types.

```sh
(cd problems/f3-forest-edge-indifference && lake env lean -DwarningAsError=true ../laplacian-extensions/Extensions.lean)
python3 problems/laplacian-extensions/verify.py
```

The Python check compares direct integer elimination with bordered minors for all connected labelled graphs on four and five vertices, then samples larger graphs and complete bipartite families. For the five-cycle it computes all order-four minors modulo x²−5x+5, covering both irrational roots exactly.
