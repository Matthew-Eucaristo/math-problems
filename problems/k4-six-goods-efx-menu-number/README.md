# Exact EFX Menu Number for Four Agents and Six Goods

Complete resolution of the first open question in **Problem 4 (Menus)** from Marcin Anholcer, Maciej Bartkowiak, Bartłomiej Bosek, and Jarosław Grytczuk, *First in, last out: fair drafts along a line and in the long run* ([arXiv:2612.02800](https://arxiv.org/abs/2612.02800), December 2026).

## Main Result

**Theorem.** For $K_4$ with $m = 6$ goods under positive-Borda valuations, no menu of two picking words suffices:
$$\mu_{K_4}(6) = 3.$$
Combining this lower bound with Proposition 5.1 of Anholcer–Bartkowiak–Bosek–Grytczuk ($\mu_{K_4}(6) \le 3$) determines $\mu_{K_4}(6)$ exactly.

## Proof Structure (6 Explicit Profiles)

1. **Identical valuations ($P_{\mathrm{id}}$):** Forces at least one word in any covering pair $\{W_1, W_2\}$ to equal `123443` or `123434` up to agent relabeling (5-line analytic proof).
2. **Dominance Lemma:** Every profile failing `123443` also fails `123434`, so without loss of generality $W_1 = \mathtt{123443}$, and $W_2$ must succeed on every profile that breaks `123443`.
3. **Profile $P_0$:** Breaks `123443` and analytically restricts $W_2$ to exactly 72 words out of $4^6 = 4096$: the first four turns form a permutation of $\{1, 2, 3, 4\}$ with fourth picker $z \in \{1, 2, 3\}$, and the last two turns are one of four tails $(z, y_B)$, $(z, z)$, $(z, 4)$, or $(4, z)$ (where $y_B$ is the second non-$4$ agent).
4. **Profiles $P_1, P_2, P_3, P_4$:** All four break `123443`; $P_1, P_2, P_3$ eliminate 69 of the 72 words, leaving only the three words ending in `333`, which are eliminated by $P_4$.

*(Note: the second question in Problem 4, whether $13 \in \sigma(C_5)$, remains open.)*

## Files

- `proof.tex`: Complete self-contained LaTeX proof.
- `verify.py`: Independent verifier checking all 4,096 words of length 6 against $P_{\mathrm{id}}, P_0, P_1, P_2, P_3, P_4$, verifying the Dominance Lemma and Proposition 5.1's 3-word upper bound.
- `test_verify.py`: Unit tests.

## Verification

```bash
python3 -W error verify.py
python3 -W error -m unittest
```
