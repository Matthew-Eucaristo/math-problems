# Removing one dimension can destroy every multiplicative basis

**Q334.** Proposed answer to Kaygorodov, Khudoyberdiyev and Yusupov, [Question 8 and Conjecture 8](https://arxiv.org/pdf/2612.38449v1#page=35). We work over $\mathbb C$ with no associativity assumption. Basis products may be zero or scalar multiples of basis vectors. An annihilating summand can always be cancelled. An idempotent line cannot. The smallest possible total dimension of a counterexample is four, with a three-dimensional bad summand.

## A four-element table

Take basis $g_0,g_1,g_2,s$, with indices modulo three. Set

$$g_i g_j=g_{i+j},\qquad s g_i=g_{1-i},\qquad g_i s=g_{-i},\qquad s^2=g_1.$$

The average $e=(g_0+g_1+g_2)/3$ is idempotent and multiplying it by any basis vector on either side returns $e$. The kernel $A$ of the sum of coordinates is an ideal annihilating $e$, since the coordinate sum is multiplicative. Thus this strict table is the direct sum $A\oplus\mathbb Ce$.

Let $\omega$ be a primitive cube root of unity. Map $g_j-e$ to $(\omega^j,\omega^{-j})$. This identifies their span $W$ with $\mathbb C^2$ under pointwise multiplication. Put $z=s-e$. Then

$$z(u,v)=(\omega v,\omega^2u),\quad (u,v)z=(v,u),\quad z^2=(\omega,\omega^2).$$

We have $A^2=W$. Consequently any multiplicative basis of $A$ contains two lines giving a multiplicative basis of $W$, and a third line represented by $b=z+(x,y)$.

## Why no third line works

Write $P=(1,0)$, $Q=(0,1)$, $I=(1,1)$ and $H=(1,-1)$. The possible line pairs in $W$ are $P,Q$ or $I$ together with one of $P,Q,H$. Indeed, invertible basis lines are closed under powers, so their slopes belong to a finite subgroup of order at most two, and the only noninvertible lines are the axes.

* For $P,Q$, the products $Pb=(x,1)$ and $Qb=(1,y)$ force $x=y=0$. But then $b^2$ lies on neither axis.
* For $I,P$, the products $Pb=(x,1)$ and $bP=(x,\omega^2)$ force both $x=1$ and $x=\omega^2$. For $I,Q$, use $Qb=(1,y)$ and $bQ=(\omega,y)$.
* For $I,H$, write $s'=(x+y)/2$, $t=(x-y)/2$. Right multiplication by $b$ has columns $(1+s',t)$ and $(t,-1+s')$ in this basis. Each must have a zero entry, so $t=0$. Left multiplication by $b$ now has both off-diagonal entries nonzero, since $\omega\ne\omega^2$. Its diagonal entries are $s'-1/2$ and $s'+1/2$, which cannot both vanish.

This excludes all complex choices of the third line.

## Minimality and the two kinds of one-dimensional summand

If $D$ annihilates the direct sum $A\oplus D$, all nonzero basis products are in $A$. Keep the basis vectors hit by those products. They span $A^2$ and are independent. Extend them to a basis of $A$ using projections of other basis vectors. Products of projections equal the original products, hence the resulting basis is multiplicative. This extends Proposition 48 without a condition on $A^2$.

It remains to exclude $\dim A\le2$ for $D=\mathbb Ce$, $e^2=e$. Dimension one is automatic. In dimension two normalize each basis vector with nonzero $e$-coordinate to $s_i=x_i+e$ and call the rest pure. The pure vectors lie in $A$. The $s_i$ multiply among themselves with scalar 1 by their $e$-coordinate. Any product involving a pure vector is zero or on a pure basis line. These facts persist under projection to $A$.

With one mixed vector the two pure vectors suffice. With two mixed vectors, either $x_1,x_2$ already give a basis or their projections span a single line. In the latter case take either nonzero projection and the pure vector. The projections together span $A$, and the product rules just proved verify closure on lines.

With three mixed vectors write $e=\sum\alpha_i s_i$. The coefficients sum to 1 and give the only linear relation among the $x_i$ up to scale. If any coefficient vanishes, the projected lines consist of exactly two independent directions (possibly also a zero vector), and are closed under products up to zero. Otherwise multiplication by any $s_i$ fixes $e$ on both sides, forcing every row and column of the three-element table to be a permutation: a missing output would have zero coefficient in $e$. Thus $e$ is the uniform average, since the permutations of the rows act transitively and preserve its coefficients.

Every Latin square on three symbols has the form $i*j=\alpha i+\beta j+\gamma\bmod 3$ with $\alpha,\beta\in\{1,-1\}$. Each row is affine and two rows of different slopes would agree somewhere, so the slope is common and the intercepts form a permutation. The two nonconstant Fourier vectors $\sum_i\omega^{ri}s_i$, $r=1,2$, now give a basis of $A$: their coefficients sum to zero, and on multiplying two such vectors the sum over one index is either zero or gives three times a scalar times a single nonconstant Fourier vector. Indeed substitute $j=\beta^{-1}(k-\alpha i-\gamma)$ in the coefficient of $s_k$. This finishes the lower bound. Any nontrivial splitting in total dimension at most three has a one-dimensional summand, necessarily of one of the two types above.

## Independent check

Run `python3 -IB verify.py` with SymPy 1.14. [The checker](verify.py) works directly in the three-element group table extended by $s$, verifies the Fourier coordinates, and tests all four families of candidate lines by polynomial elimination over the rationals with $\omega^2+\omega+1=0$. It also checks all twelve Latin tables of order three.
