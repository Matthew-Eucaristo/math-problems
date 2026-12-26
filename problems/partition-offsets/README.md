# When the partition graphs stabilize

[Fedor B. Lyudogovskiy, *Degree Maximizers near a Staircase in the Partition Graph*, arXiv:2612.35794v1, Conjecture 6.1, p. 6](https://arxiv.org/pdf/2612.35794v1#page=6).

**Both isomorphisms and both edge counts hold.** Fix $h\ge0$. The graphs $H(k^2+h)$ stabilize at $k=h+2$ and the graphs $H(k(k+1)+h)$ at $k=h+1$. The respective numbers of edges lost on entering these ranges are

$$
2h^2+h+1\quad(h\ge0),\qquad 4h^2-2h+2\quad(h\ge1).
$$

The stable graph has a simple description. Each profile gives one copy of the graph on ordered quadruples of partitions of a fixed total size, with a move of one cell anywhere in the quadruple. There are no edges between different copies. At the last exceptional level there are two additional types of move, described below.

## Labels

Write $T_a=a(a+1)/2$. In the paper's equation (2) the vertices are pairs of Ferrers diagrams $(U,V)$ of total size $q$ maximizing the sum of their numbers of distinct row lengths. An edge means a single cell moves, equivalently total symmetric difference two.

Take $e=1$ for the square family and $e=0$ for the product family. Thus $q=k(k+1-e)+h$, with $k\ge1$ and $k\ge h+e$. By Corollary 3.2 and Lemma 3.1 of the paper, the allowed profiles and the surplus over their two staircases are

$$
a=k+i,\qquad b=k+j,\qquad i+j=-e,\qquad r=q-T_a-T_b=h+ij\ge0.
$$

Here $a,b$ are the distinct-size counts of $U,V$. For every such pair of integer offsets,

$$
a-r=k-h-e+(i+1)(i+e),\qquad b-r=k-h-e+(j+1)(j+e).
$$

The products on the right are nonnegative for integers. Thus both sides are at least $r$, strictly larger in the stable range. The same labels work at every admissible $k$. At each profile use the ordered quadruple $(P,Q,R,S)$ of partitions of total weight $r$ from the paper's staircase coordinates, the first pair for $U$ and the second for $V$.

## One profile

Consider one component of staircase side $s$. On the diagonal with row plus column $s+1+\ell$, for $\ell\ge1$, there are $n=s+\ell$ slots. By the decomposition in the proof of Lemma 4.2 in the paper, the added cells occupy the first $x=P_\ell$ and last $y=Q_\ell$ slots. Indeed the row indices with $P'_u\ge\ell$ are precisely $1,\ldots,P_\ell$. Missing parts are zero. Always $x+y\le r\le s<n$. The unoccupied slots are one nonempty interval.

For a second vertex write its lengths as $z,w$. If the two gap intervals intersect or touch without an intervening slot, the symmetric difference on this diagonal has size $|x-z|+|y-w|$. Otherwise one prefix overlaps the other suffix, and the difference is the sum of the two gap lengths. Each length is at least $\ell$. A move with such an overlap therefore requires $\ell=1$ and both gaps of length one. Each vertex has used the full surplus $r=s$ here, leaving the other component unchanged. Conversely these two gaps give an edge.

Without overlaps the total distance is the sum of the four partition distances. An overlap can only shorten that distance, and in the overlap case just described the four-part distance is at least four. In particular every edge of the four-part graph persists (a shortening below two would identify two distinct labels under the bijection). The extra edges occur among the $s+1$ possible single-gap positions. All pairs are adjacent in the actual graph, while only consecutive positions are adjacent in the four-part graph. This contributes

$$
M(s)=\binom{s+1}{2}-s=s(s-1)/2
$$

extra edges for each component with side equal to $r$. The contributions are disjoint, including when $r=0$, which gives no edges.

## Different profiles

Suppose $(a,b)$ and $(c,d)$ are adjacent profiles, oriented so $a>c$. Then $d>b$. Denote the second surplus by $r'$. The first component shrinks by at least

$$
T_a-(T_c+r')\ge c+1-r'\ge1.
$$

A move forces equality throughout. In particular $a=c+1$, $r'=c$, and all of $r'$ is in the first component. Applying the same argument to the growing component gives $d=b+1$ and $r=b$, all of it in the second component of the starting vertex.

Thus $U$ starts as the staircase of side $a$ and the final second component is the staircase of side $b+1$. Delete a corner of each to specify the two smaller diagrams. Every choice works, since deleting a corner of a staircase of side $a$ leaves $a-1$ distinct sizes. In the smaller staircase coordinates it leaves a single gap on diagonal one. Different choices give different edges. There are exactly $a(b+1)$ of them. In the stable range the required equalities $r=b$ and $r'=c$ are impossible.

This proves the two isomorphisms by keeping the offsets and quadruple fixed.

## Counting all exceptions at the boundary

At $k=h+e$, saturation $a=r$ requires $i=-1$ or $i=-e$, and the analogous condition holds for $b$. For a crossing as oriented above, saturation of $b$ and $c$ requires $i=0$ or $i=1-e$. Conversely these indices give the indicated crossing whenever the profiles exist.

| Family | Saturated sides, with multiplicity | Starting profiles of crossings | Extra edges |
| --- | --- | --- | --- |
| Square, $k=h+1$ | $h,h$ | $(h+1,h)$ | $2M(h)+(h+1)^2$ |
| Product, $k=h\ge1$ | $h,h,h-1,h-1$ | $(h,h),(h+1,h-1)$ | $2M(h)+2M(h-1)+2h(h+1)$ |

In the square case the two saturated sides belong to the two central profiles. In the product case both sides of the central profile and one side of each neighboring profile qualify. The displayed counts simplify to the claimed quadratics, including the initial square $h=0$ and product $h=1$.

## Checks and scope

[Stability.lean](Stability.lean) proves the classification of same-profile edges from the diagonal distance formula. [Profiles.lean](Profiles.lean) proves the saturation and crossing constraints and evaluates the two sums. [Isomorphism.lean](Isomorphism.lean) gives the bijection and its inverse and proves adjacency preservation in both directions in the label model. The Ferrers-to-label correspondence uses the paper's results. The interpretation of the diagonal distance, the corner bijection for cross edges and the counting of exceptional pairs are written proofs. Lean does not count the original Ferrers edges directly.

With Lean 4.37.1 and Python 3.10 or later, run here:

```sh
mkdir -p .lake
export LEAN_PATH="$PWD/.lake"
lean -DwarningAsError=true -o .lake/Stability.olean Stability.lean
lean -DwarningAsError=true -o .lake/Profiles.olean Profiles.lean
lean -DwarningAsError=true Isomorphism.lean
python3 verify.py
```

[verify.py](verify.py) computes edges by deleting cells from reconstructed diagrams and grouping by common predecessor. It compares all labelled edges at the boundary and the next two levels with the independent four-part graph for $h\le9$, and enumerates all partition pairs directly at the tested levels with $q\le23$. For example, at $h=9$ the square count falls from 150,208 to 150,036 and the product count from 122,800 to 122,492.
