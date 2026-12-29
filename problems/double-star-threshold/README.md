# The first balanced exception has six leaves on each side

**Q382 · proposed computer-assisted answer to [Khamseh and Safareh, Problem 9.1](https://arxiv.org/pdf/2612.18292v1#page=7).** Take two adjacent centers and attach $a$ private leaves to each. Let $R(a)$ be the smallest $n$ such that every three-edge-coloring of $K_n$ contains this double star using at most two colors. We propose

$$
 R(a)=2a+2\quad(1\le a\le5),\qquad R(a)>2a+2\quad(a\ge6).
$$

The paper gives the equality at one and the strict inequality at 10, 15 and every $a\ge28$. This would settle the remaining equality decisions and locate the first exception. The construction for all large orders is elementary. We also propose exact values 15, 18, 20 and 22 at six through nine leaves per side. The small orders use finite exclusions.

## Why a missing color matters

Work on exactly $n=2a+2$ vertices. Call a coloring bad when it avoids the desired copy. In color $c$ call a vertex heavy if it has at least $a+1$ incident edges of color $c$, and light otherwise. A vertex can be heavy in at most one color.

By [Lemma 2.2](https://arxiv.org/pdf/2612.18292v1#page=2), a coloring is bad exactly when every pair of light vertices in each color $c$ is joined in that color or has a common neighbor in that color.

Indeed if the centers are light and their edge misses $c$, each can take at least $a$ leaves. Together they must cover every other vertex. The only obstruction is a vertex joined to both centers in color $c$. Without such an obstruction, assign the leaves with only one possible center first, then fill any vacancies with the flexible leaves.

## A 13-point construction

Label the vertices modulo 13. Color each pair by its smaller circular distance.

| Distance | 1 or 5 | 2 or 3 | 4 or 6 |
|---|---|---|---|
| Color | red | blue | gold |

Every pair is at distance at most two in the red graph. Indeed two red steps reach the remaining distances, since $1+1=2$, $5+5\equiv-3$, $5-1=4$ and $5+1=6$. Multiplication by 2 and by 4 give the other colors.

For any order at least 13 give each label at least one representative. Use the rule between distinct labels and color edges within a label arbitrarily. Two representatives of the same label have common neighbors in all three colors. For distinct labels, every color missing from the edge supplies a common neighbor via the original rule. Thus for every $a\ge6$ this works on $2a+2$ vertices. For $a=6$ just duplicate zero once.

## The finite exclusion

The following searches find no bad coloring at orders 6, 8, 10, 12. The order bound and [Theorem 3.1](https://arxiv.org/pdf/2612.18292v1#page=2) at $a=1$ finish the argument. The numbers in the next table count search inputs, including possible isomorphic repeats.

| Order | Nonempty heavy profiles in C++ | Maximum-degree root cases in SAT | All-light first colors in C++ | All-light first colors in SAT |
|---|---|---|---|---|
| 6 | 22 | 4 | 0 | 0 |
| 8 | 40 | 6 | 0 | 0 |
| 10 | 66 | 9 | 1 | 1 |
| 12 | 101 | 12 | 58 | 143 |

### A common symmetry argument

After fixing any ordered groups of interchangeable vertices, choose the lexicographically least upper triangle of the edge-color matrix, read row by row, among permutations within groups. Compare the rows of two vertices $i<j$ in one group, skipping columns $i,j$. The first different column must have a smaller entry in row $i$. Otherwise interchanging the two labels decreases the upper triangle. This holds even if the first different column precedes $i$, since the earlier row then changes first at column $i$.

This necessary comparison can be used between consecutive rows. It also means that vertices with identical earlier columns inside a group must receive nondecreasing colors in the current row. Reverse both orders for the lexicographically greatest matrix. No uniqueness of representatives is needed.

### All vertices light in all colors

Each color graph has diameter at most two and maximum degree at most $a$. In such a graph the degrees of the neighbors of any vertex sum to at least $n-1$ by counting paths of length one and two. Thus every degree is at least three, already impossible at orders 6 and 8.

At 10 vertices each graph is cubic. At 12 vertices the sparsest color has at most 22 edges. [light.cpp](light.cpp) generates all possibilities for this graph with degrees 3, 4, 5 in nonincreasing order, using the greatest upper triangle convention within equal degrees. At row $i$ it chooses exactly the required number of later neighbors. It cannot use a vertex with no remaining degree, and must use one needing all remaining slots. It checks the degree sum just proved and distance two to each earlier vertex. These are exact checks of every distance when the last row is reached.

At order 12 there are no candidates below 21 edges, three with 21 and 55 with 22. Consequently the second sparsest color also has at most 22 edges, since $21+23+23>66$. Enumerate all unordered pairs of candidates, allowing repeats. Place the second by all bijections avoiding first-color edges and leaving at least degree three for the third color at every vertex. Swapping the two graphs inverts a bijection, so one direction suffices. None of the 2,880 placements at order 10 or 8,303,392 at order 12 leaves a graph of diameter at most two. Even allowing a third color of higher maximum degree gives no survivor.

### Some vertex heavy

[heavy.cpp](heavy.cpp) sorts the sizes of the three heavy sets and assigns the remaining vertices to a fourth group. It enumerates each partition of each row's later vertices into three neighbor sets, checking degrees, lexicographic order within groups and coverage of each earlier light vertex. The following necessary conditions save time. All apply separately to each color.

1. Initially a heavy degree is in $[a+1,n-1]$, a light one in $[0,a]$. Their sum at a vertex is $n-1$. For a light vertex, a neighbor of degree $d$ reaches at most $d-1$ other vertices, plus itself if light. Take these capacities at the current upper bounds in decreasing order. The number needed to reach all other light vertices is a lower bound on its degree. Iterate the bounds until stable.
2. From a completed light vertex, discard the targets already adjacent or covered through a completed neighbor. Each remaining target must be reached through a later neighbor. An earlier target's row is known, so it must meet that set of later neighbors. To cover later targets the total unused degree capacity there must suffice. If that total exceeds demand by $s$, each such neighbor must reach at least its degree upper bound minus $s$ in final degree.
3. A later light vertex may still have to hit several earlier neighborhoods. Each required set must be nonempty on the remaining vertices. At least one new edge is needed when there is an unmet requirement, and at least two if the required sets have empty intersection. Combine these lower bounds with the existing degree bounds and the number of remaining slots.
4. Among remaining vertices, let $h$ be the number heavy in this color. Their remaining demand in the color is at most $h(h-1)$ plus the supply from the remaining light vertices. Across colors, each remaining edge can satisfy at most one heavy demand unless both endpoints belong to the same heavy set. The possible second contributions are bounded by the sum of $\binom h2$.

The recursion stops with an error if a coloring survives. The initial bounds remove all profiles at 6 and 8. The search visits 24,086 nodes at 10 and 245,486,044 at 12. In particular, none of the pruning rules assumes that a heavy vertex obeys the distance condition in its heavy color.

## Independent SAT check

[independent.py](independent.py) has a different split. If the maximum color degree $D$ anywhere is at least $a+1$, put one vertex achieving it first. Its degree triple can be ordered $(D,j,n-1-D-j)$ with $j\ge n-1-D-j$. Fix the colors in its row in blocks of these lengths and use the least upper triangle convention within each block. For every pair and color require at least one of the edge itself, a heavy endpoint or a two-edge path. A heavy flag implies degree at least $a+1$. A path flag implies both edges. One-way implications suffice because a valid coloring can set all flags truthfully.

In the all-light case the SAT program uses increasing degrees and a least triangle, with comparisons for every equal-degree pair. It enumerates one sparse color by blocking each entire edge assignment. For each candidate it asks directly for a completion into the other two colors. It needs neither the 21-edge lower bound nor bijection counting. No completion exists. The different candidate counts are expected under the two labeling conventions.

## How far beyond the order bound?

We obtain four exact values in addition to the threshold.

| $a$ | 6 | 7 | 8 | 9 |
|---|---|---|---|---|
| Proposed $R(a)$ | 15 | 18 | 20 | 22 |

At six the construction above gives the lower bound. At seven, eight and nine use [the 16-point construction in Q383, Section 2](../double-star-growth/README.md), with at least one representative of each point. It gives two common neighbors in each missing color at orders 17, 19 and 21.

For the upper bounds put $n$ equal to the proposed answer, $N=n-1$ and $L=N-2a$. In this part a vertex is heavy in color $i$ at degree at least $N-a$. For two light vertices with a non-$i$ edge, badness requires at least $L$ common neighbors in $i$. This is the same union-of-leaves test with $L-1$ unused positions allowed.

### The all-light case by hand

At a vertex with two color degrees $b,c$, consider the edges between these two neighbor sets. Every vertex in the first set must have $L$ edges of the second color into the second set, and conversely. Thus $bc\ge L(b+c)$, so $b+c\ge4L$ since all degrees are positive. Every degree is at most $D=N-4L$. A vertex of degree $d$ in one color requires at least $L(N-d)$ two-edge paths to non-neighbors. Hence $d(D-1)\ge L(N-d)$.

* At $n=18$ these bounds give $D=5$ but the degree sum is 17. At $n=20$ they give $D=7$ and each degree at least 7, too much for a sum of 19.
* At $n=15$ the only possible sorted triples are $(4,4,6)$ and $(4,5,5)$. Each supplies at most 54 ordered monochromatic two-edge paths through its middle vertex. Each starting vertex needs at least $2LN=56$ of them.
* At $n=22$ all degrees are between 6 and 9. The possible triples are $(6,6,9)$, $(6,7,8)$ and $(7,7,7)$. Write $P,Q$ for the counts of the first two. Each degree-six incidence needs at least 45 paths, so the six neighbor degrees in that color sum to at least 51. At least three are nine. Each degree-nine incidence can serve at most nine such incidences, so $3(2P+Q)\le9P$, giving $Q\le P$.

For this last order, the number of ordered two-edge paths in a color starting at a vertex of degree $d$ is at least $\max(5d,3(21-d))$. Count the same paths by middle vertices, where the supply is $d(d-1)$. Summing supply minus the lower bound over a vertex's three colors gives respectively $-3,1,0$ for the listed triples. Therefore $Q\ge3P$ and $P=Q=0$. With all degrees seven, all the supply is needed for non-neighbors, so there is no monochromatic triangle. This is impossible even on 17 vertices. One vertex has six neighbors in a common color. An edge of that color among them gives a triangle, and every two-coloring on six vertices has a monochromatic triangle by the same neighbor argument with three neighbors.

### A finite count of neighborhood types when a heavy vertex exists

Use four types, one for each heavy color and one for the remaining vertices. Let $h_t$ denote the size of type $t$. Only the first three sizes are sorted. For a vertex of type $s$ record $m_{ct}$, the number of color-$c$ neighbors in type $t$. The column for type $t$ sums to $h_t-[s=t]$. Its three color degrees $d_c=\sum_t m_{ct}$ must give the prescribed heavy type.

For two colors $i,j$ in which the vertex is light, put $p=m_{ij}$ and $q=m_{ji}$. The same count between the two neighbor sets gives

$$
 L(d_i-p+d_j-q)\le d_i d_j-pq.
$$

Indeed the $p$ vertices heavy in $j$ make no demand in $j$, and likewise for the $q$ vertices heavy in $i$. Edges between these two exceptional subsets serve neither demand.

Next remove impossible tables by testing each light color $c$ separately. Demand $L$ units of coverage for each of the $n-h_c-1$ other light vertices. A direct neighbor of type $t$ contributes $L$ units for itself if $t\ne c$. If its table is $r$, it can also contribute at most $\sum_{g\ne c}r_{cg}-1$ paths through itself to other light vertices, subtracting the edge back to the starting vertex. Maximize this total over surviving tables of type $t$ with $r_{cs}>0$. A required neighbor with no such table is impossible. Multiply the maxima by the counts $m_{ct}$ and add. If this falls below demand, remove the table. Every table in a genuine coloring survives each iteration.

Finally, the count of edges of a fixed color between two different types must agree when read from either end. A lower bound at one end exceeding the upper bound at the other excludes the profile. For instance at $n=22$ the heavy sizes $(4,6,6)$ leave the two six-vertex classes each requiring all 36 edges between them in its own color.

[profiles.cpp](profiles.cpp) enumerates every column split, tests all the cuts, iterates the capacity rule and compares edge counts. [profiles.py](profiles.py) instead starts with degree triples and refines their upper bounds. A degree $d_c$ needs enough capacity even if it chooses the best $d_c$ other vertices with each path contribution relaxed to the current degree bound minus one. It then fills two colors and infers the third, using the necessary cut for the two selected colors. The numbers below give the first failed test in this second search.

| Order | Heavy profiles | Degree bounds | Initial tables | Capacity | Edge counts |
|---|---|---|---|---|---|
| 15 | 173 | 122 | 47 | 4 | 0 |
| 18 | 273 | 272 | 1 | 0 | 0 |
| 20 | 357 | 288 | 68 | 1 | 0 |
| 22 | 457 | 233 | 155 | 68 | 1 |

Both searches exclude every profile with at least one heavy vertex. Neither relies on enumerating isomorphism classes.

## Replay and scope

Use Python 3.10 or later, with assertions enabled, and a C++20 compiler.

- `python3 -IB verify.py --cpp` runs the 13-point test and the three solver-free C++ programs. Allow tens of minutes for the heavy case.
- With `python-sat==1.9.dev27` installed, `python3 -IB independent.py` runs both independent exclusions using CaDiCaL 1.9.5.
- `python3 -IB verify.py` runs the construction and the all-light and type-table C++ searches, then the SAT check if available and the long heavy search otherwise.

Run `python3 -IB profiles.py` separately for the second check at six through nine. [verify.py](verify.py) also checks leaf availability directly at every even order from 14 through 56. These examples supplement the argument for all orders. The programs and the SAT solver are trusted for their respective finite checks. No formal proof or claim of historical priority is intended.
