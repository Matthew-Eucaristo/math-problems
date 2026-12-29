# A universal multiplication table can use fewer than n² symbols

**Q337.** The answer to [Kaygorodov, Khudoyberdiyev and Yusupov, Question 6](https://arxiv.org/pdf/2612.38449v1#page=34) is **no**. Over the complex numbers,

$$U(n)\le n^2-\max(1,\lfloor n/8\rfloor)\qquad(n\ge6).$$

Here the binary operation on the host symbols is fixed once for each dimension. Its scalar multipliers may depend on the input algebra. In [Q326](../strict-magma/README.md) even those multipliers were fixed at one, at the expense of more symbols. We do not determine the exact minimum, or settle the paper's separate Conjecture 6 on three symbols in dimension two.

## Allocate one slot per required output

Write $e_i e_j=\sum_\ell c_{ij}^\ell e_\ell$ for any bilinear product in a basis to be chosen. Give each index $i$ a block of $r_i$ symbols. Use $r_i=n-1$ for the first $k$ indices and $n$ otherwise. There are $N=n^2-k$ symbols. Send $e_i$ to the sum of the corresponding $r_i$ host basis elements. This is injective by disjoint supports.

There are $r_i r_j$ ordered slots in the block product $(i,j)$. Each slot can produce any **one** host basis element with any scalar. To realize the image of $e_i e_j$ we need one slot per host symbol with coefficient $c_{ij}^\ell$ in block $\ell$. We can skip entire output blocks where the coefficient is known to vanish.

* Two full inputs have $n^2$ slots, enough for every target.
* One shortened input gives $n^2-n$ slots. Skipping one full block leaves $N-n$ targets.
* Two shortened inputs give $(n-1)^2$ slots. Skipping two distinct full blocks leaves $N-2n$ targets.

Thus it suffices to guarantee these zero coefficients **at positions independent of the algebra**. Match slots and remaining targets in lexicographic order. Send every unused slot to the first symbol with scalar zero. This defines the same binary operation for all inputs, even when some additional coefficients happen to vanish.

## Saving k symbols for n at least 8k

Take any independent $e_1,\ldots,e_k$ and write $S$ for their span. Let $T$ run over the $2k$ labelled operators of left and right multiplication by these vectors, in that order. Repeated operators retain separate labels. Choose a functional $\alpha$ taking value 1 at $e_1$ and 0 at the other displayed vectors. The space

$$H=\ker\alpha\cap\bigcap_T\ker(\alpha T)$$

has dimension at least $n-2k-1$. Since $\dim(H\cap S)\le k-1$, we can take $P\subset H$ of dimension $n-3k$ disjoint from $S$. Extend $S$ to a complement $W$ of $P$ of dimension $3k$, choosing the extra basis vectors in $\ker\alpha$ by subtracting multiples of $e_1$.

For each label $T$ choose a functional $\beta_T$ annihilating $W+TW$. The space of choices has dimension at least $n-6k\ge2k$, so these $2k$ functionals can be chosen successively independent. They vanish on $W$ and therefore remain independent on $P$. Take a basis of $P$ dual to an extension of the ordered list of their restrictions. In the concatenated basis the first coordinate is $\alpha$ and coordinates $3k+1,\ldots,5k$ are exactly the $\beta_T$.

For a shortened input use its left or right operator according to position. When the other input lies in $W$, the output is zero at $\beta_T$. When the other input lies in $P$, the output is zero at $\alpha$. In this latter case the skipped block has size $n-1$ instead of $n$, which still works since $N-(n-1)\le n^2-n$. For two shortened inputs both are in $W$, so the left and right labels give distinct full blocks to skip. This proves the bound with $k=\lfloor n/8\rfloor$ for $n\ge8$.

## Saving one symbol already in dimension six

Use only one shortened input $e_1$ and choose it so $e_1^2\in\mathbb C e_1$. Such a nonzero vector exists. If no nonzero square vanishes, consider the $n$ homogeneous equations $x^2=t x$ in projective $n$-space. There are no solutions at infinity $t=0$, hence the intersection is finite since any positive-dimensional projective variety meets a hyperplane. Bézout gives $2^n$ solutions with multiplicities. The zero solution in the chart $t=1$ has Jacobian $-I$, so another solution exists. If a nonzero vector squares to zero, take that vector immediately.

Left and right multiplication by $e_1$ induce maps $L,R$ on the quotient by this line, of dimension $m=n-1\ge5$. Take a nonzero left eigenfunctional $a$ of $L$. Take a left eigenfunctional $b$ of $R$ independent of $a$ if possible. Otherwise $a$ is a left eigenfunctional of $R$ and we choose $b$ lifting an eigenvector of the dual action of $R$ modulo $\mathbb C a$. In either case $bR\in\mathrm{span}(a,b)$.

Take $u,v$ dual to $a,b$, so $(a(u),b(u))=(1,0)$ and $(a(v),b(v))=(0,1)$. Choose a nonzero $c$ annihilating $u,v,Lu,Ru$. Choose $d$ independent of $c$ annihilating $u,v,Rv$, possible since the latter annihilator has dimension at least two. Extend $a,b,c,d$ to a dual basis by adding functionals vanishing on $u,v$. The corresponding quotient basis begins with $u,v$. Lift it to the original space after $e_1$. The quotient coordinates $a,b,c,d$ are now full blocks 2 through 5.

For $L$, skip $c$ in column $u$ and $a$ in every other column. For $R$, skip $c$ in column $u$, $d$ in column $v$, and $b$ in every other column. In the remaining product $e_1^2$ skip blocks 2 and 3. All these decisions are independent of the input law. This proves $U(n)\le n^2-1$ for every $n\ge6$.

## Check the routing

Run `python3 -IB verify.py` with SymPy 1.14. [The checker](verify.py) expands actual host products on the images of basis vectors in both constructions. It uses distinct coefficients at every unconstrained coordinate to detect skipped or repeated symbols and tests the large construction on independently generated dense laws after exact changes of basis. This checks the routing and sample coordinates. The existence arguments for arbitrary laws are written proofs.
