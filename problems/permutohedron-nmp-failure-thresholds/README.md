# Failure Thresholds for the Normalized Matching Property on the Permutohedron Face Lattice (`arXiv:2611.34537`)

This repository addresses **Open Question 2** (*The normalized property*) of *Hall's condition between adjacent levels of the face lattice of the permutohedron* ([arXiv:2611.34537](https://arxiv.org/abs/2611.34537), November 2026).

## Main Results

Let $L_j$ denote the $j$-th level of the face lattice $\mathrm{OP}_n$ of the $(n-1)$-dimensional permutohedron (ordered set partitions of $[n]$ into $j$ nonempty blocks), so $|L_j| = j! S(n, j)$. The normalized matching property (NMP) between $L_j$ and $L_{j+1}$ (below the mode, $|L_j| \le |L_{j+1}|$) requires $|N^+(A)| / |L_{j+1}| \ge |A| / |L_j|$ for every $A \subseteq L_j$.

1. **Universal Failure for Every Fixed $j \ge 2$ (Theorem 1):**
   For every integer $j \ge 2$ and every integer
   $$n \ge N_0(j) := \left\lceil \frac{j \ln(4j)}{j \ln(1 + 1/j) - \ln 2} \right\rceil \qquad \left(\sim \frac{j \ln j}{1 - \ln 2}\right),$$
   the normalized matching property between levels $j$ and $j + 1$ of $\mathrm{OP}_n$ **fails**, witnessed by a single balanced ordered set partition $\pi_{\mathrm{bal}} \in L_j$ whose up-degree satisfies $d^+(\pi_{\mathrm{bal}}) \cdot |L_j| < |L_{j+1}|$.

2. **Exact Failure Thresholds for $j = 2, 3, 4$ (Theorem 2):**
   Combining Theorem 1 with exact integer verification on $n < N_0(j)$ proves that NMP fails for:
   - $j = 2$: **every** $n \ge 12$ (singleton balanced witness);
   - $j = 3$: **every** $n \ge 20$ (balanced orbit $\{7, 7, 6\}$ at $n = 20$, singleton balanced witness for all $n \ge 21$);
   - $j = 4$: **every** $n \ge 28$ (singleton balanced witness).
   This proves analytically that the empirical failure thresholds reported in `arXiv:2611.34537` ($n \ge 12$ up to $45$, $n \ge 20$ up to $36$, $n \ge 28$ up to $30$) persist for **all** larger $n$.

3. **Boundary Levels (Proposition 1):**
   NMP holds for all $n \ge 2$ at $j = 1$ ($|L_1| = 1$) and at $j = n - 1$ (biregular with $d^+ = 2$, $d^- = n - 1$).

## Open Scope

Whether NMP holds for all $j$ in a neighbourhood of the mode $j \approx n / (2 \ln 2)$ remains open.

## Files

- `proof.tex` — Complete self-contained analytic proof of Theorems 1–2 and Proposition 1.
- `verify.py` — Independent exact integer verifier for Theorem 1 ($j = 2, \dots, 40$), Theorem 2 ($j = 2, 3, 4$ for all $n \le N_0(j)$, including the exact balanced-orbit witness at $(n, j) = (20, 3)$), and Proposition 1.
- `test_verify.py` — Unit tests (`python3 -W error -m unittest`).

## Usage

```bash
python3 -W error verify.py
python3 -W error -m unittest -v
```
