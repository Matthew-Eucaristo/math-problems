# Comparing lattice counts by replacing linear equations with quadratics

[Clarke, Conjecture 8.5](https://arxiv.org/pdf/2610.17988v1#page=38), compares two polynomials attached to a lattice polytope and a symmetry of order two. **Both proposed inequalities hold.** The key is to change the degrees of some equations used to cut down the Ehrhart ring. The difference in each coefficient then counts twice the dimension of an actual space of vectors.

## Statement

Let $P$ be an $n$-dimensional lattice polytope with involution $\sigma$ as in the paper. In the homogenized representation including height, let $p,q$ be the dimensions of the $+1,-1$ eigenspaces, so $p+q=n+1$. The ordinary and fixed-point counts have generating functions
$$
\sum_{k\ge0}|kP\cap\mathbb Z^{n+1}|t^k=\frac{h^*(t)}{(1-t)^{p+q}},
\qquad
\sum_{k\ge0}|(kP)^\sigma\cap\mathbb Z^{n+1}|t^k=\frac{H(t)}{(1-t^2)^p}.
$$
The counts use the layer at height $k$. Both numerators have nonnegative integer coefficients, by ordinary Ehrhart theory and [Lemma 8.1](https://arxiv.org/pdf/2610.17988v1#page=35). We prove, coefficient by coefficient,
$$
\begin{aligned}
(1+t)^{p-q}h^*(t)&\ \ge H(t) &&(p\ge q),\\
h^*(t)&\ \ge (1+t)^{q-p}H(t) &&(p<q).
\end{aligned}
$$

The equivariant numerator $\varphi_P$ has values $h^*$ at the identity and $T=(1+t)^{q-p}H$ at $\sigma$. Saying a character is effective means it comes from a genuine representation. For an involution this amounts to the dimension dominating the absolute trace. The inequalities above say $(1+t)^{\max(0,p-q)}\varphi_P$ is effective. This includes cases where $\varphi_P$ by itself need not even be polynomial.

## How many quadratics are needed?

Work over the complex numbers. Write $S$ for the graded semigroup ring of the lattice points in the cone over $P$, with multiplication adding lattice points and grading by height. Its degree $k$ has a basis indexed by the lattice points counted above. Therefore the trace on that piece equals the fixed-point count. By Hochster's theorem $S$ is Cohen–Macaulay of dimension $p+q$, as recalled on [page 5](https://arxiv.org/pdf/2610.17988v1#page=5).

Let $X=\operatorname{Proj} S$. In degree one write $W_+,W_-$ for the invariant and anti-invariant spaces. Put
$$Z_+=V(W_-),\qquad Z_-=V(W_+).$$
Thus $Z_-$ consists of the points where all invariant linear equations vanish. [Clarke's Lemma 7.3](https://arxiv.org/pdf/2610.17988v1#page=30) gives three crucial facts. These loci are disjoint, $\dim Z_+=p-1$, and $\dim Z_-\le p-1$. More precisely the latter dimension is the largest fixed-section dimension of a $\sigma$-odd face, with the empty locus allowed.

Let $s=1+\dim Z_-$, setting $s=0$ for the empty locus. We prove the following stronger statement. For any integer
$$\max(0,s-q)\le b\le p,$$
there is a homogeneous system of parameters consisting of

- $p-b$ invariant linear forms,
- $q$ anti-invariant linear forms,
- $b$ invariant quadratic forms.

The quadratic system can be taken to be the span of squares of linear eigenvectors. At each point of $X$ some linear eigenvector is nonzero, since $Z_+$ and $Z_-$ are disjoint. Its square is an invariant quadratic nonzero there.

Choose the indicated forms independently in the corresponding vector spaces. Let $M$ be the dimension of this affine parameter space. Consider the incidence of a point of $X$ where every chosen form vanishes and a tuple of choices. On each stratum the vanishing of each available form imposes one nonzero linear equation on its own parameter block. Thus the equations counted in the last column are independent for a fixed point.

| Point lies in | Stratum dimension | Equations on choices |
| --- | ---: | ---: |
| Outside both loci | at most $p+q-1$ | $p+q$ |
| $Z_+$ | $p-1$ | $p-b+b=p$ |
| $Z_-$ if nonempty | $s-1$ | $q+b$ |

In all three cases the incidence has dimension at most $M-1$. Its projection cannot fill parameter space. A tuple outside it has no common projective zero. By the graded Nullstellensatz this gives a finite-dimensional quotient, hence a system of parameters. This argument uses only two degrees, so the freedom to take quadratics costs exactly one extra degree for each replaced invariant linear form.

The lower limit on $b$ is necessary for a system of this prescribed form. On $Z_-$ only $q+b$ equations can contribute. If $q+b<s$ then a projective component of dimension $s-1$ still has a common zero, by the dimension bound for cutting by positive-degree forms. Thus the number of replacements is sharp for these systems. Other ways of proving effectiveness may need fewer factors.

## Compute the two characters

The chosen parameters form a regular sequence since $S$ is Cohen–Macaulay. Passing to the quotient by a regular eigenvector of degree $j$ and eigenvalue $\epsilon$ multiplies the trace series by $1-\epsilon t^j$. This follows from the exact sequence for multiplication by that vector. At the identity each eigenvalue is one. The quotient consequently has dimension and trace series
$$
\begin{aligned}
A_b(t)&=(1-t)^{p+q-b}(1-t^2)^b\frac{h^*(t)}{(1-t)^{p+q}}=(1+t)^b h^*(t),\\
B_b(t)&=(1-t)^{p-b}(1+t)^q(1-t^2)^b\frac{H(t)}{(1-t^2)^p}=(1+t)^{b+q-p}H(t).
\end{aligned}
$$
The sign eigenspace has Hilbert series $(A_b-B_b)/2$, with nonnegative integral coefficients. Since $s\le p$, we may set $b=\max(0,p-q)$. The two asserted inequalities follow.

This also answers the question in [Remark 8.9](https://arxiv.org/pdf/2610.17988v1#page=39) for involutions. Suppose $\varphi_P$ is polynomial. At $t=1$ its trace is nonnegative and at most its dimension. Write the integral character there as $u$ trivial plus $v$ sign. Then $u\ge v\ge0$. It is the permutation character of $u-v$ singleton orbits and $v$ two-point orbits.

## A calculation by hand

Reflect the unit square across the vertical midline, as in [Example 2.3](https://arxiv.org/pdf/2610.17988v1#page=7). Its ordinary numerator is $1+t$, while its trace numerator is $(1+t^2)/(1+t)$. Here $p=2,q=1$. Take the square ring $\mathbb C[A,B,C,D]/(AD-BC)$ with $A,B$ interchanged and $C,D$ interchanged. The relation expresses the equality of the two diagonal sums of vertices. These vertex monomials generate because every point of a dilated square is a sum of unit-square vertices.

Use $A+B$, $C-D$ and $A^2+B^2+C^2+D^2$. After substitution the relations are $AC=0$ and $A^2+C^2=0$. A quotient basis is $1,A,C,A^2$. Only $A$ changes sign. We read off $1+2t+t^2$ and $1+t^2$ for the two series, with difference $2t$.

Run `python3 -IB verify.py` to [test both inequalities](verify.py) on 5,792 choices of invariant boxes and actions up to dimension eight, and `python3 -IB independent.py` for a [separate rational row reduction](independent.py) on the reflected square. The argument for arbitrary polytopes is a written proof using the cited results, without proof-assistant verification.
