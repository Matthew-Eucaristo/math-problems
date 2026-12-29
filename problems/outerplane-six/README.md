# Six is the sharp constant for outerplanar B-coloring

Color the edges so incident edges differ and every four-cycle uses four distinct colors. Write $q_B(G)$ for the least number of colors needed. An outerplanar graph can be drawn without crossings with every vertex on the outer face.

[Martin, Ruszinkó and Sárközy, after Theorem 2](https://arxiv.org/pdf/2610.37497v1#page=2), ask whether $q_B(G)\le\max\{\Delta,5\}$ for every outerplanar graph of maximum degree $\Delta$. [Vuolo, §4.2](https://arxiv.org/pdf/2608.09787v1#page=5), explicitly asks which of five and six works best.

**Answer.** The sharp bound is
$$q_B(G)\le\max\{\Delta,6\}.$$
A 13-vertex graph of degree five needs six colors. The obstruction has a short proof below. Finite certificates establish the upper bound for arbitrary graph orders at palettes of size six through eight. Theorem 2 in the first source gives the bound for $\Delta\ge9$.

There is a difference between the sources on the upper bound. Vuolo credits a bound with constant six to Martin and coauthors and equality for $\Delta\ge7$ to Kong, Wang and Zheng. The linked October version of Martin et al. prints nine. We give the finite checks below to avoid relying on the discrepancy. The lower bound is what decides the choice of constant.

## The obstruction

Use a central square $A,B,C,D$ in this order. Outside it attach three pieces.

- On $AB$ take the boundary path $A,1,2,3,B$. Add spokes from $A$ to 2 and 3.
- On $BC$ take $B,5,6,7,C$. Add edges $B6$ and $6C$.
- On $CD$ take $C,9,10,11,D$. Add spokes from $D$ to 9 and 10.

Thus $A,B,C,D$ have indices $0,4,8,12$. Keep all four square edges. The drawing in this cyclic order is outerplanar. It has 22 edges and maximum degree five.

**Five colors are impossible.** Two triangles sharing an edge use all five colors on their union. The four outside edges form a four-cycle and the shared edge touches all four.

Apply this observation twice on the $AB$ side. The triangles $A12,A23$ use all five colors, as do $A23,A3B$. Hence the colors on $A1,12$ equal the colors on $AB,3B$ as unordered pairs. Since $A1$ and $AB$ meet, $3B$ has the color of $A1$. Both $AB$ and $3B$ therefore avoid the color of $AD$. By reflection, $CD$ and $C9$ avoid it too.

Now look at the central triangle $B6C$ of the middle piece. Each of its two attached ears uses the two remaining colors. The two ear edges at 6 must differ. Consequently the ear edges at $B$ and $C$ differ too. Between them the three middle-piece edges at $B$ and the three at $C$ see all five colors, sharing only the color of $BC$.

Both vertices have degree five. Therefore the two other edges at $B$ and the two other edges at $C$ use all four colors except that of $BC$. But those four edges were just shown to avoid the color of $AD$, which differs from $BC$ on the central square. This is a contradiction.

**Six colors suffice on this graph.** In the [edge order of the program](verify.py), starting with the twelve successive boundary edges $01,12,\ldots,11\text{–}12$, the colors are

`4 1 5 3 4 3 4 3 4 3 2 4 | 3 0 2 1 2 1 0 2 0 1`.

The ten edges after the divider are $AD,A2,A3,AB,B6,6C,BC,CD,9D,10D$. Colors are numbered from zero. All seven four-cycles are rainbow.

## Why the upper check applies to every size

At a cut vertex combine colorings of the parts by permuting their palettes so incident colors are disjoint there. This is possible since the total degree is within the palette, and a simple cycle lies in a single block. Bridges need just one color. It suffices to treat two-connected outerplanar graphs. Their outer boundary is a cycle through every vertex, with a dissection by noncrossing chords. Indeed a repeated vertex on this boundary would separate the graph.

Root the dissection on a boundary edge. Its inner face consists of that edge and a chain of $m\ge2$ sides. Each side is either a bare edge or a smaller dissection rooted at that side. Adjacent children share only their joining vertex and all other children are disjoint. Any four-cycle in a dissection is a quadrilateral face or the boundary of two adjacent triangles. No vertex can be strictly inside the cycle and the two diagonals cannot both be present.

### What one child promises

Fix a palette of size $k\in\{6,7,8\}$. A child used in a larger face has both endpoint degrees at most $k-1$. Let $L,R$ be its two sets of incident colors, of sizes $a,b$, including the root color $c$. A bare edge has $a=b=1$. Otherwise $a,b\ge2$. If a triangle touches the root inside the child, mark its other two colors $i\in L$ and $j\in R$ in endpoint order. For a nontriangular face we may designate any distinct dummy marks in those sets different from $c$ and impose the same restrictions. This only makes the construction more demanding.

For given degrees and palette size encode a state by
$$10|L\cap R|+[i\in R]+2[j\in L].$$
Brackets mean one for true and zero for false. The bare edge has code 10 without marks. This information, with $c,i,j$ distinct, determines the entire pattern up to a permutation of colors. After identifying the distinguished colors, the four membership regions have determined sizes.

Each row of [profiles.txt](profiles.txt) gives $k,a,b$ followed by **all the states promised by our induction** for every child of these degrees. There may be more possibilities in an actual graph. For example `6 2 4 10 21` promises both overlap one with neither mark shared and overlap two with the left mark shared. We can realize any prescribed names within a promised state by a single permutation. The bare edge starts the induction.

### Check the transitions

For each list of child degrees the two degrees meeting at each joint must sum to at most $k$. At that joint we require the incident color sets to be disjoint. Adding the closing edge raises both outside degrees by one. When either reaches $k$ we only need a coloring, since the result cannot be a child again. Otherwise the checks must produce **every** promised output state.

1. **Triangle.** Give the closing edge color 0 and the two child roots colors 1 and 2. Neither outside endpoint may already use 0. Marks of a triangular child must avoid 0 and the other child's root color. This checks precisely the extra four-cycle across that side. We impose it also on dummy marks. The output marks are 1 and 2.
2. **Quadrilateral.** Use colors 0,1,2,3 around it. Again 0 must be absent at both outside endpoints before closure. Only the output intersection size matters, because this face has no genuine marks and the dummy marks may be chosen after permuting the endpoint sets.
3. **Longer face.** With no condition except properness at the joins, every open chain of three sides realizes arbitrary prescribed outside color sets of its required sizes. This is a finite check for the tables. In the Python check, for each endpoint degree pair of a two-side chain intersect the attainable overlap sizes over all compatible decompositions. Use those guaranteed overlaps to add the third side. For sizes $a,b$ every overlap from $\max(0,a+b-k)$ to $\min(a,b)$ occurs. Simultaneous renaming gives the asserted arbitrary sets.

The last property persists after appending a side. Color the last child to give the prescribed right set. At the join choose a disjoint set of the necessary size. The preceding chain realizes this join set along with the prescribed left set. Thus for $m\ge4$ one can freely prescribe the outside sets missing color 0 and then close with 0. This proves all promises at once. No extra four-cycle can cross a face of length at least five.

Here are the finite counts. A triple means a choice of the three pairs of child degrees.

| Colors | Promised states | Triangle joins | Compatible triples |
| ---: | ---: | ---: | ---: |
| 6 | 38 | 129 | 1,073 |
| 7 | 105 | 301 | 3,701 |
| 8 | 181 | 613 | 10,585 |

The [Python checker](verify.py) enumerates the color sets as masks and checks the required inclusions. The [C++ checker](independent.cpp) builds one representative per state and expands it by every palette permutation. It composes Boolean relations by joining disjoint palettes. For open triples it checks every endpoint pair of sets directly. Both implementations include the cases where a degree reaches $k$. The finite checks and the induction prove the upper bound without a limit on the number of vertices.

## Minimality and reproduction

Run these commands in this directory. Python 3.10 or later and a C++17 compiler suffice.

```sh
python3 -IB verify.py
python3 -IB independent.py
g++ -std=c++17 -O2 -Wall -Wextra -pedantic independent.cpp -o /tmp/outer-check
/tmp/outer-check
g++ -std=c++17 -O3 -Wall -Wextra -pedantic minimal.cpp -o /tmp/outer-min
/tmp/outer-min
```

The [direct search](independent.py) checks the lower witness from its triangles by constructing all conflicts. With five colors it exhausts 380 search nodes up to color renaming. Deleting any one edge permits five colors.

A separate [minimality check](minimal.cpp) starts with the outer cycle and tries each increasing list of noncrossing diagonals respecting maximum degree five. It directly tests five-colorability of the edge-conflict graph. At a search node it may try all used colors and one new color, since unused names are interchangeable. Across orders 3 through 13 it checks 1,766,810 dissections on fixed cyclic positions. None through order 12 fail. At order 13 precisely the 13 distinct rotations and reflections of the example fail. By the cut-vertex reduction and the upper bound above, the example is therefore the unique smallest obstruction to constant five up to isomorphism.

These are finite reproducible computations accompanying a mathematical argument. No proof-assistant verification or priority claim is made.
