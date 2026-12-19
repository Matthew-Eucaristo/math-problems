# An explicit mesh-pattern series and a rank bijection

[Galehenbek et al., arXiv:2612.02532v2, §6](https://arxiv.org/pdf/2612.02532v2) ask for explicit bivariate series and occurrence-preserving bijections on 132-avoiders. Here is a nonrecursive multisum valid for every length-two mesh pattern, and a uniform bijection using the distribution equalities proved in that paper. Neither supplies short algebraic forms or a new proof of those equalities.

## 1. A series using only integer thresholds

Use positions numbered from zero. Let $C_n$ consist of the tuples $0\le c_j\le j$ with $c_j\ge c_k$ whenever $c_k\le j<k$. For $i<j$ write $B(i,j)=[c_j\le i]$, and for $i>j$ put $B(i,j)=1-B(j,i)$. For $i<j$ and $h$ distinct from both define

$$
s_{ijh}=([i<h]+[j<h], B(i,h)+B(j,h)).
$$

Let $b=1$ for pattern 12, $b=0$ for 21 and let $M$ be the shaded subset of the nine cells. The ordinary bivariate series is

$$
\sum_{n\ge0} x^n\sum_{c\in C_n}
\prod_{0\le i<j<n}
\left(1+(q-1)[B(i,j)=b]\prod_{h\notin\{i,j\}}(1-[s_{ijh}\in M])\right),
$$

where $h$ runs over the remaining positions. This expression has no recursively defined series and uses only comparisons of bounded integers. The sum may still have Catalan size.

Indeed, in a 132-avoider the earlier entries below entry $j$ form a suffix of the prefix before $j$. Otherwise some earlier small value, an intervening larger value above entry $j$, and entry $j$ make 132. The first index of that suffix (or $j$ if empty) is $c_j$. Transitivity gives nesting. Conversely the comparison table of a nested tuple is a strict total order. On $i<j<k$, two ascents imply an ascent by nesting, and two descents imply a descent since $c_k>j$. This excludes both possible directed triangles, hence all failures of transitivity. The suffix property excludes 132. Ranking the positions in this order gives the unique corresponding permutation. The cell formula counts selected positions left of $h$ and values below its value. Each outer factor is therefore $q$ exactly for an occurrence.

## 2. Matching equal scores

Enumerate $C_n$ lexicographically. For a host, compute its score $t$ under the first pattern and its zero-based rank within that score. Return the code at the same rank among hosts scoring $t$ under the second pattern. Equidistribution makes the lookup total. The reverse lookup uses the same score and rank, proving both inverse laws. This is an explicit algorithm that works even when the distribution identity was obtained by generating functions. It can require exhaustive enumeration and uses the paper's equidistribution premise.

## Scope

Question 3, the classification on other avoidance classes, remains open here. Run `lean -DwarningAsError=true Mesh.lean` and `python3 verify.py` (Python 3.10+). In Lean 4.37.1 a host is the upper triangular comparison table with the two transitivity conditions and 132 exclusion. The inverse theorems prove the code equivalence. Given any complete duplicate-free code list, `complete` and `coefficient` verify coverage, uniqueness and individual coefficient extraction. `occurrence_bijection` proves the bijection for any two patterns under equal fiber sizes. Ranking a total order as a permutation and interpreting the product as a generating function are written arguments. The Python check independently compares codes to ordinary permutations, verifies the occupied cells and checks transport for all 1024 patterns through length six. No novelty or peer review is asserted.
