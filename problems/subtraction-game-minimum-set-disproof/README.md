# Disproof of the Minimum Subtraction-Set Conjecture and Exact Characterization

This note refutes **Conjecture 4.2** of Takuto Maki, *Extremal elements of the family of subtraction sets with common $\mathcal P$-positions in subtraction games* ([arXiv:2612.03786](https://arxiv.org/pdf/2612.03786)). The example following Theorem 4.3 also shows why the conclusions of Theorem 4.3 and Corollaries 4.5 and 4.6 fail without the conjecture. Their conditional proofs remain intact.

[Minimum.lean](Minimum.lean) defines losing positions by well-founded recursion. It proves that the minimum in the one-pile example is exactly $\{2,3\}$, then uses $3-2=1$ to refute the proposed necessity. Run `lean -DwarningAsError=true Minimum.lean` with Lean 4.37.1. The general characterization and infinite family are proved in the written note.

## Main Results

Let $\mathcal{X} = (\mathbb{N}_0)^n$, let $W \subseteq \mathcal{X}$ with $\vec{0} \in W$, let $M := (W - W)^c \subseteq \mathcal{X} \setminus \{\vec{0}\}$ be the maximum element of $\mathscr{S}(W)$ when $\mathscr{S}(W) \ne \emptyset$, and define the set of **essential moves**
$$E(W) := \bigl\{ m \in M : \exists\, x \in W^c \text{ such that } (x - W) \cap M = \{m\} \bigr\}.$$

1. **Exact Characterization (Theorem 1).** Suppose $\mathscr{S}(W) \ne \emptyset$. Then $\mathscr{S}(W)$ has a minimum element if and only if $E(W) \in \mathscr{S}(W)$ (equivalently, $W + E(W) = W^c$, or $\mathcal{P}(E(W)) = W$), in which case $\min \mathscr{S}(W) = E(W)$. Moreover, $E(W) = \bigcap \mathscr{S}(W)$ always.
2. **Disproof of Conjecture 4.2 via the Paper's Own Example (Theorem 2).** For $n = 1$ and $W = 5\mathbb{N}_0 + \{0, 1\}$ (the unnumbered example following Theorem 4.3, where the paper concluded conditionally that $\mathscr{S}(W)$ has no minimum element):
   - $M = 5\mathbb{N}_0 + \{2, 3\}$,
   - $E(W) = \{2, 3\}$ (witnessed at $x = 2$ and $x = 4$) satisfies $W + \{2, 3\} = W^c$, so $\min \mathscr{S}(W) = \{2, 3\}$ **exists**,
   - yet $(E(W) - M) \cap W = \{0, 1\} \ne \{0\}$, $W \setminus \{0\}$ is **not reflexive**, and $(W \setminus \{0\})^* = \{2, 4\} \notin \mathscr{S}(W)$.
3. **Infinite Counterexample Family (Theorem 3).** For every integer $k \ge 1$, the set $W_k = (3k + 2)\mathbb{N}_0 + \{0, 1, \dots, k\}$ has $\min \mathscr{S}(W_k) = \{k + 1, 2k + 1\}$, while $(E(W_k) - M_k) \cap W_k = \{0, 1, \dots, k\}$ has size $k + 1 \to \infty$ and $W_k \setminus \{0\}$ is never reflexive.

## Why Maki's Condition Is Strictly Stronger

Maki's sufficient condition $(S - M) \cap W = \{\vec{0}\}$ holds iff every $s \in S$ is uniquely witnessed as essential **at the position $x = s$ itself** (i.e., $(s - W) \cap M = \{s\}$). In reality, a move $s \in S$ can be forced at **any** shifted position $x = s + w \in W^c$ with $w \in W$: for $W = 5\mathbb{N}_0 + \{0, 1\}$, move $3$ is not uniquely forced at $x = 3$ (since $3 - 2 = 1 \in W$), but move $3$ IS uniquely forced at $x = 4 = 3 + 1$ (since $4 \notin M$).

## Files

- `proof.tex`: Complete self-contained LaTeX proof.
- `verify.py`: Independent verifier checking Theorems 1–3 on $W_k$ ($k = 1, \dots, 12$), including direct Sprague–Grundy / $\mathcal{P}$-position computation, non-reflexivity, and full subset-lattice checks on truncated games.
- `test_verify.py`: Unit tests.

## Verification

```bash
python3 -W error verify.py
python3 -W error -m unittest
```
