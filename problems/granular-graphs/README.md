# A classification of granular graphs

**Q376–Q378 · proposed answers to [Hanlon, Moon and Park, §6](https://arxiv.org/pdf/2612.37901v1#page=15).** We work over $\mathbb C$ with finite simple graphs, as in the paper. The tree and cycle arguments are by hand. The general classification also uses finite exact rank calculations. These three questions share one proof.

Imagine marking some edges and some vertices. Each vertex sees a score equal to its own mark, zero or one, plus the number of marked edges incident to it. A move trades two adjacent marked vertices for a mark on their previously unmarked edge. Every score stays the same. Give the moves their exterior algebra signs and take homology. **Granular** means that for each fixed score vector, the surviving classes all have the same number of marked edges. Different score vectors may give different numbers. Zero homology is fine.

For a quick example, join the centers of two three-vertex paths by a new edge. Give every vertex score one. Homology survives with both one and two edges marked, so the graph fails. Subdivide the new edge once and the graph passes for **every** score vector. Subdivide it again and it fails. The paper reports this phenomenon experimentally. Section 4 explains exactly why the middle case works.

## 1. The list

Test connected components separately. A branch vertex has degree at least three. An arm is a path of positive length attached at one end, with all other vertices new. Arms are disjoint except possibly at their roots. Their lengths can always be chosen freely.

**Trees, Q376, Problem 6.1.** Allow at most one branch vertex, or exactly two at distance two. This includes the single vertex. A forest passes precisely when all its components pass.

**Cycles, Q377, Conjecture 6.3.** All cycles pass. Section 5 gives the dimensions in basic weights and a closed formula for the total dimension.

**General graphs, Q378, Problem 6.2.** Every connected granular graph with cycles is obtained from a core below by attaching the indicated arms. The core is what remains after repeatedly deleting leaves. There are no branch vertices off the core.

For a cycle of length $g$, call a vertex with at least one arm a support. Allow any of the following.

* At most one support, with at most three arms.
* Two opposite supports on a square, with at most three arms each.
* One arm at each support, in any positions for $g=3,4$. For $g\ge5$ allow two supports at cyclic distance two. On the hexagon also allow an opposite pair or three alternating supports.

For multiple cycles the entire list is in this table. In every row the empty choice and all subsets of an allowed choice are permitted. Each marked root gets one arm.

| Core | Allowed sets of roots |
|---|---|
| $K_4$, the complete graph on four vertices | Any singleton |
| $F$, a path on four vertices with a fifth vertex adjacent to all four | The fifth vertex alone |
| $S$, a triangle with a different new vertex adjacent to the two ends of each edge | None |
| $T_2$ | One end together with one of the two internal vertices |
| $T_3$ | $\{a,v\},\{b,u\},\{u,v\}$ |
| $T_4$ | The middle of the four-edge path alone |
| $T_k$ for $k\ge5$ | None |

Here $T_k$ consists of three internally disjoint paths of lengths $1,2,k$ between $a,b$. For $k=3$ write the long path $a,u,v,b$. Thus, for example, putting a single arm at the middle of the **two**-edge path in $T_3$ already fails. All choices of vertex names are up to isomorphism.

**Try your own graph.** [classify.py](classify.py) implements just the list. It takes the vertex count and a list of unordered pairs, numbered from zero. This example is the two-center tree with one intervening vertex.

```sh
echo '{"n":7,"edges":[[0,1],[0,2],[0,3],[3,4],[4,5],[4,6]]}' | python3 -IB classify.py
```

It prints `granular`. The separate rank checks below test the list against the original definition.

## 2. Weights, grading and deletion

Write $x_i$ for a vertex, $y_e$ for an oriented edge, and $i_u$ for exterior contraction by the coordinate dual to $x_u$. Multiplication below is exterior multiplication. With each edge oriented from $u$ to $v$ the chain boundary is
$$
 \partial=\sum_{e=uv}y_e\, i_v i_u.
$$
Changing an orientation just negates a generator. A wedge in weight $\mu$ is determined by its edge set $E'$. Include $x_i$ exactly when $\mu_i-\deg_{E'}(i)=1$, and require every such difference to be zero or one. We grade by $j=|E'|$. The usual chain degree is $\sum_i\mu_i-j$ and the differential **increases** $j$ by one.

