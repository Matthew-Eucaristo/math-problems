# The full image of numerical semigroup symmetrization

[Delgado, Süer and Yeşil, §5](https://arxiv.org/pdf/2611.14268#page=9) ask whether the map is onto and how to recognize its image.

**No.** A symmetric numerical set containing 1 never occurs. There is also a finite membership test for **every** target. Let $f$ denote its Frobenius number. Check all $1\le F\le 2f$ and all subsets $A\subseteq\{0,\ldots,F-1\}$. Give each $A$ the tail of all integers strictly above $F$. Retain only almost symmetric semigroups and delete all pseudo-Frobenius gaps below $F$ in their membership words. The target occurs exactly when one of the resulting words equals the target word. In particular every non-semigroup target has only finitely many preimages.

For example, take $f=9$ with elements $0,3,5,7,8$ below the tail. This set is not closed since $3+3=6$ is missing. At $F=10$, start from $0,3,6,8,9$ with tail beginning at 11. The pseudo-Frobenius gaps are 5 and 10. Deleting just position 5 gives the target. No input with $F>18$ needs examination.

## Proof of the cutoff

Write $S$ for a possible source. A gap $i$ is pseudo-Frobenius if $i+s\in S$ for every positive $s\in S$. Write $r(i)$ for the number of positions in $[0,i)$ that survive deletion. Then $f=r(F)$, and each element $x<F$ of $S$ is sent to $r(x)$ by the shift formula of Theorem 4.2. Position $F$ survives as the final gap.

1. **Distance bound.** For each positive $x\in S$, we have $F-x\le f$. Map $1,\ldots,F-x$ to surviving positions below $F$. Keep surviving gaps where they are. Send every other $i$ to $i+x$. The latter images belong to $S$ by addition or by the defining property of pseudo-Frobenius gaps. They cannot equal $F$, and they cannot collide with any retained gap. This gives the injection.
2. **Large sources.** If $F>2f$, every positive element of $S$ exceeds $F/2$. A gap at or above any such element and below $F$ is pseudo-Frobenius, since addition of any positive element crosses $F$. Thus, in the compressed word, all surviving gaps other than the last precede all positive elements. If $y>0$ belongs to the symmetric target at or below $f$, its mirror $f-y$ must be a gap. Hence $f-y<y$. All sums of positive target elements exceed $f$. The target itself is a numerical semigroup.
3. **Replacement.** Every symmetric numerical semigroup is almost symmetric. Reflection pairs the gaps with the elements up to $f$, and the only pseudo-Frobenius number is $f$. It maps to itself. Consequently any witness above $2f$ can be replaced by the target at $F=f$.
4. **Missing targets.** If $0<x<F$ in $S$ had $r(x)=1$, every index from 1 to $x-1$ would be pseudo-Frobenius. By induction all numbers from $x$ on would belong to $S$. For a number $n>x$, add $x$ to the smaller $n-x$, using either the pseudo-Frobenius condition or closure. This contradicts the final gap. For every odd $f\ge3$, the set consisting of $0$ through $(f-1)/2$ and all integers above $f$ is symmetric and contains 1.

**Symmetry.finite_test** proves the bounded criterion over subsets of a finite range. **Symmetry.misses_one** and **Symmetry.obstruction** prove the general obstruction and the infinite family. The Lean input uses the paper's equality $2g=F+t$ and its membership-word formula. No separate formalization of the Young diagram picture is required.

~~~sh
(cd problems/f3-forest-edge-indifference && lake env lean -DwarningAsError=true ../almost-symmetric-symmetrization-image/Image.lean)
cd problems/almost-symmetric-symmetrization-image
python3 -B -W error verify.py
python3 -B -W error -m unittest -v test_verify.py
python3 -B image_test.py
~~~

The finite check visits 2,362 almost symmetric sources up to $F=26$ and classifies all 127 symmetric targets with odd $f\le13$. Exactly 27 are in the image. The earlier fibre results below have their own analytic arguments and finite checks. The Lean claims above concern the image criterion and non-surjectivity.

## Earlier fibre results

In `arXiv:2611.14268`, the symmetrization map $\Phi : \mathcal{AS} \to \mathcal{S}$ sends each proper almost symmetric numerical semigroup $S$ (of type $t$ and pseudo-Frobenius numbers $f_1 < \dots < f_t = \mathrm{F}(S)$) to the symmetric numerical set $S' = \Phi(S)$ obtained by deleting rows $R_{f_1}, \dots, R_{f_{t-1}}$ from the Young diagram $Y_S$. Section 5 asks whether $\Phi : \mathcal{AS} \to \mathcal{S}$ is surjective and asks to characterize its image.

We prove:

1. **Theorem 1 (Non-surjectivity & Universal Obstruction):** For every proper almost symmetric numerical semigroup $S \in \mathcal{AS}$, its symmetrization $S' = \Phi(S)$ satisfies $1 \notin S'$ (equivalently, $\min(S' \setminus \{0\}) \ge 2$ and $\mathrm{F}(S') - 1 \in S'$). In particular, $\Phi$ misses all $2^{(F'-3)/2}$ symmetric numerical sets containing $1$ at every odd Frobenius number $F' \ge 3$, so $\Phi : \mathcal{AS} \to \mathcal{S}$ is **not surjective**.
2. **Theorem 2 (Complete Classification of $\mathrm{im}(\Phi)$ with $2 \in S'$):** A proper symmetric numerical set $S' \in \mathcal{S}$ with $2 \in S'$ belongs to $\mathrm{im}(\Phi)$ **if and only if** $S'$ is the hyperelliptic symmetric numerical semigroup
   $$S' = \langle 2, F' + 2 \rangle = \{0, 2, 4, \dots, F' - 1, F' + 1, \rightarrow\}.$$
   Consequently, for every odd $F' \ge 5$, $\Phi$ misses at least $\frac{3}{4} \cdot 2^{(F'-1)/2} - 1$ of the $2^{(F'-1)/2}$ symmetric numerical sets with Frobenius number $F'$; in particular, $S'_* = \{0, 2, 3, 6, 8, \rightarrow\}$ is the smallest counterexample with $1 \notin S'$.
3. **Fibres in Theorem 2**
   - $\Phi^{-1}(\{0, 2, \rightarrow\}) = \{\{0, m, m+1, \rightarrow\} : m \ge 2\}$ (all ordinary numerical semigroups).
   - $\Phi^{-1}(\{0, 2, 4, \rightarrow\}) = \{\langle 2, 5 \rangle\} \cup \{\{0, m, m+2, m+3, \rightarrow\} : m \ge 3\}$.
   - For every odd $F' \ge 5$, $\Phi^{-1}(\langle 2, F' + 2 \rangle) = \{\langle 2, F' + 2 \rangle\}$ is a singleton.

### Proof and computation

- **Analytic proofs** of Theorems 1–2 are completely self-contained in [`proof.tex`](proof.tex).
- **Computational verification** in [`verify.py`](verify.py) and [`test_verify.py`](test_verify.py) exhaustively generates all $789$ almost symmetric numerical semigroups with Frobenius number $F \le 21$, computes $\Phi(S)$ for each, and verifies:
  1. $1 \notin \Phi(S)$ for every $S$,
  2. whenever $2 \in \Phi(S)$, $\Phi(S) = \langle 2, F' + 2 \rangle$ and $S$ belongs to the exact fiber classification of Theorem 2, and
  3. the exact counts $|\mathcal{AS}_F|$ for $F \le 15$ match Table 1 of `arXiv:2611.14268`.

### Running the earlier checks

```bash
python3 -W error verify.py
python3 -W error -m unittest -v test_verify.py
```
