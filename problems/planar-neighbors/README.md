# Ten is the sharp neighbor cutoff for three planar configurations

[Question 21 of Martin, Ruszinkó and Sárközy](https://arxiv.org/pdf/2610.37497v1#page=20) asks for a constant $c$ guaranteeing one of three configurations in every finite simple planar graph of minimum degree at least three.

**Answer.** The least constant is $c=10$. Some vertex has degree

- three with at least one neighbor of degree at most ten,
- four with at least two such neighbors, or
- five with at least four such neighbors.

At minimum degree five the last conclusion is already the Jendrol’–Madaras result recorded as [Theorem 4 in Li, Rao and Wang](https://arxiv.org/pdf/1706.02476v2#page=2). For minimum degree three, [Theorem 11 of the question paper](https://arxiv.org/pdf/2610.37497v1#page=9) quotes a Borodin–Ivanova result with three bounded neighbors in its degree-five cases. Here we prove the requested simultaneous alternatives.

## A graph showing that nine cannot suffice

Place a new vertex in each triangular face of the icosahedron and join it to the three corners. The 12 old vertices now have degree ten. Every new vertex has degree three with all its neighbors of degree ten. There are no vertices of degrees four and five. This gives the lower bound, with 32 vertices and 90 edges.

## Give each low vertex exactly what it needs

Work in one connected component drawn on the sphere. Call vertices of degree at least eleven **high**. Suppose all three conclusions fail. Then every vertex of degree three, four or five has at least three, three or two high neighbors respectively.

Use integer units. A vertex of degree $d$ starts with $2(d-6)$ units, and a face of boundary length $r$ starts with $4(r-3)$. Euler's formula gives
$$\sum_v 2(d(v)-6)+\sum_f 4(r(f)-3)=-24.$$
Lengths count sides with multiplicity, even at bridges. Simplicity and minimum degree at least three ensure length at least three. We will finish with every balance nonnegative, a contradiction.

Around each low vertex use the cyclic order of its neighbors.

| Degree | Requests to high neighbors | Total |
| --- | --- | ---: |
| 3 | Two units from each | 6 |
| 4 with four high neighbors | One from each | 4 |
| 4 with three high neighbors | Two from the middle of the three consecutive high neighbors, one from each of the others | 4 |
| 5 | One from each of two high neighbors, choosing a consecutive pair whenever available | 2 |

Vertices of degree six through ten ask nothing. The requested totals pay the exact deficits. Two facts about this choice will matter.

1. A high neighbor asked for two units has another high neighbor on **both** sides of its position around the requesting vertex.
2. A high neighbor asked for one unit has a high neighbor immediately next to its position, except possibly at a degree-five vertex having exactly two nonconsecutive high neighbors. Three high positions on a five-cycle would include a consecutive pair.

## Pay for requests around a high vertex

At a high vertex $v$ of degree $d$, let $a$ count its neighbors asking for two units, $b$ those asking for one, $e$ its high neighbors, and $z$ the remaining zero requests. The amount missing after payment is
$$2a+b-2(d-6)=a-e-z+12-d.$$
Only a positive amount needs to be taken from faces.

Each of the $a$ neighbors has two sides at its position around $v$. Call a side exposed if the next position on that side is not high. An exposed side is on a nontriangular face. Indeed a triangle there would put a nonhigh neighbor immediately next to $v$ around a vertex asking it for two, contradicting Fact 1. There are at least $2a-2e$ exposed sides, since each high position covers at most two.

If $a>e$, then $2(a-e)\ge a-e+1$, enough even at degree eleven. Take at most one unit from each exposed side. If $a<e$, no payment is needed. If $a=e$ we can need one unit only at $d=11$ and $z=0$. For $a=e>0$, absence of exposed sides would imply that every two-unit position is flanked by high positions and conversely, by equal counts. The whole ring would alternate, impossible at odd degree. One exposed side therefore suffices.

## The exceptional ring of eleven

The only remaining deficit is one unit at a high vertex $v$ of degree eleven whose neighbors all ask for one. In particular it has no high neighbor.

If some requesting neighbor $u$ has a high vertex next to $v$ in the cyclic order around $u$, the face in that corner cannot be triangular. A triangle would make two high vertices adjacent at $v$. Take one unit on the side $uv$ of that face.

Otherwise, by Fact 2 every neighbor $u$ of $v$ has degree five and exactly two nonconsecutive high neighbors, $v$ and $w$. In the five positions around $u$ there is a unique short arc $v,x,w$ through one intermediate neighbor $x$. If either corner $vux$ or $xuw$ is on a nontriangular face, take one unit on the corresponding side $uv$ or $uw$. The latter payment goes to $v$ even though the side ends at $w$.

If both corners are triangular for every $u$, then $x$ is another neighbor of $v$, also adjacent to $w$. Around $x$ the two triangles give the short arc $v,u,w$. Thus the rule pairing $u$ with $x$ pairs back to $u$. This would partition eleven neighbors into pairs. Hence a required nontriangular face always exists.

## No face pays more than it has

We charged only sides with one high and one nonhigh endpoint. Treat each side occurrence of a face separately. A side can pay once to its own high endpoint. It can pay once more only by the short-arc rule at a degree-five vertex $u$ with exactly two nonconsecutive high neighbors. There is only one other high endpoint to pay, and in this case the other side of the corner at $u$ leads to a nonhigh vertex.

A face of length $r\ge6$ can therefore pay at most $2r\le4(r-3)$. At length five there are at most four mixed sides on a cyclic binary word, so eight units suffice. At length four there are at most two mixed sides unless all four alternate. In the alternating case both sides at each nonhigh corner lead to high vertices, ruling out any second payment. Thus four units suffice. Triangles pay nothing.

This accounts for every transfer and proves the upper bound. Together with the subdivided icosahedron it proves sharpness.

## Consequence for coloring edges

The source explains why it wants this configuration. A B-coloring is proper on edges and makes every four-cycle rainbow. The argument gives a bound of $\max(2\Delta+3,27)$ even with a separate list of that size on each edge. We include the deduction to distinguish the structural question from the already known $2\Delta$ bound at high maximum degree for ordinary colorings.

Use induction on vertices, with $\Delta$ kept as an upper bound. Delete a vertex of degree at most two if available, otherwise a vertex given by the theorem, and color the remaining graph. A four-cycle through the deleted vertex has two old edges and these are adjacent, so no conflict arises between old edges. Reinsert the edges one at a time.

For an edge joining degrees $d,m\ge2$, [Lemma 10 in the source](https://arxiv.org/pdf/2610.37497v1#page=8) bounds all conflicts by $2d+2m+\lfloor\min(d,m)/2\rfloor-6$. At a leaf use the other degree minus one. A degree-two or degree-three center therefore causes no difficulty. At degree four color the two unrestricted edges first. At least two other incident edges remain uncolored during those choices, leaving at most $2\Delta+2$ colored conflicts each. The two remaining edges have at most 24 conflicts each. At degree five color the single unrestricted edge first. It has at most $2\Delta+6-4=2\Delta+2$ colored conflicts. Each remaining edge has at most 26 conflicts. This proves the list bound.

For comparison, [Hu, Kong and Xue](https://arxiv.org/pdf/2612.08750v1#page=2) prove the ordinary bound $2\Delta+4$ at every degree, and [Vuolo, Theorem 1](https://arxiv.org/pdf/2608.09787v1#page=2) records the Kong–Wang–Zheng ordinary bound $2\Delta$ for $\Delta\ge38$.

## Reproduction

Run `python3 -IB verify.py` and `python3 -IB independent.py`. The [local tests](verify.py) check 32 low-vertex rotations, all 708,588 words at high degrees 11 and 12 with zero requests relaxed to one except at high neighbors, 496 facial words and the list counts through degree 100. The [second program](independent.py) builds the example from exact icosahedron coordinates, checks vertex links and Euler characteristic, computes closed-word minima independently and checks all 2,048 candidate adjacent pairings of the exceptional ring. Neither search is needed to pass from the local proof to arbitrary order. The proof has not been formalized.
