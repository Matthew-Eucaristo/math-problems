# The flexibility ideal is radical

[Yvan Grinspan, arXiv:2612.29105v1, Question 4.10, p. 11](https://arxiv.org/pdf/2612.29105v1#page=11) asks whether the flexibility ideal in Definition 4.9 is radical for an arbitrary spanning tree.

**Yes.** Let $k$ be any infinite field, including the reals. For any $m$ by $m+1$ scalar matrix $C=(c_{ij})$, form the matrix

$$
M_{ij}=c_{ij}(x_j-y_i)
$$

in the polynomial ring on $2m+1$ independent variables. The ideal of its maximal minors is radical. Equivalently, if some positive power of a polynomial belongs to the ideal, the polynomial already belongs to it.

In [Definition 4.4](https://arxiv.org/pdf/2612.29105v1#page=7) take $m=n-2$. The $n-1$ tree edges index the columns, with slopes $x_j$. The other $(2n-3)-(n-1)=m$ edges index the rows, with slopes $y_i$. The cycle orientations give the constants $c_{ij}\in\{0,1,-1\}$. The result allows every choice of these constants, so we need no rigidity or genericity assumption on the graph. This is ordinary ideal radicality. The argument does not identify a real vanishing ideal from its real point set.

## Separate the variables by rows

Put $s=m+1$. Adjoin a first row $(p,q)$ of arbitrary constants to the matrix

$$
\begin{pmatrix}
-\operatorname{diag}(y)C & -C \\
\operatorname{diag}(x) & I_s
\end{pmatrix}.
$$

Each of the other $2s-1$ rows is affine in a variable used by no other row. Eliminating the last $s$ columns with the identity block gives a square matrix whose first row is $(p_j-q_jx_j)_j$ and whose other rows form $M$. Expanding along that first row gives

$$
\sum_{j=0}^{s-1}(-1)^j(p_j-q_jx_j)\det M_{\widehat{j}}.
$$

Taking $q=0$ and $p$ a coordinate vector gives each minor up to sign. Thus the completed determinants generate **exactly** the flexibility ideal. This also covers $m=0$, with empty minor equal to one.

## Why the completion ideal is radical

Allow constant rows as well. Prove two assertions together by induction on the number of variable rows. The first row can be arbitrary as above, or fixed to a single constant vector. With no variable rows the ideal is zero or the unit ideal.

Write a variable row as $Ta+b$, and write $D(p,a)$ for the determinant with first row $p$ and the chosen row set to $a$. The generators have the form $TA_p+B_p$ with $A_p=D(p,a)$ and $B_p=D(p,b)$. Every specialization $T=c$ in the ground field gives a radical ideal by induction.

For a fixed first row put $J=0$. For a free first row put $J=(D(a,b))$. This second ideal is radical by the fixed-row assertion for one fewer variable. It lies in the completion ideal since $D(a,a)=0$. In either case

$$
A_pB_q-A_qB_p\in J.
$$

For free rows this follows from the determinant identity
$D(p,a)D(q,b)-D(q,a)D(p,b)=D(p,q)D(a,b)$, proved in Lean by Cramer's rule without any invertibility hypothesis. For a fixed row the difference vanishes.

### The polynomial step

Let $R$ be the polynomial coefficient ring and $I=(TA_p+B_p)_p$ in $R[T]$. The preceding conditions imply that $I$ is radical.

1. Choose $c\in k$ such that $T-c$ belongs to no minimal prime of $I$. There are finitely many such primes by Noetherianity. Each prime excludes at most one choice since a nonzero difference of scalars is a unit. Consequently, if $(T-c)Q\in\sqrt I$ then $Q\in\sqrt I$.
2. Given $F\in\sqrt I$, specialize at $c$. By radicality of the specialized ideal we can lift $F(c)$ to a linear combination $L$ of the generators with coefficients in $R$. Then $F-L=(T-c)Q$, with $Q\in\sqrt I$. If $F$ has positive degree, either $Q=0$ or its degree drops, so induction applies.
3. If $F$ is constant, $Q$ is constant and belongs to $(A_p)_p$ by comparing coefficients of $T$. For each prime $P$ over $J$, either all $A_p$ vanish modulo $P$, or some $A_p$ survives. In the first case $Q\in P$. In the second, evaluate $T$ at $-B_p/A_p$ in the fraction field of $R/P$. The cross differences show that all generators vanish there. Since $Q\in\sqrt I$ is constant we again get $Q\in P$. Intersecting these primes gives $Q\in J$, by radicality of $J$. Hence $Q\in I$ and $F\in I$.

Lean introduces a fresh polynomial variable $T$ and substitutes back the original variable at the end. This retraction has the same effect as separating off one row variable.

## Related result

An alternative proof uses [Conca, De Negri and Gorla, Theorem 2.2, p. 4](https://arxiv.org/pdf/1608.08944#page=4). Homogenize each row of the rectangular block matrix with its own new variable. The theorem gives a radical generic initial ideal for the maximal minors of the resulting row-graded matrix, hence the ideal itself is radical. Invert the homogenizing variables and divide each row by its corresponding unit. The resulting quotient is a Laurent polynomial extension of the affine quotient after changing variables, so the latter is reduced. The elementary proof above and its formalization do not assume that theorem. We make no priority claim.

## Verification

- `Slope.question_4_10` proves radicality for every coefficient matrix over an infinite field. `Slope.presentation` and `Slope.cofactor` prove the ideal equality and its expansion.
- `Slope.rows` is the simultaneous induction. `Slope.exchange` is the determinant identity. `Slope.pencil` proves the polynomial step.

Run from the repository root with the shared Mathlib project available.

```sh
(cd problems/f3-forest-edge-indifference && lake env sh -eu -c '
  build=$(mktemp -d)
  export LEAN_PATH="$LEAN_PATH:$build"
  cd ../slope-flexibility
  for file in Pencil Border Rows Flexibility; do
    lean -DwarningAsError=true -o "$build/$file.olean" "$file.lean"
  done
')
python3 problems/slope-flexibility/verify.py
```

The independent integer test builds fundamental cycles for all 103 spanning trees of five graphs, including the triangular prism. It compares a permutation expansion of each minor against fraction-free elimination on the larger matrix. All 6,876 cofactor checks pass. The gcd of the evaluated minors also agrees across trees in all 60 trials. These examples check signs and indexing. The proof for arbitrary size is the Lean theorem.
