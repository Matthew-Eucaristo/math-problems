# An integral cubic with a wrong example and infinitely many right ones

**Q350.** [Manna, Mandal and Tura, Conjecture 13.6](https://arxiv.org/pdf/2610.22838v1#page=17) concerns the eccentricity spectrum of four-block threshold graphs. We obtain an exact cubic criterion and infinitely many solutions. The printed example $(7,5,6)$ fails. Keeping its first two entries, $(7,5,12)$ works.

## From a word to three numbers

Use the word $0^a1^b0^c1^d$ for positive integers $a,b,c,d$. A zero adds a vertex with no edges to previous vertices, and a one adds all edges to them. Use the eccentricity convention in the proof of Theorem 13.5 of the survey. Retain the distance between two vertices exactly when it equals the **maximum** of their eccentricities. Results here concern this convention.

Exactly the final $d$ vertices are universal. They contribute $J_d-I_d$ and have zero cross block to all other vertices in this matrix. On the remaining vertices the matrix is twice adjacency of
$$
 H=K_c\vee(K_a\cup bK_1).
$$
Within each clique the differences of vertices give adjacency eigenvalue $-1$ and in the independent block they give zero. On vectors constant on the three blocks the adjacency action has quotient
$$
 B=\begin{pmatrix}a-1&0&c\\0&0&c\\a&b&c-1\end{pmatrix}.
$$
Thus the only possible obstruction comes from
$$
 p(x)=\det(xI-B)=x(x+1)(x+1-a-c)-bc(x+1-a).
$$
If twice a root is an integer, the root is rational, hence an integer by monicity. The spectrum is integral exactly when $p$ splits into three integer roots, independently of $d$.

## An arithmetic test

* If $a=1$, one root is zero and the remaining discriminant is $(c+1)^2+4bc$. Test whether this is a square.
* For $a>1$, use $p(0)>0$ and $p(a-1)=-ac(a-1)<0$. By the end behavior there is one root below zero, one between zero and $a-1$, and one above $a-1$.
* Try positive divisors $u$ of $bc(a-1)$ with $u<a-1$. Require $p(u)=0$ and
$$
 (a+c-2-u)^2+4bc(a-1)/u
$$
to be a square. A successful divisor is necessary and sufficient. Indeed the other two roots have sum $a+c-2-u$ and product $-bc(a-1)/u$, and a square discriminant automatically has the required parity.

Equivalently, for $a>1$ all solutions come from three positive integers $r,u,v$ with $u<v$. Set
$$
 K=u+v-r+1,\qquad W=r(u+v)-uv-K,\qquad
 a=1+ruv/W,\quad c=K+1-a,\quad b=W/c .
$$
Keep only $W>0$ and positive integral $a,c,b$, testing $c$ before dividing by it. These are just the three coefficient identities for $(x+r)(x-u)(x-v)$ read backwards.

## The printed triple

At $(7,5,6)$ the polynomial is $x^3-11x^2-42x+180$. Its reduction $x^3+2x+4$ has no root modulo 11, which rules out even one integer root. With $(7,5,12)$ the polynomial is $(x+6)(x-3)(x-20)$. The three eccentricity eigenvalues from the quotient are $-12,6,40$.

## An infinite family

For a positive integer $s$ take
$$
 a=2s+1,\qquad b=2s+2,\qquad c=s .
$$
Now $p(x)=(x-s)(x^2-(2s-1)x-4s(s+1))$. The remaining discriminant $20s^2+12s+1$ is a square $y^2$ exactly when $(10s+3)^2-5y^2=4$. Start at $(X,y)=(3,1)$ and repeatedly use
$$
 (X,y)\longmapsto (161X+360y,\ 72X+161y).
$$
Since $161^2-5\cdot72^2=1$, this preserves $X^2-5y^2=4$. Also $X$ stays congruent to 3 modulo 10 and increases strictly. Each step after the seed gives a new positive $s=(X-3)/10$, starting with $s=84$. This proves infinitude even with $d$ fixed.

[verify.py](verify.py) builds the matrices from the words and shortest paths, compares the full characteristic polynomials with the quotient formula, checks the divisor test against independent root enumeration, and tests the recurrence with exact integers.
