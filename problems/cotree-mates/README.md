# Exponentially many simultaneous spectral mates for typical cographs

**Q349.** Yes to the first question in [Manna, Mandal and Tura, Open Problem 14.7](https://arxiv.org/pdf/2611.06981v1#page=23). Here is a stronger proposed result.

For a uniformly chosen connected cograph of order $n$, there are constants $c,d>0$ such that, except with probability at most $e^{-dn}$ for sufficiently large $n$, it has at least $e^{cn}$ **pairwise nonisomorphic** other connected cographs with all of the following spectra simultaneously.

* Adjacency, Laplacian, signless Laplacian and Seidel.
* Distance, distance Laplacian and distance signless Laplacian.
* Eccentricity, under either the maximum or the minimum convention.

This holds both for uniform isomorphism classes and for uniform labelled graphs. For the first four matrices the statement also holds without conditioning on connectivity. No classification of all exceptional graphs is claimed.

[Wang and Huang](https://arxiv.org/pdf/2507.16730v1) develop the cotree method for cographs, prove the fixed-subtree avoidance estimate in Theorem 10, and prove almost-sure generalized adjacency and signless Laplacian cospectrality in Theorems 14 and 17. We use the same idea of substituting a fixed subtree. We give a joint matrix switch and count classes of interchangeable trees with a maximum-weight generating function. This counts distinct graphs even when symmetries identify many switches.

## The switch

Use $+$ for disjoint union and $\vee$ for adding all edges between two parts. Let
$$
 X=3K_4,\qquad Y=2K_{3,3},\qquad U=2K_1,\qquad V=K_2.
$$
The first two are 3-regular on 12 vertices. The last two have two vertices each. Form
$$
 M=(X\vee U)+(Y\vee V),\qquad
 N=(Y\vee U)+(X\vee V).
$$
All are cographs because $K_{3,3}=3K_1\vee3K_1$. In either graph the component touching $V$ has two universal vertices within that component, while the other has none. Removing those two vertices from the distinguished component leaves $Y$ in one case and $X$ in the other, which have different component counts. Hence $M$ and $N$ are nonisomorphic, as are their complements.

Keep the vertex sets fixed. Interchange the unit constant vectors on $X,Y$ and act as the identity on their orthogonal complement in the whole space. This orthogonal reflection fixes $\mathbf1$. Regularity with the same degree means the two internal adjacency blocks commute with the reflection, and the cross columns to $U,V$ are swapped. All vertices in $X,Y$ have degree five. The other degrees do not change. Thus the same reflection conjugates **both** adjacency and the degree diagonal. It works on the complements as well since the all-ones matrix $J$ is fixed.

## Why a replacement still works inside a large graph

A reduced cotree is an unordered rooted tree with one vertex per leaf and at least two children at each internal vertex. The operations union and join alternate, with join at the root for a connected graph of order at least two. This representation is unique. The children at each stage are either the components or the components of the complement. With the root operation fixed, isomorphism is exactly isomorphism of the underlying rooted trees.

A full descendant subtree represents a set to which every outside vertex is either completely adjacent or completely nonadjacent. Consequently the reflection extended by the identity still fixes each external column and the extra degree on that set is scalar. Replacing the 28-leaf shape of $M$ by that of $N$ realizes the switch or its complement according to the operation at that node. Equal-size occurrences are disjoint.

Write $\Delta$ for the degree diagonal. For adjacency $A$, the matrices $\Delta\pm A$ and $J-I-2A$ are therefore conjugated. In a connected cograph the diameter is at most two, so $D=2(J-I)-A$ and its row-sum diagonal is $2(n-1)I-\Delta$. This handles all three distance matrices. No vertex inside the switched set can be universal, because neither of the two patterns nor their complements have a universal vertex. In the eccentricity matrix the internal block is twice complementary adjacency. External entries into the pattern are constant within each column from an outside vertex, including those from any universal vertex, under either definition. This proves the simultaneous assertion.

## Counting distinct outcomes

Identify two trees if they become identical after collapsing every 28-leaf occurrence of either of these shapes to the same special leaf of size 28. Call the resulting equivalence classes $C$. All original shapes within one class yield simultaneous spectral mates. A replacement cannot create new occurrences at a proper ancestor or descendant because their sizes differ from 28.

Use one of the two weights
$$
 w(T)=1\quad\text{or}\quad w(T)=1/|\operatorname{Aut}T| .
$$
The second handles uniform labellings since a shape on $n$ leaves has $n!w(T)$ labellings. Put $t_n=\sum_{|T|=n}w(T)$ and $T(z)=\sum_{n\ge1}t_nz^n$, where size means leaf count. We first recall why the full tree series has a critical point.

An unordered collection of children has generating function
$$
 P(z)=\exp(T(z)+B(z)),\quad
 B(z)=\begin{cases}
 \sum_{j\ge2}T(z^j)/j &\text{uniform shapes},\\
 0 &\text{labelled}.
 \end{cases}
$$
For each possible child shape this uses a geometric series in the first model and the exponential series in the second, since $r$ identical children contribute an extra factor $1/r!$ in the labelled weight. Removing collections of sizes zero and one gives $2T=z+P-1$.

The radius $R$ is positive by domination by ordered trees, whose series solves $L=z+L^2/(1-L)$ with radius $3-2\sqrt2$. Also $z\le 2T+1-\exp(T)\le 2\log 2-1$ for positive $z<R$. Thus $R^2\le(2\log2-1)^2<3-2\sqrt2$, and $T(R)$ is finite by the same inequality. The series $B$ is analytic near $R$. By the implicit function theorem and Pringsheim's theorem (a power series with nonnegative coefficients and finite positive radius is singular at that radius), we have $P(R)=2$.

## Paying for only one representative per class

Let $W(C)=\max_{T\in C} w(T)$ and $Y(z)=\sum_C W(C)z^{|C|}$. In an unordered collection with $r$ children from $C$, let $b_{C,r}$ be the maximum contribution of those children to the weight. In the first model it is 1. In the second it is
$$
 b_{C,r}=\max_{\sum m_T=r}\prod_{T\in C}\frac{w(T)^{m_T}}{m_T!}.
$$
Here all multiplicities are nonnegative integers. Different classes choose independently, because their children cannot be isomorphic. In particular $b_{C,0}=1$, $b_{C,1}=W(C)$ and every $b_{C,r}\le1$.

Write $E_C(z)=\sum_{r\ge0} b_{C,r} z^{r|C|}$. The collection product and the equation for $Y$ are
$$
 P_*(z)=\prod_C E_C(z)=\exp(Y(z)+B_*(z)),\qquad
 2Y=z+P_*-1-\eta z^{28},
$$
where $\eta$ is the smaller of the two original pattern weights. Indeed the root collection identifies all classes except for one double counting at order 28, where the two distinct root collections have to be identified. There is no lower occurrence within either tree.

The series $Y$ converges at $R$ by domination. The function
$$
 B_*(z)=\sum_C\bigl(\log E_C(z)-W(C)z^{|C|}\bigr)
$$
is analytic near $R$. To see this, take $R<r_0<\sqrt{3-2\sqrt2}<1/2$. For $|z|\le r_0$ we have $|E_C-1|\le r_0^{|C|}/(1-r_0^{|C|})<1$, so the logarithm at 1 is well defined. Subtracting the first term leaves a uniform $O(r_0^{2|C|})$ bound by the geometric and logarithm series. The sum converges by the ordered-tree bound.

At $R$, each collection factor is bounded by the corresponding factor counting all possible originals from that class, since a maximum is bounded by a sum. For the class of the two patterns this inequality is strict already at multiplicity one. Thus $P_*(R)<P(R)=2$. The equation for $Y$ now has nonzero implicit derivative $2-P_*(R)$, so $Y$ is analytic at $R$. Pringsheim's theorem yields a strictly larger radius.

## From the radius to probability

The sequence $t_n^{1/n}$ tends to $1/R$. Indeed forming a root with two children gives $t_{n+m}\ge t_n t_m/2$ (including the possible interchange of equal children). Apply the superadditive lemma to $\log(t_n/2)$ and the radius formula. For any positive $\rho$ strictly between $R$ and the radius of $Y$, classes containing fewer than $e^{2cn}$ shapes have combined weight at most
$$
 e^{2cn}[z^n]Y \le e^{2cn}Y(\rho)\rho^{-n}.
$$
Choose $c>0$ small enough that $e^{2c}R<\rho$. Division by $t_n$ gives exponential decay. In every other class there are at least $e^{2cn}-1\ge e^{cn}$ other shapes for large $n$. The choice of operation at the root does not change this count.

[verify.py](verify.py) checks the 28-vertex switch, the complementary switch and connected embeddings by exact matrix multiplication. It also compares the maximum-weight recursion with explicit small tree classes under both sampling conventions, using a smaller test pair to make repeated occurrences visible at low orders.
