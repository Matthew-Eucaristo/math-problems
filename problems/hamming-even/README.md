# Linear dimension bounds for even alphabets

**Q369 · partial answer to [Hayat and Khan, Problem 7.2](https://arxiv.org/pdf/2612.41461v1#page=15).** Let $d_{\min}(q)$ be the least dimension in which a connected graph has the distance spectrum of the Hamming graph $H(d,q)$ but fails to be distance-regular. Let $d_{\mathrm{TR}}(q)$ impose the extra requirement that every vertex of the other graph has the same sum of distances to all vertices.

For every even $q\ge6$, our proposed bounds are
$$
 q\le d_{\mathrm{TR}}(q)\le
 \begin{cases}
 3q & q\in\{8,10,12,14,16,18,22,26,36,40\},\\
 2q & \text{otherwise}.
 \end{cases}
$$
The **upper** bounds also apply to $d_{\min}(q)$ and give examples in every larger dimension. The lower bound uses transmission regularity. We do not determine the exact minima or resolve the question about $q=4$.

[Theorem 1.3 in the source](https://arxiv.org/pdf/2612.41461v1#page=2) gives the upper bound $q(q-2)/2$ with Cayley graphs. We use the authors' signed-label construction with a different supply of binary patterns. The resulting bound improves that dimension for every even $q\ge10$. For every even $q\ge8$ our examples even have vertices of **different degrees**. The source also gives nonregular examples for $q=4$ by another construction.

| Alphabet | Dimension in Theorem 1.3 | Dimension here |
|---:|---:|---:|
| 6 | 12 | 12 |
| 8 | 24 | 24 |
| 10 | 40 | 30 |
| 20 | 180 | 40 |
| 42 | 840 | 84 |
| 100 | 4,900 | 200 |

## 1. A smaller pattern graph controls the spectrum

We recall [Hayat and Khan, Lemma 3.1 and Proposition 3.2](https://arxiv.org/pdf/2612.41461v1#page=5). Choose a collection $S$ of binary strings of length $t$ with the following two properties.

1. Exactly half the strings have a one in each specified position.
2. Between any two strings there is a path in $S$ flipping just the differing bits once each.

Split $q$ labels into two equal classes. For each pattern in $S$ take all signed label words whose label classes spell that pattern. Edges change a label in one position, with either sign for the new label, leaving all other positions unchanged. The order is $N=|S|q^t$.

Two different labels in a position cost one move. Equal labels with opposite signs cost two, since the label must be changed and restored. These costs add. First follow a shortest pattern path, setting each changed position to its target signed label. Finish inside the target classes, using an auxiliary label of the same class to reverse a sign when needed.

Represent each signed label by a signed coordinate vector of length $q$ and concatenate the $t$ blocks into a row of $Z$. Then
$$
 D=tJ-ZZ^\top,\qquad Z^\top\mathbf 1=0,\qquad Z^\top Z=(N/q)I_{tq}.
$$
The signs give zero means and orthogonal columns. Equal use of both classes gives the diagonal. Consequently the distance spectrum is that of $H(qr,q)$ whenever
$$
 t=(q-1)r,\qquad |S|=q^r.
$$
The graph has diameter $2t$, attained by reversing all signs at once. A vertex whose pattern has $k$ neighbors has degree $t(q-2)+qk$. Whenever some pattern has both an available bit flip and a missing one, edges through that vertex have two different common-neighbor counts, $2q-4$ and $q-4$. This follows by varying a single position and excluding the two labels at the ends of the edge. It rules out distance regularity even when the graph is regular. Such a pattern exists whenever $1<|S|<2^t$ because the full cube is connected.

For larger dimensions take the Cartesian product with the necessary number of complete graphs $K_q$. Distances add, the spectrum follows by tensoring the constant and orthogonal spaces as in [Lemma 2.1](https://arxiv.org/pdf/2612.41461v1#page=3), and the two common-neighbor counts on old edges persist.

The binary construction cannot use $r=1$. Its $q$ patterns would vary in all $q-1$ positions. A spanning tree must use each position exactly once as an edge flip. The bit flipped by a leaf edge would distinguish that leaf from every other vertex, contradicting balance.

## 2. Draw lines to make patterns

Take $a$ distinct horizontal lines and $b$ oblique lines in the plane. For the oblique lines use
$$
 y=px+p^2
$$
with $b$ distinct positive primes $p$. Two lines with slopes $p,s$ meet at height $-ps$, so the heights of their pairwise crossings are all distinct. Put $v$ horizontal lines through $v$ selected crossings, and the rest at distinct positive heights. This works for every
$$
 0\le v\le\min\left(a,\binom b2\right).
$$
There are exactly
$$
 R=1+a+b+ab+\binom b2-v
$$
open regions. Indeed the oblique lines give $1+b+\binom b2$. Each horizontal line adds $b+1$ regions unless it goes through a crossing, when it adds $b$.

Now homogenize the equations by replacing constants with their multiples of $z$. Include the plane $z=0$. Take all sign patterns in the open regions of this central arrangement of $1+a+b$ planes in three dimensions. There are $2R$ patterns, since $z=1$ gives the affine regions and the opposite half gives their negatives. Each sign pattern defines a convex set, so distinct regions give distinct patterns. Negation balances every coordinate. A segment between interior points in two regions crosses exactly their separating planes. Move its endpoints slightly inside the regions to avoid simultaneous crossings. Reading the signs along it gives the required shortest path.

Append $h$ arbitrary free bits. We now have
$$
 t=1+a+b+h,\qquad |S|=2^{h+1}R.
$$

For example, use $q=10$, $a=12$, $b=13$, $v=10$, $h=1$. The lines give 250 regions, the central arrangement gives 500 patterns and the free bit doubles this to 1,000. The 27 positions and the $10^3$ patterns give dimension 30.

## 3. Fit the required sizes

First try $r=2$ and $h=0$. Put $t=2(q-1)$, $a=t-1-b$, and choose the smallest positive $b$ with
$$
 R_0(b)=t+b(t-1-b)+\binom b2\ \ge\ q^2/2.
$$
This exists since $R_0(t-1)=t+\binom{t-1}2$ suffices. Take $v=R_0(b)-q^2/2$. Each successive increase of $R_0$ is $t-1-b=a$ at the new index $b$. Thus $0\le v<a$, using $R_0(0)<q^2/2$.

For $q\ge80$ we have $b\ge q/4-1$. Indeed $R_0(b)\le t+b(t-1)$ and $(q^2/2-t)/(t-1)\ge q/4-1$. Therefore
$$
 \binom b2\ge (q/4-1)(q/4-2)/2\ge 2q-3\ge a .
$$
The middle comparison holds at 80 and its difference increases thereafter. This completes the construction for every large even $q$.

For $6\le q<80$ the same recipe works except in the following ten cases, found by evaluating the two displayed integer tests. Use $r=3$ there.

| $q$ | $h$ | $a$ | $b$ | $v$ |
|---:|---:|---:|---:|---:|
| 8 | 1 | 11 | 8 | 8 |
| 10 | 1 | 12 | 13 | 10 |
| 12 | 1 | 11 | 20 | 10 |
| 14 | 1 | 6 | 31 | 3 |
| 16 | 2 | 28 | 14 | 14 |
| 18 | 2 | 30 | 18 | 13 |
| 22 | 2 | 32 | 28 | 4 |
| 26 | 2 | 29 | 43 | 26 |
| 36 | 3 | 67 | 34 | 25 |
| 40 | 3 | 70 | 43 | 27 |

Each row gives $2^{h+1}R=q^3$ and $1+a+b+h=3(q-1)$. In both recipes $1<q^r<2^t$.

## 4. Why degrees differ

Intersect the central arrangement with the unit sphere. A crossing of $m$ projective lines gives two antipodal points of degree $2m$. The total of these multiplicities over projective crossings is
$$
 M=(a+1)+2\left(b+ab+\binom b2-3v\right)+3v
   =2R-(a+1)-v .
$$
The term $a+1$ counts the horizontal family meeting the line at infinity. Each oblique line meets that line separately. Each selected triple crossing replaces three simple pair crossings.

Thus the spherical drawing has $2M$ edges. Regions sharing a side differ in one sign and vice versa, by the segment argument. Their mean number of neighbors is $2M/R=4-2(a+1+v)/R$. For the ten rows, $R>2(a+1+v)$ by substitution. In the $r=2$ recipe with $q\ge20$, this follows from $R=q^2/2$ and $v<a<2q-2$. The mean is strictly between three and four. Free bits add $h$ to all degrees, and the signed-label construction preserves degree differences. For $q=6$ the common-neighbor argument suffices.

## 5. The lower bound under equal transmissions

Apply the decomposition in [Q368, Sections 1–4](https://matthew-eucaristo.github.io/math-problems/explore/q368.html) for even $q\ge6$. It uses only the common distance spectrum and transmission regularity. No exceptional component is possible. Each $D$ component has rank divisible by $q$. Each $A$ component has rank $qU_j^2-1$ with $U_1=1,U_2=q-2$ and increasing $U_j$. If $d<q$, the rank budget $d(q-1)$ excludes $j\ge2$. Thus every $A$ has rank $q-1$ and is the ordinary one-letter component. The remaining total rank is divisible by both $q$ and $q-1$ and is less than $q(q-1)$. It must be zero. The same cardinality argument as in Q368 now gives $H(d,q)$ itself.

## Reproduce

Run `python3 -IB verify.py`. The program checks the parameter identities through $q=2000$. At selected sizes it constructs the actual sign patterns by a rational sweep of the affine plane. It checks the balance, degrees and existence of a distance-reducing step for every pair, with an additional breadth-first search on the smaller sets. It builds three small signed-label graphs of sizes 12, 144 and 384 and tests distances and matrix identities directly. The large graphs, for example the one of order $10^{30}$, are specified by the proof and are not enumerated. Run `python3 -IB verify.py 10` to inspect one set of parameters.
