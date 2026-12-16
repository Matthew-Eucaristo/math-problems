# Negative Resolution of Diametral Fiedler Extrema for Weighted Spinal Trees

Complete negative resolution of **Question `q:weights`** from Santiago Pineda Montoya, Edisson Gallego González, Jaiberth Porras Barrera, and Johan Heriberto Rúa Muñoz, *When the branches fit inside the diameter: extremal entries of Fiedler vectors on trees* ([arXiv:2612.02764](https://arxiv.org/abs/2612.02764), December 2026).

## Question

Does Theorem A (every global maximum $x$ and global minimum $y$ of every Fiedler vector of a spinal tree $T$ satisfy $\mathrm{dist}_T(x, y) = \mathrm{diam}(T)$) hold for spinal trees with arbitrary positive edge weights, or at least for weights that are constant along each pendant path?

## Main Results

The answer is **no** in both settings — even when every spine edge has weight $1$, every pendant path has length $1$ (so weights are trivially constant along each pendant path), and $\lambda_2(L_w)$ is simple with unique extrema:

1. **Theorem 1 (Arbitrarily small distance-to-diameter ratio $\mathrm{dist}_T(x, y) / \mathrm{diam}(T) = 1/k \to 0$).** For every integer $k \ge 2$, let $T_k = S(k, k, 1, 1)$ be the caterpillar of diameter $2k$ obtained from the spine $v_0 - v_1 - \dots - v_{2k}$ (unit weights $1$) by attaching two pendant edges $(v_k, a_1)$ and $(v_k, a_2)$ of weight $w > 0$ at the midpoint $v_k$. Whenever
   $$0 < w < \frac{2 - 2\cos\bigl(\frac{\pi}{2k + 1}\bigr)}{2k + 2},$$
   the algebraic connectivity $\lambda_2(L_w) = w$ is **simple**, the unique Fiedler vector (up to scaling) is $u_* = e_{a_1} - e_{a_2}$, and its unique global maximum $a_1$ and unique global minimum $a_2$ satisfy $\mathrm{dist}_{T_k}(a_1, a_2) = 2$ (and edge-weight distance $2w$) while $\mathrm{diam}(T_k) = 2k$.
2. **Theorem 2 (Sharp threshold on a 6-vertex spider with a single pendant edge).** On the 6-vertex spinal tree $S(2, 2, 1)$ with unit spine weights and a single pendant edge $(v_2, a)$ of weight $w > 0$, Theorem A fails with simple $\lambda_2(L_w)$ for every $0 < w < \frac{3 - \sqrt{5}}{2}$ (with $\mathrm{dist}_T(a, v_0) = \mathrm{dist}_T(a, v_4) = 3 < 4 = \mathrm{diam}(T)$) and holds for every $w > \frac{3 - \sqrt{5}}{2}$.
3. **Remark (Contrast with Question `q:metric`).** In both counterexamples, the effective resistance distance $R_w(u, v) = \sum_{e \in P_{uv}} 1/w_e$ makes the light pendant edges electrically long, so $(a_1, a_2)$ (resp. $(a, v_0)$) *does* realize the resistance diameter — explaining why Question `q:weights` fails for combinatorial/weight distance while the metric-tree question (`q:metric`) remains genuinely distinct.

## Files

- `proof.tex`: Complete self-contained LaTeX proof.
- `verify.py`: Independent verifier checking Theorems 1 and 2 numerically across $k = 2, \dots, 30$ and around the exact threshold $w_* = (3 - \sqrt{5})/2$.
- `test_verify.py`: Unit tests.

## Verification

```bash
python3 -W error verify.py
python3 -W error -m unittest
```