Components give tensor products over the field. Taking weight zero outside an induced subgraph realizes its complex exactly. In particular granularity is hereditary for induced subgraphs. At a vertex of degree $d$, weight zero deletes the vertex. Weight $d+1$ forces the vertex and all incident edges. Remove those fixed factors, subtract one from each neighbor's weight and shift $j$ by $d$. No differential uses the fixed factors. This leaves just **basic** weights $1\le\mu_i\le\deg(i)$ to check once all proper induced subgraphs pass.

We also use the complementary weight $\deg(i)+1-\mu_i$. The cochain differential is a derivation replacing an edge form by its two vertex forms. It cannot produce the top exterior monomial, since it removes an edge form. Pairing complementary wedge monomials by the coefficient of the top form therefore gives a perfect pairing of complexes in opposite degrees, up to the Leibniz sign. It remains perfect on cohomology by finite-dimensional duality. Thus concentration for a weight is equivalent to concentration for its complement.

By [the paper's Lemma 3.3](https://arxiv.org/pdf/2612.37901v1#page=4), lengthening a pendant edge by one preserves granularity if both the starting graph and its leaf deletion are granular. The second condition follows from the first by heredity. The reverse follows by deleting the new leaf. This proves the assertion about arm lengths.

## 3. Two local changes to a path

**Split a vertex.** A degree-two vertex of weight two can be replaced by two consecutive vertices of weight one, each keeping one old incident edge. This preserves homology in every $j$. In the new complex take the subcomplex where at least one of the two old edges is present. The new middle edge is then absent. If one old edge is present, the unused half of the split vertex takes the place of the old vertex factor. If both are present there is no vertex factor. This identifies the subcomplex with the original complex, signs included. Place the two halves consecutively in the old wedge order, and keep the orientations of the old edges. At most one half occurs, exactly the one needed for a possible next move. In the quotient neither old edge occurs, so the middle edge toggles freely. This gives a contractible two-term factor.

**Insert three vertices.** Replace an edge $ab$ by $a,p,q,r,b$, with all three new weights one. Homology is preserved with $j$ increased by one, whatever the rest of the graph and its weights. Here is a chain map to check this assertion, including signs.

Orient along the path. Call the original edge generator $y$ and the new ones $Y_1,\ldots,Y_4$ in order. Use $p,q,r$ also for the new vertex generators. For old monomials $\omega$ without $y$ put
$$
 \Phi(\omega)=Y_2 r\,\omega+Y_4 p q\, i_b\omega,\qquad
 \Phi(y\omega)=-Y_1Y_4q\,\omega .
$$
The outside boundary commutes with this rule, since it anticommutes with $i_b$ and with odd new prefixes. Locally the $Y_4Y_2 i_b\omega$ and $Y_2Y_4 i_b\omega$ terms cancel. The remaining term is $Y_1Y_4 q\,i_a i_b\omega=\Phi(y\,i_b i_a\omega)$. The local boundary of the second formula vanishes.

Filter by taking terms with at least a given number of edges outside the replacement plus the number of end edges $Y_1,Y_4$ used. On the old side count $y$ twice. This is a finite decreasing filtration and the map respects it. On associated graded pieces only $Y_2,Y_3$ can be added, with zero differential on the old side. Fix the outside edge set.

* With neither end edge, the three internal choices are the empty set and either single middle edge. The empty choice maps to a sum with both coefficients nonzero. Homology is one-dimensional, represented by $Y_2r$.
* With exactly one end edge, the available middle edge toggles freely.
* With both end edges, the unique internal state has factor $Y_1Y_4q$.

In the first and last cases the conditions at $a,b$ are exactly those for $y$ absent and present respectively. Infeasible pieces are simply zero. Thus the leading terms induce isomorphisms on graded-piece homology. Successive long exact sequences for the filtration prove the claim.

**Shortening rule.** For a path of length $L\ge3$ with distinct endpoints and internal vertices of degree two, granularity implies granularity after shortening to any positive length $l\le L$ that keeps the graph simple. For $L\ge l\ge4$ the implication goes both ways.

To see this, take a failing weight on the shorter graph. If some interior vertex has extreme weight, its deletion still fails by Section 2. The resulting two path ends occur as an induced subgraph of the longer graph by deleting a longer middle interval. Otherwise split all internal twos. The expanded length $s$ lies in $[l,2l-1]$, with all internal weights one. Choose $t\in[L,2L-1]$ at least $s$ with the same residue modulo three. Take $s$ itself if possible, else use $L,L+1,L+2$. Inserting triples transfers failure to length $t$. This is an expansion of length $L$ by assigning $t-L$ internal twos.

In the reverse direction, for basic interior coordinates the three lengths $l,l+1,l+2$ supply all residues. Use $t$ itself if it lies in the shorter interval, otherwise remove triples. If an extreme interior coordinate occurs, deletion leaves a path end of positive or zero length at each endpoint. For $l\ge4$ all three patterns that can occur on the longer path are realized by deleting one interior vertex on the shorter one, distinguishing which end is empty. Lengthening the positive ends preserves granularity by Section 2. This proves the reverse implication. Only the forward direction will be used for shortening to one, two or three.

## 4. Trees

The two-center example in the introduction has five edges. With all weights one, edge sets are matchings. There are one, five and four basis elements in grades $0,1,2$. The first map has rank one. The second has rank three. Indeed the four two-edge matchings pair a left and a right leaf edge. Their incidence graph on the four leaf edges is a square. Normalize the first map to the all-ones vector. Each row of the second map then has opposite signs by $\partial^2=0$, so this is the incidence matrix of a connected square, with an extra zero column for the central edge. The two surviving dimensions are both one.

Two branch vertices of a tree at distance one or at least three give an induced path with two extra leaves at each end. The shortening rule reduces any distance at least three to one. Three or more branch vertices cannot all be at pairwise distance two. For any three at distance two their common neighbor is itself a branch vertex adjacent to them. This proves necessity.

For sufficiency, the proposed class is inherited by induced forests. For the two-center case, deleting the middle vertex separates the centers and every other deletion can only lower degrees. Work by induction, so extreme weights can be discarded. One-center trees are covered by [Theorems 3.1 and 3.2 in the paper](https://arxiv.org/pdf/2612.37901v1#page=2). After shortening pendant arms we are left with centers $A,B$ at distance two, with $a,b$ leaves respectively. By complementary weights take the middle vertex to have weight one. All leaf weights are one.

Let $e,f$ indicate use of the two edges of the central path. Only $00,10,01$ are possible. The last two give a subcomplex, a direct sum, with quotient $00$. With the bits fixed, leaf moves at the two centers give a tensor product. We describe one factor.

At center $A$ of weight $m$ put $r=m-e$. Write $V_s$ for the space on the $s$-subsets of its $a$ leaves, zero outside $0\le s\le a$. Leaf moves give
$$
 U_{r-1}\colon V_{r-1}\longrightarrow V_r,\qquad
 S\longmapsto\sum_{i\notin S}(S\cup\{i\}).
$$
These are **unsigned** inclusions up to a common sign. Use one exterior slot for each leaf, containing its vertex or its edge, and put center factors after the slots. Orient each leaf edge towards the center. The sign from removing the leaf is canceled by moving the bracket back to that same slot. Center-edge additions leave all slots unchanged, with a sign independent of the chosen subset. Equivalently, order the factors of each star in its own block and use tensor-product signs between blocks.

Each inclusion has full rank. With subsets orthonormal and $D=U^*$ one counts $DU-UD=(a-2s)I$ on $V_s$ by cancellation of all exchanges of distinct leaves. Taking inner products shows injectivity below the midpoint and, dually, surjectivity for maps landing above the midpoint. Consequently the surviving grade, **including** the bit $e$, is
$$
 \begin{cases}
 m & r<(a+1)/2,\\
 m-1 & r>(a+1)/2 .
 \end{cases}
$$
At equality the map is an isomorphism. The two bits $e=0,1$ therefore give a common grade whenever they both contribute, with just one exception. Call the center critical when $a=2h$ and $m=h+1$. In this case the bit-zero homology is $\ker U_h$, and bit one gives $V_h/\operatorname{im}U_{h-1}$. Adding the edge to the middle induces the identity on representatives up to sign. This is an isomorphism since $\|U_h v\|=\|Dv\|$ in the middle level, hence $\ker U_h=(\operatorname{im} U_{h-1})^\perp$.

If no center is critical the three parts have homology in one common grade whenever nonzero. If only $A$ is critical, the connecting map from $00$ to the $10$ summand is an isomorphism, including when both are zero. Its graph in $10\oplus01$ leaves just the $01$ summand up to isomorphism in the cokernel. If both are critical both projections are isomorphisms, so the connecting map is injective with cokernel in a single grade. The long exact sequence now proves concentration in every case.

## 5. Cycles and their total homology

For a basic weight on $C_n$, split all twos to get the all-ones cycle of length $M=\sum_i\mu_i$. The marked edges form an ordinary matching. Each allowed extension by an edge has coefficient $1$ or $-1$.

For a path of $t$ edges, write $P(t)$ for this all-ones complex. The empty matching is included. At $t=0,1,2$ the outcomes are respectively rank one at grade zero, zero homology and rank one at grade one. For $t\ge3$ take the subcomplex where the second edge is marked. This forbids the first and third edges, leaving $P(t-3)$ shifted by one and some fixed factors. In the quotient the first edge toggles freely. Thus $P(t)$ is acyclic for $t\equiv1\pmod3$ and otherwise has rank one at $\lceil t/3\rceil$.

In the cycle take the subcomplex where a specified edge occurs. It gives $P(M-3)$ shifted by one, with quotient $P(M-1)$. Any nonzero contributions are in the same grade, so they add. This gives
$$
  j=\left\lfloor\frac{M+1}{3}\right\rfloor,\qquad
  \dim H_\mu=1+\mathbf 1_{3\mid M}.
$$
Nonbasic weights reduce to paths, whose components are covered by Section 4. This proves the cycle conjecture.

**A consequence.** With no weight restriction, the sum of the Betti numbers of a cycle is
$$
 (1+\sqrt5)^n+(1-\sqrt5)^n+2^n
 -2\frac{2^n+2(-1)^n}{3}.
$$
For example this gives $36,116,364,1172$ at lengths three through six.

To check the formula, let $T_m[p,q]=(-1)^q$ if $m-p-q\in\{0,1\}$ and zero otherwise, with $p,q$ the incoming and outgoing edge bits at a vertex. The trace $z_\mu=\operatorname{tr}\prod_i T_{\mu_i}$ is the alternating sum by edge grade, since the bits match around the cycle. Granularity gives dimension $|z_\mu|$. Here
$$
 T_0=\operatorname{diag}(1,0),\qquad
 T_1=A=\begin{pmatrix}1&-1\\1&0\end{pmatrix},\qquad
 T_2=A^2,\qquad T_3=\operatorname{diag}(0,-1).
$$
Since $A^3=-I$, every power has entries in $\{0,\pm1\}$. If a rank-one factor occurs, the trace is, up to sign, a product of such entries. The only difference between $z_\mu^2$ and $|z_\mu|$ comes from basic words with $3\mid M$. There are $(2^n+2(-1)^n)/3$ of these by filtering $(x+x^2)^n$ at the three cube roots of unity, and the difference is two on each.

Finally $\sum_\mu z_\mu^2$ is the trace of the $n$th power of $\sum_{m=0}^3 T_m\otimes T_m$. The latter matrix is
$$
 \begin{pmatrix}
 2&-1&-1&2\\
 1&0&-2&1\\
 1&-2&0&1\\
 2&-1&-1&2
 \end{pmatrix}
$$
with characteristic polynomial $x(x-2)(x^2-2x-4)$. Taking power sums and subtracting the difference proves the formula.

## 6. Isolating the cyclic part

The rest of the proof uses the finite tests in Section 9. Their labels are given so the checks can be located directly.

Suppose a connected granular graph has a cycle. Recall that a cyclic block is a maximal 2-connected subgraph. Such blocks are induced, meet in at most a cut vertex and are joined along the block-cut tree. If there are two, take the connecting path between them, possibly of length zero. At each end take a shortest cycle within that block through the specified vertex. It is chordless, since a chord would give a shorter cycle through that vertex. Choose the connecting path shortest as well. The union is induced. Any further edge joining the path to a different vertex of an end block, or joining the blocks across the path, would contradict the block separation.

Shorten each cycle to a triangle by keeping one edge at the distinguished vertex and shortening the other route to length two. Shorten a positive connecting length to one if it is one, otherwise to two. All three results fail (`meeting`, `joined1`, `joined2`). Thus there is only one cyclic block, and the rest consists of attached trees.

An off-block branch vertex also gives a forbidden induced subgraph. Take the nearest such vertex along its attached tree, the path to the block, two children, and a shortest cycle through the attachment point within the block. The same shortenings produce `fork1` or `fork2`. This proves that only arms can be attached. Shorten each to a leaf.

## 7. One cycle with leaves

Use a digit at each cycle vertex for its number of leaves. Deleting leaves gives any smaller counts. Four at one vertex fail, by shortening the cycle to a triangle and using `C400`. Three at one vertex work for every length. For basic weights, split the twos away from that vertex. The resulting cycle has length at least three with all other cycle weights one. The three lengths $3,4,5$ arise by splitting zero, one or two vertices of `C300`. Adding triples covers all greater lengths. For nonbasic weights, deleting a cycle vertex leaves a forest with at most one branch per component. Deleting a leaf reduces the count. This proves the claim by induction on the number of leaves, starting with Section 5.

Consider at least two supports.

* For a triangle, a double support and another support fail by `C210`. All single choices are covered by `C111`.
* For a square, a double support adjacent to another support fails. Delete the other cycle neighbor of the double support to get two adjacent branch vertices in a tree. This leaves just the choices covered by `C1111` and `C3030`.
* For $g\ge5$, consider two supports with one arc of length $d$ and the other of length at least four. Delete the internal vertices of the latter arc except for the first and last. Each support now has a leaf from that arc and one extra leaf, so Section 4 forces $d=2$. Applying this to a shortest arc leaves only distance two and the opposite pair on the hexagon. Three supports must alternate on a hexagon. Indeed for $g\ge7$ the two vertices at distance two from a fixed one are too far apart from each other, on a pentagon they are adjacent, and a hexagon permits no adjacent pair.
* A double support at distance two from another fails. Keep just the required leaves and shorten the other arc to length three to get `C20100`. For opposite supports on the hexagon, a double support also fails. Remove its neighbor on one arc. Both supports still branch and are now at distance three in a tree.

The opposite pair and alternating triple pass by `C100100` and `C101010`. For a single leaf at each of two supports at distance two, the long arc has at least three edges. The basic case reduces to `C10100` by the same split and triple argument, using lengths $3,4,5$ on that arc. Deleting a leaf leaves one support. Deleting a cycle vertex leaves at most one branch per component or two joined by the intact two-edge route. This covers all nonbasic weights.

## 8. Blocks with multiple cycles

First determine the block by itself. We use induction on the number of vertices of a connected granular graph of minimum degree at least two. Section 6 makes it a single block, since it cannot have an attached arm. The cycle case is already known. We show that all other possibilities are $K_4,F,S$ and $T_k$.

**Minimum degree at least three.** Delete a vertex of minimum degree $\delta$. The remaining graph is connected by 2-connectivity and still has minimum degree at least two. By induction it is one of the stated cores. If it has any degree-two vertices then $\delta=3$ and all of them must be among the three neighbors of the deleted vertex. This leaves only a triangle, $T_2,T_3,F,S$. If it has none only $K_4$ remains. Add the vertex back in every way of degree at least three for which it is a minimum-degree vertex. Of these 13 labelled cases only the extension of a triangle to $K_4$ passes (`vertex`).

**A degree-two vertex.** Follow its chain in both directions to branch vertices. Since the block is 2-connected and is not a cycle the ends are distinct. Removing the interior of the chain leaves a connected graph $H$ of minimum degree two or more. In fact a cycle through an edge of the chain provides an alternate route, and the two ends lose only one edge each. Apply the induction hypothesis to $H$. The original block is recovered by adding a path of length at least two with fresh interior, called an ear.

If $H$ is a cycle, the block consists of three paths between two vertices. Sort their lengths after replacing each length greater than three by three. Simplicity permits at most one length one. Of the seven triples, exactly $(1,2,2)$ and $(1,2,3)$ pass (`paths`). Hence the original block must be $T_k$. These all work. The tests cover $T_2,T_3$, and $T_4$ is an induced subgraph of the passing `leafT4-4`. The two-way rule in Section 3 applies to every $k\ge4$.

If $H$ is $K_4,F,S$ or $T_k$, shorten the new ear to two if its length is two, otherwise to three. In $T_k$, the two ear endpoints can cut the long path into at most three segments. Shorten each segment longer than three to three. Its interior has degree two even after the ear was added. The resulting long path has length at most nine. This gives a finite list with no symmetry assumptions.

* Take $K_4,F,S$ and $T_k$ for $2\le k\le9$.
* Choose **every** unordered pair of different vertices. In $T_k$ retain the pair only if all resulting segments of the long path have lengths at most three.
* For each pair try both ear lengths two and three.

Among these 182 labelled cases, five pass (`ear`). Four add a two-edge path from one end of $T_2$ to an internal vertex, giving $F$. One adds a two-edge path between the two inner vertices of the four-vertex path of $F$, giving $S$. In all five cases the original ear has length two and no segment could have been shortened, since shortening would have left a length three. Thus the survivors are exactly as claimed.

**Attach arms.** Try one leaf at every vertex of $K_4,F,S,T_2,\ldots,T_6$. These 45 tests (`leaf`) give the singletons in Section 1. Larger $T_k$ cannot take any leaf. If the attachment is away from the interior of the long path, shorten that path to length five. If it is internal, shorten each of its two pieces longer than three to three. The new length is between four and six. When it is four, the attachment splits the path into one and three, whereas only two and two passes for $T_4$. All lengths five and six fail.

Finally test pairs with repetition among allowed singletons. Exactly the seven pairs listed for $T_2,T_3$ pass out of 32 tests (`pair`). No triple has all of its two-element subchoices allowed. Any larger choice would contain a forbidden pair. Conversely, the positive tests and pendant extension realize every listed choice. This completes the classification.

## 9. Reproducible finite part

Save [verify.py](verify.py), [classify.py](classify.py), [dual.py](dual.py) and [witnesses.txt](witnesses.txt) together. Use Python 3.10 or newer with assertions enabled. No packages or network access are needed.

```sh
python3 -IB verify.py
python3 -IB dual.py
```

The function `trials` spells out the small cases used in Sections 6–8. The counts include symmetric placements. They are checks within a proof, not additional research questions.

| Family | Cases | Pass |
|---|---:|---:|
| Fork, meeting or joined cycles | 5 | 0 |
| One cycle with leaves | 10 | 7 |
| Three paths | 7 | 2 |
| Add a minimum-degree vertex | 13 | 1 |
| Add an ear | 182 | 5 |
| Single leaf | 45 | 14 |
| Leaf pair | 32 | 7 |
| Total | 294 | 36 |

For each negative case the text file gives its name, one digit of weight per vertex starting with vertex zero, and the nonzero dimensions by edge grade. For example `meeting 31111 2=1,3=1` means that two triangles meeting at vertex zero fail at weight three on that vertex and one elsewhere. Grades two and three each have dimension one. A zero digit can exhibit failure on an induced subgraph.

The first program groups wedges by weight and checks $\partial^2=0$. It computes ranks by fraction-free elimination over the integers. On the 36 positive cases it checks 9,502 realizable basic fibers across the induced graphs after removing duplicate edge lists. Section 2 explains why this suffices. It also checks the cycle formulas directly over every realizable weight through length eight, the range the paper reports testing for granularity.

The second program shares the graph descriptions and witness data. It separately builds the **dual** differential by replacing an edge form with its two vertex forms, in a different basis order. It checks all 1,756,672 exterior basis monomials of the positive cases, including extreme weights, and recomputes all 258 negative weights by rational elimination. Both programs are finite checks. The reductions to these cases are mathematical arguments, with no claim of formal verification or priority.

**Optional census.** [census.py](census.py) uses `pynauty` 2.8.8.1 for isomorphism only. With that package installed run `python3 -IB census.py`. It constructs each connected granular graph up to ten vertices by adding one vertex with a nonempty neighborhood to an earlier survivor. Every connected graph with at least two vertices has a vertex whose removal keeps it connected, for instance a leaf of a spanning tree. Heredity therefore ensures coverage. Acceptance uses the vertex deletions and direct basic rank calculations, independently of the list. The structural classifier agrees on all 71,010 extensions, counting repeated isomorphism types. The numbers of connected survivors up to isomorphism at orders one through ten are $1,1,2,6,13,25,40,62,94,137$. This regression is optional and plays no role in the proof.
