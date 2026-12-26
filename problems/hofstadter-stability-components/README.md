# The only free coordinates are the never-read ones

Marco Mantovanelli asks if every unpinned bipartite component of the finite graph is isolated in [*General Initial Words and Positive Perturbations of Hofstadter Recursions*, §10, PDF p. 40](https://arxiv.org/pdf/2612.25513v1#page=40).

**Answer for the canonical (3,6) graph of Theorem 4.1.** Yes. Consequently, with the last six entries fixed, every positive prefix giving the same infinite tail is obtained by changing only the 12M−3 coordinates of Theorem 4.3. The proof uses the six residue classes and a monotonicity argument.

## Setup

Use [equations (2.4)–(2.8), p. 6](https://arxiv.org/pdf/2612.25513v1#page=6). The balanced seed has length 2M, starts in 0 and ends in 1. Write H = 24M+5 and s = 4M+1, so the tail begins at 6s. For the two integer cores F and G put

```text
Xᵢ = 6(i − F(i))       Yᵢ = 6(i − G(i)).
```

These sequences are unbounded and have steps zero or six, by the increment and endpoint formulas for the cores. Let e and z be the second and third bits of the even word U₂, which begins in 0. Substitution gives

```text
Xₛ = 12M       Xₛ₊₁ = 12M + 6e       Xₛ₊₂ = 12M + 6(e+z)
Yₛ₋₁ = 12M     Yₛ   = 12M + 6(1−e).
```

Let d be any integer solution of the edge equations, extended by zero beyond H and at 0. For each tail index n the two outer parents have opposite d-values by [Theorem 4.1, p. 13](https://arxiv.org/pdf/2612.25513v1#page=13). Inserting (2.7) into n−Q(n−3) and n−Q(n−6) gives all edges below. Here m ≥ s.

| n | First endpoint | Second endpoint |
| --- | --- | --- |
| 6m | Xₘ−3 | Yₘ₋₁+5 |
| 6m+1 | Yₘ₊₁−2 | Xₘ₊₁−4 |
| 6m+2 | Xₘ₊₁−3 | Yₘ+1 |
| 6m+3 | Yₘ+2 | Xₘ |
| 6m+4 | Xₘ₊₂−7 | Yₘ₊₁+1 |
| 6m+5 | Yₘ₊₁−2 | Xₘ₊₁ |

**Observation.** On an arithmetic ray a, a+6, a+12, … let f be a nondecreasing self-map and D a finitely supported integer function with D(f(x)) = −D(x). Then D vanishes. Each forward orbit is monotone from the first step. It either tends to infinity or reaches a fixed point. In both cases it encounters a zero, which propagates back.

## Even endpoints

Rows 1 and 5 give d(Xᵢ−4) = d(Xᵢ) for i ≥ s+1, hence d(x−4) = d(x) on the whole ray x ≥ Xₛ₊₁ of multiples of six. For each multiple x ≥ Xₛ take the first i ≥ s with Xᵢ = x. Row 3 gives

```text
d(x) = −d(Yᵢ+2) = −d(Yᵢ+6).
```

The last equality applies because Yᵢ+6 ≥ 12M+6 ≥ Xₛ₊₁. The map x ↦ Yᵢ+6 is a nondecreasing self-map of the ray beginning at Xₛ. The observation gives d(x) = 0 on this ray. Rows 1, 3 and 5 now vanish at both endpoints.

## Odd endpoints

Rows 0 and 2, aligned at the same Xᵢ₊₁−3, give d(Yᵢ+5) = d(Yᵢ+1) for i ≥ s. For each multiple y ≥ Yₛ of six, take the first t ≥ s+2 with Xₜ = y+12. Such a t exists since Xₛ₊₂ ≤ 12M+12 ≤ Yₛ+12. Row 4 gives

```text
d(y+5) = d(Xₜ−7) = −d(Yₜ₋₁+1) = −d(Yₜ₋₁+5).
```

Apply the observation with D(y) = d(y+5) and f(y) = Yₜ₋₁. This kills rows 2 and 4 and all of row 0 except possibly m = s. If e = 1 then Yₛ₋₁ = Yₛ, so this edge's second endpoint already vanishes. If e = 0 then Xₛ = Xₛ₊₁, so its first endpoint vanishes by row 2.

Every endpoint is therefore forced to zero. Any unpinned bipartite component with an edge would support a nonzero solution by assigning +1 and −1 on its two sides and zero elsewhere. This contradiction proves the result. The [never-read set on p. 14](https://arxiv.org/pdf/2612.25513v1#page=14) supplies exactly the remaining freedoms.

## Verification

Run `lean -DwarningAsError=true Monotone.lean` with Lean 4.37.1 to verify the observation after indexing the ray by natural numbers. The six substitutions and endpoint identifications are proved above. Run `python3 -I -B verify.py` to reconstruct the original finite graph directly from the recurrence for every admissible seed of length at most 16, test bipartiteness and check the free-coordinate count.
