# Reading all neighbor degrees from a weighted spectrum

A vertex of degree four may see neighbor degrees $2,2,3,5$. Counting triples of these degrees across the graph loses track of which four values came together. Can the spectra of the complete truncation put them back together?

**Yes, for every degree.** This answers the [degree-four question of Meng, Bian and Lin, Section 8](https://arxiv.org/pdf/2612.41696v1#page=29). Their Theorem 3 and Corollary 5.3 recover profiles up to degree three. We use the full family of spectra. The argument gives the multiset of profiles within each degree class, including the multiplicity of every profile.

## The data

Take a finite simple graph $G$ without isolated vertices. Replace each vertex by a clique with one position for each incident edge. Join the two positions of each original edge. In this truncation every position has the degree of its original vertex. Give each edge between degrees $b,c$ a common weight $x_{bc}=x_{cb}$, including the edges within the cliques.

For every positive choice of the weights the eigenvalues of the resulting adjacency matrix $A$ are known. They determine $\det(I-A)$ and $\operatorname{tr}(A^2)$ as polynomials, since equality on a positive open set is a polynomial identity. We can therefore specialize some weights to zero.

Fix a target degree $a$. Let $n_a$ count its vertices and $e_{ab}$ count edges of type $ab$ in $G$, once per edge. For $b\ne a$ the coefficient of $x_{ab}^2$ in the second trace is $2e_{ab}$. For $x_{aa}^2$ it is $2e_{aa}+a(a-1)n_a$. Adding $\sum_{b\ne a} e_{ab}$ to this last coefficient gives $a^2 n_a$. In particular we know $n_a$ and $M=\sum_{b\ne a} e_{ab}$.

## Separate the cliques at one degree

Give edges of type $aa$ weight $2s$. For $b\ne a$ set
$$x_{ab}=1+s(1-X_b),$$
and set every weight not involving $a$ to zero.

In $I-A$ the block outside the target cliques is now the identity matrix. Eliminate it by row operations. Each position at an $a$-vertex facing degree $b\ne a$ has a private outside position, so its new diagonal entry is
$$1-x_{ab}^2=2s(X_b-1)-s^2(1-X_b)^2.$$
Divide each of these $M$ rows by $2s$ and let $s$ tend to zero. The other rows become identity rows, including the positions facing degree $a$. Expanding along them removes their columns too.

The remaining matrix splits into one block per target vertex $v$. If its neighbors of degree different from $a$ have degrees $b_1,\ldots,b_j$, the block is
$$\operatorname{diag}(X_{b_1},\ldots,X_{b_j})-\mathbf 1\mathbf 1^\top.$$
Its determinant is $\prod_i X_{b_i}$ times $1-\sum_i X_{b_i}^{-1}$ by the rank-one determinant identity. An empty block contributes one.

Let $m_b(v)$ be the number of neighbors of degree $b$ at $v$. Taking the coefficient left by these row divisions gives the identity
$$\frac{[s^M]\det(I-A)}{2^M\prod_{b\ne a}X_b^{e_{ab}}}
=\prod_{\deg v=a}\left(1-\sum_{b\ne a}m_b(v) X_b^{-1}\right).$$
All lower coefficients vanish. The left side is known.

## Read off the profiles

In the variables $X_b^{-1}$ every nonconstant factor is linear with constant term one. Unique factorization gives the vectors of multiplicities, including repetitions. Complete each vector by $m_a(v)=a-\sum_{b\ne a}m_b(v)$. If there are fewer than $n_a$ factors, the remaining vertices have all neighbors of degree $a$.

There is also a one-variable decoding. List the other degrees as $b_0,\ldots,b_{p-1}$. Set $B=a+1$ and $X_{b_i}=C/B^i$. Multiplying the right side by $C^{n_a}$ gives a monic polynomial with roots
$$c_v=\sum_{i=0}^{p-1}m_{b_i}(v)B^i.$$
The base-$B$ digits give the counts with no carries. Roots at zero account for exactly the missing constant factors.

For example, with $a=4$ and other degrees $2,3,5$, the profile $2,2,3,5$ gives $2+5+25=32$. The profile $2,3,4,4$ gives $1+5=6$. Its two missing neighbors must have degree four.

This also recovers the count of every degree-labelled star. Choose a profile for the center, then use a binomial coefficient to select the requested number of leaves of each degree. For a one-edge star use the joint degree counts directly.

## Reproduce

Run `python3 -IB verify.py` for [integer interpolation on actual truncation matrices](verify.py). It recovers the profile codes from determinant values, including a regular graph where every code is zero. Run `python3 -IB independent.py` for [a separate check](independent.py) of the row limit and the decoding on small graphs. The recoverability proof is an exact polynomial argument and does not assume that factoring noisy spectral measurements is stable.
