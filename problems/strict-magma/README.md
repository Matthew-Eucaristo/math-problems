# Embedding and degeneration give opposite answers

**Q326 and Q327.** We address [Question 7](https://arxiv.org/pdf/2612.38449v1#page=34) and [Question 10](https://arxiv.org/pdf/2612.38449v1#page=37) of Kaygorodov, Khudoyberdiyev and Yusupov. As in the paper, a complex algebra has a bilinear product with no required identities. A finite magma is a finite set with a binary operation. Its complex algebra has basis $f_s$ and product $f_s f_t=f_{st}$, with no scalar factors or zero products on that basis.

The answer to the embedding question is **yes**, even with one fixed host per dimension. The answer to the degeneration question is **no**, already in dimension two. In particular the implication suggested in the discussion after Conjecture 10 fails. Passing to a subalgebra and taking an orbit limit in fixed dimension are different operations.

## Q326 · A single multiplication table for each dimension

Let $[n]=\{1,\ldots,n\}$ and $T=\{*\}\sqcup[n]^3$. Use the set

$$S=\{o\}\sqcup (T\times[n]),\qquad |S|=1+n+n^4.$$

Make $o$ absorbing. The only products with output other than $o$ are

$$(t,i)\cdot ((i,j,k),j)=(t,k) \qquad (t\in T,\ i,j,k\in[n]).$$

The second input names its own triple, so no two instructions conflict. This defines one magma independently of every structure constant. Set $g_s=f_s-f_o$ for $s\ne o$ and $g_o=0$. Then $g_s g_t=g_{st}$ and the nonzero $g_s$ are independent.

For an arbitrary product $(xy)_k=\sum_{i,j} c_{ijk}x_i y_j$, let $a_*=1$ and $a_{(i,j,k)}=c_{ijk}$. Define

$$\phi(x)=\sum_{t\in T,\,i\in[n]} a_t x_i g_{(t,i)}.$$

The star coordinates recover $x$. For every output coordinate $(t,k)$ the product has coefficient $\sum_{i,j}a_t x_i c_{ijk} y_j=a_t(xy)_k$. Thus $\phi(x)\phi(y)=\phi(xy)$, as required. For instance, the coordinates tagged $*$ hold the original input and the triple tags store scaled copies. The multiplication table only has to route those copies to their prescribed outputs. No minimal size is claimed.

## Q327 · An obstruction in the same dimension

On $\mathbb C^n$ for $n\ge2$ take $xy=f(x)Dy$ with $f(x)=\sum_i x_i$ and $D=\operatorname{diag}(1,2,\ldots,n)$. The coordinate basis is multiplicative in the paper's weaker sense, allowing arbitrary scalars.

There is no strict basis. Left multiplication by any strict basis element would be a nonzero multiple of $D$, since its products with all basis vectors must be basis vectors. Being invertible, it would permute that finite basis. A finite-order matrix cannot have eigenvalues in ratio 2.

Moreover the stabilizer of this law in $GL_n(\mathbb C)$ is trivial. If $g$ preserves the product then $f(x)gD=f(gx)Dg$. Taking $x$ with $f(x)=1$ gives $gDg^{-1}=cD$ where $c=f(gx)$. Taking traces forces $c=1$. Now $g$ is diagonal by the simple spectrum of $D$ and $f\circ g=f$ forces every diagonal entry to be 1.

For completeness, the orbit of an algebraic group action is locally closed and has dimension equal to the dimension of the group minus that of its stabilizer. Here the orbit has dimension $n^2$, the maximum possible. Every orbit in the boundary of another has strictly smaller dimension than the latter. Indeed the orbit is open in its irreducible closure (the acting group $GL_n$ is irreducible), leaving a proper closed subset of smaller dimension. Thus this algebra cannot lie in the boundary of any orbit. A strict basis is impossible also on its own orbit, and there are only finitely many labelled magma tables in this dimension. The closure of their union of orbits cannot contain our example.

## Reproduction

Run `python3 -IB verify.py`. [The checker](verify.py) multiplies in the actual strict basis, including the absorbing coordinate, for integer and Gaussian integer examples in dimensions one through four. It also enumerates all 16 binary tables on two elements and compares invertible basis left actions with the spectral obstruction. The existence and orbit arguments above apply in arbitrary dimension. No formal certification is asserted.
