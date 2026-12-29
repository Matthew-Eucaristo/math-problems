# Averaging over vertex orders preserves real roots

**Q373 · proposed proof of [Mira-Albanés, Conjecture 6.6](https://arxiv.org/pdf/2612.29742v1#page=24).** Place the vertices of a finite simple graph in a uniformly random order. Write $B_{uv}=1$ if there is an edge and $u$ comes before $v$, $-1$ if the edge goes the other way and zero otherwise. Put
$$
 F_G(z)=\mathbb E\,\det(\operatorname{diag}(z_v)+iB),\qquad f_G(x)=F_G(x,\ldots,x).
$$
Then $f_G(x)=\overline A(G;x,-1)$ in the paper. **All its roots are real.** More generally $F_G$ is real stable, meaning that it has real coefficients and cannot vanish when every $z_v$ has positive imaginary part. The proof also works with any fixed real edge weights multiplying the signs.

A mean of real-rooted polynomials can have nonreal roots. For example averaging $(x+1)^2$ and $(x-1)^2$ gives $x^2+1$. Here there is extra structure. Give each vertex an independent random number and order the vertices by their numbers. Finite sets of numbers allow ties, but turn the problem into choosing one index in each block of a **single** Hermitian matrix.

The finite selection step is an instance of [Leake and Ravichandran, Theorem 2.12](https://arxiv.org/pdf/1609.04195v2#page=9) on strongly Rayleigh choices of principal submatrices. The generating polynomial for the retained indices is a product of averages of the variables in each block. We give the derivative argument explicitly, including the limit and a vertex deletion consequence.

## 1. Choose one index in each block

For $m\ge1$ replace vertex $v$ by $m$ positions $(v,a)$ with $1\le a\le m$. Let $W$ be the real symmetric matrix of edge weights with zero diagonal, using ones on edges in the original problem. Form
$$
 H_{(u,a),(v,b)}=iW_{uv}\operatorname{sgn}(b-a)
$$
with sign zero for a tie. This matrix is Hermitian. Choose a number $a_v$ uniformly and independently in each block. The principal submatrix on the chosen positions is exactly the desired signed matrix multiplied by $i$, with edges between tied vertices set to zero.

Let $Z$ have $z_v$ in all $m$ diagonal positions of block $v$, and let $P=\det(Z+H)$. Its coefficients are real by expansion in principal minors. If every $z_v$ has positive imaginary part then for every nonzero vector $u$ the imaginary part of $u^*(Z+H)u$ is strictly positive. Thus $Z+H$ is invertible and $P$ is stable.

If $n$ is the number of vertices, the expected determinant after selection equals
$$
 F_m(z)=\frac{1}{(m!)^n}
           \left(\prod_v\partial_{z_v}^{\,m-1}\right)P(z).
$$
Indeed, with separate diagonal variables, a derivative in one of them deletes its row and column. Differentiating $m-1$ times in a shared variable sums over all ways of leaving one index in that block. Each possible survivor occurs $(m-1)!$ times, so dividing by $m!$ makes it uniform.

The derivatives preserve stability. To see it here, process the blocks one at a time. At every stage the result, with the indicated normalization, is a mean of determinants with one surviving index in each processed block. For the next variable the leading coefficient of degree $m$ is that same construction with its entire block removed. It is nonzero when the other variables are in the upper half-plane, by induction on the number of processed blocks, applied also to the smaller matrices. So the one-variable polynomial has full degree $m$ and all roots on or below the real axis. By Gauss–Lucas the successive derivatives down to degree one also have all roots on or below the real axis. This proves stability of $F_m$.

## 2. Remove ties

The probability of a tie is at most $\binom n2/m$. Conditional on no ties, each order is equally likely. Even on ties there are only finitely many possible signed matrices of size $n$ for this fixed graph. Hence $F_m\to F_G$ coefficient by coefficient.

For completeness, fix real vectors $a,b$ with all $b_v>0$. Each $F_m(a+tb)$ has real coefficients and no zero with $\operatorname{Im}t>0$, so all of its zeros are real. Its leading coefficient $\prod b_v$ is fixed and nonzero. The limit also has only real roots by continuity of the roots in fixed degree. In particular $F_G(a+ib)\ne0$. Taking all variables equal proves the conjecture. The empty graph on zero vertices gives the constant one.

## 3. Deleting any vertex interlaces the roots

Let $g=f_{G-v}$ and $f=f_G$. The relative order on the other vertices is uniform. Adding $t$ to just the diagonal variable of $v$, with the others equal to $x$, therefore gives $f(x)+tg(x)$. When $\operatorname{Im}x>0$, stability excludes a zero with $\operatorname{Im}t>0$. Thus $g(x)/f(x)$ has nonpositive imaginary part there, by taking the reciprocal of $f(x)/g(x)$.

After cancellation the poles of this rational function are real. They must be simple with positive residues. Indeed, near a pole of order two or more the leading term takes imaginary parts of both signs on an upper semicircle, and a negative simple residue gives positive imaginary part directly above the pole. The function tends to zero at infinity. As a sum of positive multiples of $1/(x-r)$ it decreases strictly from positive to negative infinity between consecutive poles. This gives one zero in each interval. Restoring the common factors gives weak interlacing.

## Example and checks

On the four-cycle the desired polynomial is $x^4-4x^2+4/3$ as in the source. With two numbers available, ties give $x^4-2x^2+1/4$. With three, the polynomial is $x^4-(8/3)x^2+4/9$. In each case the two positive values of $x^2$ give the four roots by taking both signs.

Run `python3 -IB verify.py`. For every labelled simple graph on one to four vertices, it builds the large determinant by its principal minors, differentiates the polynomial in blocks and compares **every coefficient** with a direct average over two and three numbers. All 150 comparisons use rational arithmetic. A separate enumeration over the actual orders checks all 1,099 labelled graphs on one to five vertices by a quadratic discriminant. The paper reports finite real-root checks through seven vertices. Our finite tests illustrate the reduction. The proof above covers all orders.
