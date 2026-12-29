# Why the largest second Zagreb radius eventually has two balanced hubs

For a connected simple graph with $n$ vertices, $m$ edges and degrees $d_i$, set $q=m-n+1$. Place weight $(d_i d_j)^a$ on edge $ij$, zero elsewhere, and let $\rho_a$ be the spectral radius of the resulting symmetric matrix $W_a$. For $a=1$ this is the second Zagreb matrix $DAD$.

[Wang, Newton and Wang, Conjecture 6.1](https://arxiv.org/pdf/2611.05057v2#page=15) asks whether the balanced book with leaves $H_{n,q}$ eventually uniquely maximizes $\rho_1$ for every fixed $q\ge3$. Their Theorem 1.1 handles $q=0,1,2$ with exact small exceptions. They also ask about powers of the degree product.

**Theorem.** For every integer $q\ge0$, every $n\ge5000(q+10)$ and every real $a\ge1$, the unique maximizer up to isomorphism is $H_{n,q}$. Take an edge, join $q$ new vertices to both ends, then distribute the remaining $n-q-2$ leaves as evenly as possible between its ends.

The bound on $n$ is deliberately loose. It is uniform in the exponent and allows $q$ to grow. This answers the stated eventual question and treats the power weights in the closing discussion. The general class of weights in that discussion is broader.

## Why a large edge is only the beginning

Write $s=n+q=m+1$ and $P=\lfloor s^2/4\rfloor$. For an edge $ij$, counting the edges at its two ends gives $d_i+d_j\le s$, hence $d_i d_j\le P$. The spine of $H_{n,q}$ attains $P$. As the paper points out, maximizing the largest entry alone need not maximize the spectral radius. For instance when $q=3$ a four-clique with leaves on two vertices beats the proposed graph at several small orders.

We first force almost all degree above one onto two vertices. Then we measure how much an edge away from those vertices could help. Its two endpoints can interact with the hubs, but the available gain is quadratic in the small fraction of such edges. The loss at the hubs is linear in that fraction.

Let $\lambda=\rho_a(H_{n,q})\ge P^a$, by the two spine vertices. Consider any competitor with $\rho_a(G)\ge\lambda$. Since $W_a\le P^{a-1}W_1$ entrywise, $\rho_1(G)\ge P$.

## Step 1. Two large degrees

Set $S=2\sqrt P$, so $s-1\le S\le s$. For a unit nonnegative Perron vector $v$ of $W_1$, the inequality
$$P+\sum_i d_i^2 v_i^2\le\left(\sum_i d_i v_i\right)^2$$
follows by including all pairs. Weighted Cauchy–Schwarz gives
$$1\le\sum_i f(d_i),\qquad f(d)=\frac{d^2}{P+d^2}.$$
At $t=d/S$, the ratio $f(d)/t=t/(1/4+t^2)$ is at most one, attaining it only at $1/2$. Outside $0.34<t<0.70$ it is at most $19/20$, by checking the endpoints and monotonicity on either side of $1/2$.

Call degrees inside this interval good and write $R$ for the sum of $d-1$ over all other degrees. To avoid charging a full degree for every leaf, subtract $f(1)$. For $d\ge1$,
$$f(d)-f(1)=\frac{P(d-1)(d+1)}{(P+d^2)(P+1)}
 \le (d-1)\left(\frac d{P+d^2}+\frac1P\right).$$
Now $\sum(d_i-1)=s+q-2$. Summing and multiplying by $S$ gives
$$S\le 4n/S+(1+4/S)(s+q-2)-R/20.$$
In particular $R\le20(q+10)\le s/250$, since $n+s+q-2=2s-2$ and $S\ge s-1$. Three good degrees would already contribute more than $s+q-2$ in excess of one. One or fewer would contribute less than $0.70s$ and leave too much in $R$. Denote the two good degrees by $x,y$.

## Step 2. The hubs must be adjacent

Divide $W_a$ by $\lambda$ and write its two-hub block as $A$, its hub-to-outside block as $B$ and the outside block as $C$. Every normalized edge entry is at most $d_i d_j/P$ because $d_i d_j\le P$ and $a\ge1$. With $T=\sum_{\text{outside}}d_i^2$ we have
$$T\le n+2R+R^2,\qquad T/s^2<1/20000.$$
Indeed $s\ge50000$ and $R\le s/250$. Thus $\|C\|\le T/P$ by domination by a rank-one matrix, and $\|B\|^2\le(x^2+y^2)T/P^2$ by summing squared entries. Norms are Euclidean operator norms.

Since $P\ge0.24s^2$ and $x,y\le0.70s$, we have $\|C\|<1/100$ and $\|B\|^2<1/100$. Completing the square on the outside coordinates shows that the whole normalized matrix has largest eigenvalue below one exactly when
$$M=A+B(I-C)^{-1}B^{\mathsf T}$$
has largest eigenvalue below one. If $A=0$, this is immediate from $\|B\|^2/(1-\|C\|)<1$, contradicting the competitor assumption. So the hubs are adjacent.

## Step 3. Compare two hubs at the same test value

The number of edges entirely outside is now $\ell=s-x-y\ge0$. Summing the excess over all outside vertices gives $R=q+\ell$. In particular $\ell\le s/250$.

At the fixed test value $\lambda$ put
$$u(z)=\frac{z^{2a}(z-q-1+4^a q)}{\lambda^2},\qquad
 M_0(x,y)=\begin{pmatrix}u(x)&b\\ b&u(y)\end{pmatrix},\qquad
 b=\frac{(xy)^a(\lambda+4^a q)}{\lambda^2}.$$
For $x+y=s$ these are exactly the entries of $M$ for the book with hub degrees $x,y$. A leaf contributes $z^{2a}/\lambda^2$ to the diagonal. A common neighbor has degree two and contributes $4^a$ times as much, as well as a cross term. This is the two-hub elimination used for $a=1$ in [§3 of the paper](https://arxiv.org/pdf/2611.05057v2#page=7). For $x+y<s$ we use the same expressions as a comparison matrix.

On $q+1\le z\le s$ define
$$h(z)=a\log z-\tfrac12\log(1-u(z)).$$
It is strictly concave, with $h'(z)\ge1/s$. Here are the estimates, including dependence on $a$. Put
$$E=(s+4^a q)(s/P)^{2a}
 \le (26/s)(10/s)^{2a-2}\le 26/(a^2s).$$
The first bound uses $s/P\le5/s$ and $q\le s/5000$. The second follows from $\log a\le a-1$. Dropping the negative term $-(q+1)z^{2a}/\lambda^2$ when bounding above gives
$$0\le u\le E,\quad 0\le zu'\le(2a+1)E,\quad z^2u''\le(2a+1)^2 E.$$
In particular $u<1/100$ and
$$z^2h''\le -a+\frac{9a^2 E}{2(1-E)^2}<0.$$
The derivative lower bound follows from $u'\ge0$.

Let $L=\lfloor s/2\rfloor$, $U=\lceil s/2\rceil$. The off-diagonal entry of $M_0$ divided by $\sqrt{(1-u(x))(1-u(y))}$ equals a positive constant times $\exp(h(x)+h(y))$. It equals one for $L,U$, since $\lambda$ is the spectral radius there and the normalized matrix has a positive eigenvector at one. Increase $x$ by $\ell$ and then balance the two integer arguments. Both start above $q+1$ by Step 1. The increase raises the sum by at least $\ell/s$, and moving a unit from the larger to the smaller when they differ by at least two strictly raises it by concavity. Hence
$$\frac b{\sqrt{(1-u(x))(1-u(y))}}\le e^{-\ell/s}.$$
For $\ell=0$ equality requires $\{x,y\}=\{L,U\}$. For $\ell>0$ and every real two-vector $v$, the inequality $2|ij|\le i^2+j^2$ gives
$$v^{\mathsf T}(I-M_0)v\ge (1-\max(u(x),u(y)))(1-e^{-\ell/s})\|v\|^2
 \ge 0.9(\ell/s)\|v\|^2.$$
The last step uses $1-e^{-t}\ge t-t^2/2$ and $t\le1/250$.

## Step 4. Edges away from the hubs cannot recover the loss

Suppose $\ell\ge1$. Let $J$ be the at most $2\ell$ vertices incident with outside edges. All remaining outside vertices are leaves or common neighbors. There are at most $q$ common neighbors, since together with the spine they already contribute that many cycles to the cyclomatic number. More explicitly each common neighbor after the spine adds one vertex and two edges, and extending a connected subgraph cannot decrease its cyclomatic number.

The contribution of the clean vertices outside $J$, together with $A$, is entrywise at most $M_0$. At a hub of degree $z$ they occupy at most $z-1$ slots and at most $q$ of these receive the degree-two bonus. There are no edges between these vertices and $J$.

Each vertex of $J$ has degree at most $\ell+2$, and their total degree is at most $2\ell+2|J|\le6\ell$. Thus $\sum_{i\in J}d_i^2\le18\ell^2$. Let $B_J,C_J$ be the corresponding blocks. Now $x+y\le s$ and $\max(x,y)\le0.70s$, so $x^2+y^2\le0.58s^2$. As in Step 2,
$$\|C_J\|\le75(\ell/s)^2,\qquad
 \|B_J\|^2\le\frac{0.58\cdot18}{0.24^2}(\ell/s)^2.$$
Consequently
$$\|B_J(I-C_J)^{-1}B_J^{\mathsf T}\|\le 182(\ell/s)^2 < 0.9\ell/s.$$
Apply the entrywise comparison on a nonnegative unit vector maximizing the quadratic form of $M$. The bound just obtained is smaller than the deficit in Step 3, so the largest eigenvalue is below one. This is impossible.

We conclude $\ell=0$. Connectivity now makes every outside vertex a leaf or a common neighbor, with exactly $q$ common neighbors by edge count. Thus $M=M_0$ and the strict balancing comparison forces the balanced book. This proves uniqueness.

## The exact transition for three independent cycles

For $q=3$ and $a=1$ we can remove the large constant entirely. This part uses a finite polynomial certificate. The unique maximizer up to isomorphism is

- $K_4$ with $n-4$ leaves split evenly between two vertices for $4\le n\le14$,
- $H_{n,3}$ for every $n\ge15$.

The paper reports the first family winning through order 12 by enumeration, and a direct comparison of these two families through 200. A comparison between two candidates alone leaves room for a third. The argument below excludes it.

| Order | Four-clique with leaves | Book with leaves |
| --- | ---: | ---: |
| 14 | 94.3769 | 93.9874 |
| 15 | 103.4637 | 103.6605 |
| 16 | 113.2597 | 113.5236 |

### Reduce to five cores

We give the needed neighborhood reduction directly, in the spirit of the Kelmans transformations discussed in [§2 of the paper](https://arxiv.org/pdf/2611.05057v2#page=4). In a maximizer, two nonadjacent vertices with a common neighbor must have comparable open neighborhoods.

Indeed, hold a positive Perron vector fixed away from these two vertices. Let $c,p,t$ be the common and two private neighbor counts, and $S_0,U_0,V_0$ the respective sums of degree times vector entry on these three sets. The two coefficients in the incident part of the Rayleigh numerator, ignoring a common factor two, are
$$(c+p)(S_0+U_0),\qquad(c+t)(S_0+V_0).$$
Move all private neighbors of the second vertex to the first. No other degree changes. The graph stays simple and connected because the two vertices still share a neighbor. The coefficients become
$$(c+p+t)(S_0+U_0+V_0),\qquad cS_0.$$
The sum of squared coefficients strictly increases if $p,t>0$. On expansion the coefficient of $S_0^2$ increases by $2pt$, and none of the other coefficients decreases. Realign the two vector entries with the new coefficients at fixed Euclidean length. This strictly improves the Rayleigh quotient, a contradiction. Comparability passes to induced subgraphs for every pair still having a common neighbor.

Remove leaves repeatedly to obtain the connected core of minimum degree two. All vertices outside it were originally leaves. Otherwise some core vertex has a neighbor $u$ in an attached tree with its own child. Compare $u$ with a core neighbor of their attachment vertex. The child and another core neighbor give private neighbors on both sides.

Two degree-two vertices in the core cannot be adjacent. If they form a triangle with their common other neighbor, a further core neighbor at that corner would violate comparability with a degree-two vertex. If their other neighbors are distinct, write the path $u,i,j,v$ with $i,j$ of degree two. Comparability of $i,v$ forces $uv$ since $v$ has degree at least two. No further core neighbor of $u$ can then be comparable with $i$, and likewise at $v$. These cases would give a whole triangle or four-cycle, both of cyclomatic number one.

Let $h$ be the number of core vertices of degree at least three. Their degrees minus two sum to four, so $h\le4$. With only one such vertex there is no place to attach a degree-two vertex with two distinct higher-degree neighbors, so $h\ge2$. If there are $r$ edges among the $h$ vertices, the remaining $h+2-r$ vertices each choose an unordered pair of them as neighbors, allowing repeated pairs across vertices. This follows by counting edges minus vertices. Enumerate these choices, enforce comparability, then try one leaf at each proposed carrier. Keeping one representative leaf per carrier is enough for exclusion by the induced-subgraph property.

The routine `check_bases` verifies by explicit bijections that every surviving core and support fits the following list. A listed carrier may receive zero leaves. Number vertices from zero.

| Core | Carriers |
| --- | --- |
| Clique on 0,1,2,3 | 0,1,2,3 |
| Book with spine 0,1 and pages 2,3,4 | 0,1,2 |
| Clique with edge 23 subdivided | 0,1,2 |
| Clique with edges 03 and 12 subdivided once each | 0,1 |
| Complete bipartite graph with parts 0,1 and 2,3,4,5 | 0,2 |

### Separate the contenders above order 14

Take $s=n+3\ge18$ and use the rational test value
$$z=(5s^2+10s+272)/20.$$
For a core with adjacency matrix $A_0$, leaf counts $p_i$ and total degrees $d_i$ on the core, eliminating the leaves at any $z>0$ reduces positive definiteness of $zI-W_1$ to that of
$$T(z)=z^2I-\operatorname{diag}(p_i d_i^2)-z\operatorname{diag}(d_i)A_0\operatorname{diag}(d_i).$$
This follows by eliminating a diagonal block $zI$ for leaves and multiplying by $z$. A positive definite matrix means the largest eigenvalue of $W_1$ is below $z$.

For books with leaves only on the spine put $x+y=s$, $x,y\ge4$, $p=xy$. The two-hub determinant after eliminating all other vertices and multiplying the two rows by the test value is
$$F_p(z)=(z^2-x^2(x+8))(z^2-y^2(y+8))-p^2(z+12)^2.$$
For balanced $x,y$, substitute $s=18+2j$ and $19+2j$ separately. The forward differences of orders zero through eight of $20^4 F_p(z)$ at $j=0$ are nonpositive with negative constant, as checked by `book_check`. The expression has degree at most eight. Thus it is negative for every integer $j\ge0$, placing the balanced book above $z$.

To compare the other spine splits use $\lambda=\rho_1(H_{n,3})>z$ in the same determinant. The diagonal entries are positive since $x,y\le s-4$ and $(s-4)^2(s+4)<s^4/16$ for $s\ge18$. As $p$ varies from $4(s-4)$ to $\lfloor s^2/4\rfloor$, the derivative of the expanded expression is
$$-(2p-3s-16)\lambda^2-48p\lambda+3p^2+16ps-160p<0.$$
Indeed $2p-3s-16>0$ and $\lambda\ge p$. The determinant vanishes at the balanced end, so every other split is strictly worse.

### Finite certificate covering all remaining leaf counts

In the book case put one leaf on vertex 2 first, since the zero case was just settled. Sort the remaining leaf counts on the carriers in decreasing order, allowing ties. Interchangeable carriers can be fixed in that order. The five rows of the table give respectively 1, 3, 3, 1 and 2 possible orders. Use nonnegative integer gaps $g_i$ so the load in position $i$ is $\sum_{j\ge i}g_j$ plus any initial leaf.

For a leading minor of size $b$ of $400T(z)$, every entry has degree at most four in the gaps. The determinant has total degree at most $4b$. Its expansion in the basis
$$\prod_i\binom{g_i}{t_i},\qquad \sum_i t_i\le4b,$$
has coefficients given by the corresponding iterated forward differences at zero. This follows by applying the one-variable Newton expansion in each coordinate. The values on the integer simplex $\sum_i g_i\le4b$ suffice. Nonnegative coefficients and a positive constant prove strict positivity throughout the orthant.

[The certificate](verify.py) verifies this for every leading minor with one exception, the full clique determinant. For that one, the same positivity test succeeds after shifting any one of the four gaps by respectively $3,8,1,1$. The shift uses the binomial addition formula. The remaining box has only $3\cdot8$ integer points, checked directly when $n\ge15$. This proves positive definiteness for all remaining contenders by Sylvester's criterion. In particular the integer calculations apply to unbounded orders.

For $4\le n\le14$ enumerate all leaf allocations on the five supports. For each order the program finds a rational number just below the proposed winner, verifies a negative leading minor there for the winner, and positive leading minors for every other candidate. Permutations of the winning allocation on the clique represent the same graph. These tests give uniqueness and complete the tricyclic case.

## Reproduction

- Run `python3 -IB verify.py` with Python 3.11 or later. It uses only the standard library. It checks the numerical inequalities in the general proof, 146 passing core and support cases, both parity tests, ten carrier orders with 16,446 sample points and 30,180 Newton coefficients, then 1,448 small comparisons.
- Run `python3 -IB independent.py` with SymPy 1.14. This [second program](independent.py) constructs the families separately and expands the determinants directly by row expansion over a polynomial ring. Its 64 expansions have 51,780 nonzero monomials, all with positive coefficients, after the indicated shifts. For the finite range it encloses eigenvalues on the full graphs by minimum and maximum component ratios of positive test vectors. Adding a diagonal shift speeds convergence and is subtracted from the bounds. The 4,273 comparisons through order 18 also cover the residual clique box. Both programs count comparisons including repeated isomorphism types.
- [The diagram data](radii.json) give the order and both radii rounded to four decimals, multiplied by 10,000. Both ends of each rational enclosure round to the same displayed integer.

The general theorem is a written proof. The sharp tricyclic cutoff additionally uses exact finite computation. Neither is a formal proof-assistant verification.
