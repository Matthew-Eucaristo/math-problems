# Which graphs reach the Hamming distance-spectrum diameter bound?

**Q370 · a structural answer to [Hayat and Khan, Problem 7.4](https://arxiv.org/pdf/2612.41461v1#page=15).** Fix $d\ge1,q\ge2$. We want all connected graphs with constant distance row sum, the distance spectrum of $H(d,q)$ and diameter
$$
 M=\left\lfloor2d(q-1)/q\right\rfloor.
$$
This is the upper bound in [Proposition 2.4](https://arxiv.org/pdf/2612.41461v1#page=5). Below is a parametrization by finite sets of short vectors. It uses counts, inner products and local moves, with no eigenvalue or shortest-path test on a candidate graph. It can repeat isomorphism types. We also determine many dimensions in which the set of graphs is empty or nonempty. We do not give an explicit list of isomorphism types or a simple existence test in every small dimension.

## What the parameters already tell us

* For $q=2$ the answer is the cube, by the known characterization recalled after Proposition 2.3 in the source.
* For odd $q$ the only possibility is $H(d,q)$ by [Q368](https://matthew-eucaristo.github.io/math-problems/explore/q368.html). It qualifies exactly when $d(q-2)<q$.
* For even $q\ge6$ **the dimension must be $qr$ or $qr+1$**. Both dimensions work for every $r\ge3$. At $r=2$ both work except possibly for $q\in\{8,10,12,14,16,18,22,26,36,40\}$. The constructions here leave those ten cases and $r=1$ undecided. The only positive dimension at $r=0$ is one and it works.
* At $q=4$ the parametrization allows three kinds of blocks. For example, the graph of [Proposition 5.3](https://arxiv.org/pdf/2612.41461v1#page=11) uses only a block of signs and has diameter seven at $d=5$.

## 1. The templates

Set $b=d(q-1)$, $n=q^d$, $c=q^{d-1}$. Use mutually perpendicular blocks whose dimensions sum to $b$. A zero-length block contributes no coordinates.

**Even $q\ge6$.** Write $d=qr+e$ with $e\in\{0,1\}$. Use a ternary block of width $p=qr(q-1)$. Each row has exactly $p/q$ nonzero entries, all $+1$ or $-1$. If $e=1$, add a letter block of dimension $q-1$. Its possible rows are the $q$ vectors $e_i-\mathbf1/q$ in the coordinate-sum-zero subspace of $\mathbb R^q$.

**Four symbols.** Use a ternary block of width $p$ divisible by four, again with $p/4$ nonzero entries. Also allow a sign block of width $s$ and $j$ exceptional blocks of width eight, where $p+s+8j=3d$. In the sign block every entry is $\pm1/2$ and the number of negative entries must be even. Each exceptional block has the following 240 possible rows.

* Put two nonzero entries, each $\pm1$, anywhere.
* Or use eight entries $\pm1/2$ with an even number of minus signs.

Choose $n$ **distinct** rows $x$ from the indicated product. Each row has squared norm $b/q$. Use the following tests.

1. **Balance.** In orthonormal coordinates on the indicated space, $\sum x=0$ and $\sum xx^\top=cI$. For the letter block one may instead use its $q$ displayed coordinates, with moment matrix $c(I-J/q)$. All cross moments between different blocks must vanish.
2. **Moves.** Put $\Delta(x,y)=b/q-\langle x,y\rangle$. Declare rows one move apart when $\Delta=1$. For every move $x\to z$ and every row $y$ require $|\langle z-x,y\rangle|\le1$. For each ordered pair $x\ne y$ there must be a move $x\to z$ with $\langle z-x,y\rangle=1$.
3. **Endpoints.** For $q\ge6$ require two rows with opposite ternary parts and, if present, different letters. For $q=4$ require opposite ternary and exceptional parts. On the same two rows all signs in the sign block must be opposite when $d$ is even. For odd $d$ exactly one sign must agree.

Return the graph of the moves. For instance a move in a ternary block replaces one signed entry by an entry in a vacant position. The two positions involved can **never** be simultaneously occupied in any row. Indeed the move inequality excludes one of the two possible relative signs. Zero cross moment excludes the other, since every remaining nonzero product would have the same sign.

## 2. Why these tests suffice

Every $\Delta$ is half the squared distance between the two vectors. It is integral. In the ternary and letter blocks this follows directly. In the sign block signs change in pairs. In the exceptional block all inner products are integers by the parity condition. A positive distance is at least one. Thus a move changes exactly one block.

Toward a fixed target $y$, each allowed move changes $\Delta$ by at most one and one of the choices decreases it by exactly one. Iteration constructs a path of length $\Delta(x,y)$ and proves that shorter paths are impossible. The distance matrix is therefore $(b/q)J-XX^\top$, where $X$ has the selected rows. Balance gives its eigenvalues $bc,-c,0$ with the prescribed multiplicities and constant row sum $bc$. Finally
$$
 2b/q-\Delta(x,y)=\tfrac12\lVert x+y\rVert^2.
$$
The endpoint test gives exactly the deficit $2b/q-M$. In a letter block two different letters have deficit $(q-2)/q$. In a sign block a single agreement has deficit $1/2$. This proves sufficiency.

## 3. Why every required graph occurs

Use the lattice decomposition of [Q368, Sections 1–4](https://matthew-eucaristo.github.io/math-problems/explore/q368.html). It gives the balance and move identities and leaves components of types $A,D$ and possibly $E_8$ at $q=4$.

In an $A_{m-1}$ component the points are centered $k$-subsets. Its contribution to the distance is at most $k$. Thus its contribution to the deficit is at least $k(1-2k/m)$. The descent in Q368 gives $m=qU_l^2$ and $k=U_l a$ from the pair $(a,t)$ at step $l$, with $U_1=1$.

* At $q=4$ the pairs are $(2l-1,2l+1)$ and $U_l=l$, so the deficit is at least $(2l-1)/2$.
* At $q\ge6$ we have $t>2a$ at every step. This is true at $(1,q-1)$ and persists under $(a,t)\mapsto(t,(q-2)t-a)$. For $l\ge2$, $k\ge(q-2)(q-1)$ and the deficit exceeds $k/3$.

The total deficit at diameter is less than one. Thus every $A$ component must be ordinary, with $k=1$, and there is at most one, since each costs at least $(q-2)/q$. For $q=4$ that component is a regular tetrahedron. It is isometric to the four even sign rows in three positions, with entries $\pm1/2$, and can be included in the sign block.

The integral $D$ components concatenate into the specified ternary block. Their ranks are divisible by $q$. For $q\ge6$ this proves $q\mid(d-e)(q-1)$ where $e$ is the number of letter blocks. Hence $d=qr+e$. The half-integral components occur only at four symbols. In each one the difference between any two projections has even coordinate sum. Their sign parities are therefore constant and can be made even by a fixed coordinate reflection.

For $E_8$ a concrete set of simple roots is
$$
 \tfrac12(1,-1,-1,-1,-1,-1,-1,1),\qquad e_1+e_2,\qquad
 e_{i+1}-e_i\ (1\le i\le6).
$$
Their Gram matrix is the one from Q368. Each belongs to the lattice of integral or all half-integral vectors with even coordinate sum. Its vectors of squared norm two are just the stated 240 possibilities. This proves the necessary inclusion.

The deficit is a sum of nonnegative block deficits. At $q\ge6$ the possible letter already uses the entire fractional part, so all other components must be opposite. At four symbols the ternary and exceptional deficits are integral. Only the sign block can contribute a half. This proves the endpoint conditions. Two choices of row sets give isomorphic graphs exactly when an orthogonal map of the ambient spaces identifies the sets, since a graph isomorphism preserves their Gram matrices and the rows span.

## 4. Realizing the large dimensions

We give details because the necessary congruence does not by itself establish existence. By [Q369](https://matthew-eucaristo.github.io/math-problems/explore/q369.html) it suffices to construct balanced isometric sets of $q^r$ binary patterns in $(q-1)r$ positions. The resulting signed-label graph attains the diameter bound at $d=qr$. Taking its Cartesian product with $K_q$ increases the diameter by one and attains the new floor at $d=qr+1$.

Products of pattern sets add their parameters $r$. A cycle of length $2j$ gives $2j$ choices on $j$ bits by flipping bits $1,\ldots,j$ twice in that order around the cycle. At $j=1$ use a single free bit. Q369 supplies $r=2$ outside the ten exceptions. For those ten, the table `BASES` in [verify.py](verify.py) gives $r=4,5$ instead. Each row takes three cycle half-lengths followed by the three line parameters $(a,b,v)$ of Q369. The dimension and size equations are checked by direct substitution. It remains to give $r=3$ for all even $q\ge6$. Indeed every integer at least three is a sum of threes, fours and fives.

### Three units from an arrangement in space

For six symbols take $(a,b,v)=(9,4,2)$ in Q369 and add one free bit. For $q\ge8$ put $a+b+2=3(q-1)$. Start with $b=f+h$ lines in the plane as in Q369, with $f$ horizontal lines, $h$ oblique lines and $u$ selected triple crossings. Their number of regions and number of simple crossings are
$$
 R=b+1+fh+\binom h2-u,\qquad
 C=fh+\binom h2-3u.
$$
Extend these lines vertically to planes. Add $a$ horizontal planes and one tilted plane $z=L(x,y)$ for a generic affine-linear function $L$. Choose its levels transverse to the original lines and its values distinct at all crossings. Choose $v$ horizontal heights equal to its values at $v$ distinct simple crossings. Choose the other heights distinct and avoiding all crossing values. This works for $0\le v\le\min(a,C)$.

Before the tilted plane there are $(a+1)R$ regions. In the tilted plane the original lines reappear along with $a$ parallel level lines, making $R+a(b+1)-v$ regions. Exactly that many old regions split in two, by convexity. Homogenizing and adding the plane at infinity as in Q369 gives
$$
 2\big((a+2)R+a(b+1)-v\big)
$$
balanced patterns with shortest paths that flip just the differing bits. We need this number to equal $q^3$.

For $8\le q<100$ a finite check tries $2\le b\le3(q-1)-3$ and $1\le h<b$. Set $v$ to the least nonnegative residue of $a(b+1)-q^3/2$ modulo $a+2$. This fixes $R$ and then $u$. The function `three` finds parameters satisfying both crossing limits at every such even $q$. For example $q=8$ gives $(a,b,f,h,u,v)=(15,4,1,3,0,6)$.

For $q\ge100$ take $b=q$, $a=2q-5$ and use the same residue $v$. The only way $v>a$ would be if $2q-3$ divided $a(q+1)-q^3/2+1$. Multiplying by 16 and reducing modulo $2q-3$ would then give $2q-3\mid91$, impossible. Set
$$
 R=\frac{q^3/2-a(q+1)+v}{a+2}.
$$
Direct substitution of $0\le v\le a$ gives $q^2/5<R<q^2/3$. Take the smallest $h$ with $b+1+(b-h)h+\binom h2\ge R$. The choice $h=b-1$ suffices. The excess $u$ is less than the last increment $f=b-h$. Since $R\le q+1+qh$, we have $h>q/5-2$ and $\binom h2\ge q$ in this range. Finally $C=R-b-1-2u>2q$. This verifies both crossing limits and finishes the construction.

## Reproduce

Run `python3 -IB verify.py`. It checks the dimension and size arithmetic through $q=2000$, the twenty finite products, the exceptional vectors and a full replay of the authors' 1,024-vertex example at $q=4$. It tests the example's distances from every vertex. The infinite ranges use the proof above. The program does not enumerate the large graphs.
