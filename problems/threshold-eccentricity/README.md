# Spectral twins on different sides of the threshold

**Q351.** For [Open Problem 15.7 of Manna, Mandal and Tura](https://arxiv.org/pdf/2610.22838v1#page=21), the answer depends on the comparison class. A connected threshold graph is determined **among connected threshold graphs** by its eccentricity spectrum, under the maximum convention used in [their Theorem 13.5](https://arxiv.org/pdf/2610.22838v1#page=17). Uniqueness can fail among connected cographs on as few as eight vertices. This convention keeps a distance only if it is the maximum of the two eccentricities. The minimum convention gives a different matrix and is outside this conclusion.

**Q355.** The small example comes from an infinite family answering the [adjacency question raised by Wang and Huang in §4](https://arxiv.org/pdf/2507.16730v1#page=8). A threshold graph can have an adjacency-cospectral mate outside the threshold class, even another cograph. This is ordinary adjacency cospectrality. No simultaneous claim about the complements is needed.

## First recover the universal vertices

A threshold graph starts with one vertex, then adds one vertex at a time, either isolated or joined to every earlier vertex. If connected, it has at least one universal vertex. Let $t$ be their number and $H$ the complement on the remaining vertices. Distances between nonuniversal vertices are one or two. Thus the eccentricity matrix has the form
$$
 E=(J_t-I_t)\oplus 2A_H.
$$
This is also the [cograph decomposition in Theorem 7.1](https://arxiv.org/pdf/2611.06981v1#page=16). An integer matrix has no eigenvalue $-1/2$ by the rational root theorem. Hence $t=1+\operatorname{mult}_E(-1)$. Remove $t-1$ copies of $-1$ and one copy of $t-1$ from the multiset and halve the rest. This recovers the adjacency spectrum of $H$, including multiplicities in case of a coincidence.

The graph $H$ is threshold because the class is closed under restriction and complement. It has no isolated vertex by the definition of the removed set. If nonempty it is connected, since a disconnected threshold word ends with an isolated vertex. [Lazzarin, Márquez and Tura, Theorem 6](https://arxiv.org/pdf/1806.07358v1#page=11) now determines $H$ within threshold graphs. The original graph is $K_t\vee\bar H$. The empty case gives $K_t$ directly. This argument is a deduction from the cited results.

## Seven vertices reveal the distinction

Here $+$ denotes disjoint union, $mK_1$ is an independent set and $\vee$ adds all cross edges. Compare
$$
 H=K_3\vee(K_2+2K_1),\qquad L=2K_1\vee(K_4+K_1).
$$
The first is threshold, with word $0100111$. The second contains an induced four-cycle, using the independent pair and a nonadjacent pair from the opposite part. No threshold graph contains such a cycle, since every induced subgraph has an isolated or a universal vertex. Both are cographs.

| Graph | Degree list | Adjacency polynomial |
| --- | --- | --- |
| $H$ | $3,3,4,4,6,6,6$ | $x(x+1)^3(x^3-3x^2-10x+6)$ |
| $L$ | $2,5,5,5,5,5,5$ | $x(x+1)^3(x^3-3x^2-10x+6)$ |

For any $t\ge1$ the graphs $K_t\vee\bar H$ and $K_t\vee\bar L$ have exactly $t$ universal vertices because both original graphs have no isolates. They therefore have the same eccentricity spectrum. Only the first is threshold. This proves failure in the broader class for every order at least eight.

## A family of ordinary adjacency pairs

Take any $a\ge3$ and put
$$
 d=a-1,\quad b=(a-1)(a-2),\quad c=(a-2)b,\quad
 e=(a-1)^2,\quad f=(a-2)(b-1).
$$
Compare
$$
 H_a=K_a\vee(K_b+cK_1),\qquad L_a=dK_1\vee(K_e+fK_1).
$$
As before these graphs lie on opposite sides of the threshold class. Their adjacency matrices act on vectors constant on the three blocks by
$$
 \begin{pmatrix}a-1&b&c\\a&b-1&0\\a&0&0\end{pmatrix},
 \qquad
 \begin{pmatrix}0&e&f\\d&e-1&0\\d&0&0\end{pmatrix}.
$$
The within-block differences give factors $(x+1)^{a+b-2}x^{c-1}$ and $(x+1)^{e-1}x^{d+f-2}$. These coincide since $e=a+b-1$ and $d+f=c+1$. The two cubics are
$$
 \begin{aligned}
 x^3-(e-1)x^2-(e+ac)x+ac(b-1),\\
 x^3-(e-1)x^2-d(e+f)x+df(e-1).
 \end{aligned}
$$
Direct substitution gives $e+ac=d(e+f)$ and $ac(b-1)=df(e-1)$. Thus the full characteristic polynomials agree for every $a$. The first pair above is $a=3$.

[verify.py](verify.py) computes the seven-vertex characteristic polynomials from the edges, checks the larger formulas by independent quotient and degree calculations, and tests the eccentricity reconstruction on every connected threshold creation word through order ten.
