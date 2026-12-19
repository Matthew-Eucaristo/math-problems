# A counting criterion for fault-tolerant visibility

[Serafino Cicerone, arXiv:2612.20000v1, §8, p. 28](https://arxiv.org/pdf/2612.20000v1#page=28) asks when dual sets exist between the two geodesic connectivity bounds, and which graphs attain the upper bound for the stabilization threshold. Here are finite criteria for both on general finite simple graphs. They use the same list of local obstructions. The size of that list can be exponential or larger.

## Build the obstructions

For each nonedge $uv$ take all packings of $k+1$ internally disjoint shortest paths from $u$ to $v$. For each packing record the union of its internal vertices. Form each possible set $B$ obtained by choosing one vertex from **each** recorded union. If there are no packings this gives the single set $B=\varnothing$.

A pattern $(S,T)$ occurs in a candidate $X$ when $S\subseteq X$ and $T\cap X=\varnothing$. Insert the following forbidden patterns in the list $L$ for each $uv,B$.

* For mutual visibility insert $(B\cup\{u,v\},\varnothing)$.
* For dual visibility keep those patterns and also insert $(B,\{u,v\})$.

Indeed, every packing meets $X$ internally exactly when some such $B$ is contained in $X$. Repeated patterns can be discarded. Any pattern containing another in both coordinates can also be discarded, keeping a single minimal representative. In diameter two, if there are $c$ common neighbors, the minimal $B$ are precisely the subsets of those neighbors of size $\max(0,c-k)$.

## Evaluate the numbers

Start with required and excluded sets $S=T=\varnothing$. For a desired size $r$, process the list by the recurrence

$$
C_r(S,T;(U,W)::L)=C_r(S,T;L)-C_r(S\cup U,T\cup W;L).
$$

On an empty list return zero if $S\cap T\ne\varnothing$ or $|S|>r$. Otherwise return $\binom{|V\setminus(S\cup T)|}{r-|S|}$. This computes a table from the obstruction lists without trying candidate vertex sets. Where there are many obstructions this may cost more than direct search.

The base case chooses the free vertices. At a step the subtracted term counts exactly the choices that satisfy the new forbidden pattern and avoid the rest. Therefore each output is the number of feasible sets of that size, including $r=0$.

* **Dual existence.** At least one coefficient for the dual list is positive. This works at every level, including the intermediate range in the question.
* **Equality of thresholds.** Let $M=\kappa_g^+(G)$ and $w=\omega(G)$. Equality holds exactly when $M=0$ or the mutual coefficient at $k=M-1$, $r=w+1$ is positive. At level $M$ all feasible sets are cliques. At the preceding level a larger set exists exactly when one of size $w+1$ exists, since taking subsets preserves mutual visibility. Such a witness also works at every earlier level.

For example, take the cycle 0–1–2–3–4–0 with chord 0–2. At level one the dual counts by size from zero through five are $(0,1,1,1,0,0)$. This is an intermediate level with geodesic connectivities one and two.

## Reproduce

From the repository root, run `cd problems/f3-forest-edge-indifference` followed by `lake env lean -DwarningAsError=true ../fault-tolerant-visibility/Obstructions.lean` with the existing Lean 4.33.1 Mathlib environment. Theorems `Visibility.size_distribution`, `Visibility.dual_existence` and `Visibility.tight` start from graph walks, their lengths and interior vertices. In Lean, `peak` is the least level at which no nonedge can supply one more path, and `stable` means every feasible set has size at most the clique number. Every clique is feasible, so this is the stabilization condition of the paper. The code defines the obstruction families by finite sets and classical predicates. It is a proof of the formulas, with an executable implementation in Python.

Run `python3 verify.py` in this directory. It compares the two counting recurrences against direct packing maximization for every connected labeled graph on one to five vertices and every level through the maximum geodesic connectivity. It also tests the threshold criterion. The discussion of strongly regular graph families in §8 and the separate complexity questions are outside this result.
