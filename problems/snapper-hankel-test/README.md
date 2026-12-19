# A Hankel matrix test for magic positivity

[Feihu Liu, Xin-Bei Liu, Xue Yan and Chen Zhang, Problem 1.2](https://arxiv.org/pdf/2612.20745#page=3) asks for a necessary and sufficient condition on the Snapper polynomial. There is a test using only ranks, weights, the actual degree and a single positive semidefiniteness check. It works for signed weights. It also applies to the Boolean case of Ehrhart polynomials in Problem 1.1.

## Test

Index the supported flats of rank at least two by $i$. Write $r(J)$ for the rank of their union over $J$, and $w_i$ for their weights from (1). Enumerate the tuples $k$ with $0\le k_i\le r(\{i\})$ and $\sum_{i\in J}k_i<r(J)$ for each nonempty subset $J$ of the positive support of $k$. The singleton condition already implies the stated bound. Compute

$$
S(q)=\sum_k\prod_i\frac{\prod_{j=0}^{k_i-1}(w_i q+j)}{k_i!}.
$$

This is exactly the paper's formula (2) for $\chi_{M,P}$. Let $d=\deg S$, after cancellations. For $0\le m\le 2d$ put $b_m=2^{m+2}-1$ and

$$
s_m=\left(\frac{b_m}{b_m+1}\right)^d S(1/b_m).
$$

Then $S$ is magic positive **if and only if** the Hankel matrix $(s_{i+j})_{0\le i,j\le d}$ is positive semidefinite. This gives a test at $2d+1$ positive rational arguments, without computing any coefficients in the magic basis. Use exact arithmetic since the nodes can be close. Checking just the sample signs does not work.

## Proof

For an arbitrary real polynomial $p$ of degree $d$, set $C_p(z)=(1-z)^d p(z/(1-z))$. Expanding the ordinary coefficients shows this is a polynomial of degree at most $d$. Write $a_k$ for its coefficient of $z^k$, allowing trailing zeros. Put $u_i=2^{-(i+1)}$. The matrix for $p$ has entries

$$
s_{i+j}=C_p(u_i u_j)=\sum_{k=0}^d u_i^k a_k u_j^k.
$$

It is $V\,\mathrm{diag}(a)\,V^T$ where $V_{ik}=u_i^k$. The distinct nodes make $V$ invertible. Congruence by $V$ and its inverse now gives the equivalence, even for singular matrices or constant polynomials. For example, $p(q)=1+q/2$ gives positive values at every sample but $a_1=-1/2$. The matrix has negative determinant.

The result answers the unrestricted necessary-and-sufficient question. It does not purport to classify the possible capacities and demands alone, nor does it improve the running time of direct coefficient conversion.

## Verification

**Magic.criterion** covers every real polynomial. **Magic.snapper_iff** starts from the finite rank and weight expression in Theorem 2.1 of the paper, with the dragon Hall–Rado inequalities encoded in **tuples**. The paper supplies the identification of this polynomial with the geometric Euler characteristic. No matroid property is needed once the input is given in this form.

~~~sh
(cd problems/f3-forest-edge-indifference && lake env lean -DwarningAsError=true ../snapper-hankel-test/Hankel.lean)
python3 problems/snapper-hankel-test/verify.py
~~~

The independent rational check uses Boolean union ranks and 341 choices of input, including zero and negative weights. Some are synthetic rank and weight tests. It compares coefficient expansion with exact elimination on the Hankel matrix, handling zero pivots explicitly. There are 183 passing and 158 failing matrices.
