# How large is the locus of multiplicative tables?

Kaygorodov, Khudoyberdiyev and Yusupov ask about finite-dimensional complex bilinear algebras. No associativity is assumed. In a multiplicative basis, every product of basis elements lies on a basis line or is zero.

* **Q328.** Proposed proof of [Conjecture 3](https://arxiv.org/pdf/2612.38449v1#page=30). We attain all three dimension bounds and show the general locus is nonclosed.
* **Q329.** Proposed counterexample to [Conjecture 9](https://arxiv.org/pdf/2612.38449v1#page=37) in every dimension at least three. This settles the yes/no conjecture. The larger classification problem in Question 9 remains open here.
* **Q330.** A consequence for [Question 2](https://arxiv.org/pdf/2612.38449v1#page=29) gives $N_q(n)=n+1$ for $n\ge2$. We leave $N_{qm}$ unresolved and mark the question partial.

## A tangent calculation in three families

The closure dimensions are $2n^2-n$ in general, $(3n^2-n)/2$ for commutative laws, and $3n(n-1)/2$ for anticommutative laws. The first two statements are for $n\ge2$, the last for $n\ge3$.

For each of finitely many choices of output basis line per product, vary the scalars and the basis. The number of scalar parameters $p$ is respectively $n^2$, $n(n+1)/2$, or $n(n-1)/2$. Independent rescaling of the basis lines can be absorbed into the scalars. Thus the upper bound is $p+n(n-1)$, as in Proposition 37. It suffices to exhibit a differential of that rank. Work modulo scalar variations, so at each product discard the prescribed output coordinate. For an infinitesimal basis change $X$, the variation at the law $\mu$ is
$$
X\mu(x,y)-\mu(Xx,y)-\mu(x,Xy).
$$

In the general and commutative cases take $e_i^2=e_i$ and mixed products zero, with any prescribed lines for the latter. At the squares, the off-diagonal coordinates of this variation are precisely those of $Xe_i$. Thus all $n(n-1)$ directions survive independently.

For the alternating case use indices in $\mathbb Z/n$ and prescribe $[e_i,e_j]=\lambda_{ij}e_{i+j}$ with skew coefficients. Take $\lambda_{0j}=j$ using the positive representatives $1,\ldots,n-1$, and $\lambda_{1,-1}=1$, with all other independent entries zero. Split the off-diagonal directions by shifts $s\ne0$. A direction $Xe_i=x_i e_{i+s}$ contributes only to output $i+j+s$, so shifts cannot cancel. Vanishing in that coordinate says

$$\lambda_{ij}x_{i+j}=x_i\lambda_{i+s,j}+x_j\lambda_{i,j+s}.$$

With $i=0$ and $j\ne0$ this determines every $x_j$ from $x_0$ because the numbers $\lambda_{0j}$, including $\lambda_{00}=0$, are distinct. If $s\notin\{1,-1\}$ all $x_j$ with $j\ne0$ vanish. The pair $(1,-1)$ forces $x_0=0$. For $s=1$ we have $x_1=0$ and $x_{-1}=x_0/(n-1)$. That pair now gives $x_0=-x_0/(n-1)$. For $s=-1$ we have $x_{-1}=0$ and $x_1=-x_0$, giving $x_0=-(n-1)x_0$. Thus the kernel is zero in each shift. This attains the claimed dimensions, including the whole alternating space at $n=3$. The general bound is strictly below $n^3$ for $n\ge2$.

## A degeneration from one fixed algebra

For $n\ge3$ take basis $a,b_1,\ldots,b_{n-1}$. Write $b_n=0$ as a convention. Specify the left multiplication operators by

$$L_a=I,\qquad L_{b_1}(a)=-b_2,\qquad L_{b_1}(b_j)=b_{j+1},\qquad L_{b_j}=0\quad(j>1).$$

This is a multiplicative basis. For $t\ne0$ take $p=a+b_1$ and $q_j=tb_j$. Then $L_p(p)=p$, $L_p(q_j)=q_j+q_{j+1}$, $L_{q_1}(p)=0$ and $L_{q_1}(q_j)=tq_{j+1}$. All other left operators on the basis vanish. At $t=0$ the law is

$$xy=f(x)Ty,\qquad f(p)=1,\quad f(q_j)=0,\quad Tp=p,\quad Tq_j=q_j+q_{j+1}.$$

Thus $T$ is invertible and its restriction to $\ker f$ is a single Jordan block of size $n-1\ge2$.

### No quasi-multiplicative basis survives

In the [definition on page 11](https://arxiv.org/pdf/2612.38449v1#page=11), write $A=V\oplus W$ with $W\ne0$ and basis $e_i$ of $W$. Products of two $e_i$ lie in $V$ or on one of the specified lines of $W$. Each $e_i V$ and $V e_i$ is contained in one such line. The span $VV$ is contained in $V$ or in a single such line.

* If $f(W)\ne0$, choose $e_i$ with $f(e_i)\ne0$. Then $e_i V=f(e_i)TV$ forces $\dim V\le1$. The $e_j$ and a basis of $V$ now give a multiplicative basis by the three conditions. This is impossible since $L_{e_i}=f(e_i)T$ is invertible and nondiagonalizable. An invertible matrix taking basis lines to basis lines is diagonalizable over $\mathbb C$ since on each permutation cycle a positive power is a nonzero scalar.
* If $f(W)=0$, we have $f(V)\ne0$. Thus $T$ maps each specified line of $W$ to a specified line of $W$. The restriction is diagonalizable, and $W\subseteq\ker f$ forces $W$ to lie in the one-dimensional eigenspace $\mathbb C q_{n-1}$ there. Now $\dim V=n-1>1$ and $VV=TV$ force $TV=V$. But $V\cap\ker f$ has dimension $n-2\ge1$ and is invariant. Every nonzero invariant subspace of the single Jordan block contains $q_{n-1}$, by iterating $T-I$ on a nonzero vector. This contradicts $V\cap W=0$.

So in each dimension $n\ge3$ even the closure of **one orbit** of a multiplicative table includes a law without a quasi-multiplicative basis. This proves nonclosedness for the general locus as well. In dimension two nonclosedness already follows from Proposition 16. Alternatively take $xy=f(x)Ty$ with $f\ne0$ and $T$ a size-two unipotent Jordan block. It cannot have a multiplicative basis by the same left multiplication test and is a limit of laws with diagonalizable $T$ by perturbing one diagonal entry. In dimension two every quasi-multiplicative basis gives a multiplicative basis since $\dim V\le1$.

Finally an $n$-dimensional law lacking such a basis cannot embed in an $n$-dimensional one admitting it. Adjoining one annihilating dimension always works, taking the original algebra as $V$ and the new line as $W$. This proves the stated formula for $N_q$.

## Reproduction

Run `python3 -IB verify.py`. [The checker](verify.py) forms the full off-line differential in each family and tests rank modulo a prime, then multiplies in the moving basis of the fixed donor at nonzero rational parameters. The all-dimensions argument is written, without a claim of formal verification.
