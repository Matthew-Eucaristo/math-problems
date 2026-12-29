# Nine missing triples and one more

**Q362.** What do all maximum $r$-colorable families of triples on $n=r+5$ labelled points look like? This is the structural part of [Naserasr and Wang, Conjecture 3](https://arxiv.org/pdf/2612.42004v1#page=6) and [Zhang, Conjecture B](https://arxiv.org/pdf/2612.43430v1#page=18) for $k=3$ and all $r\ge2$. A color must be an intersecting family, meaning any two triples in the same color share a point.

**Proposed answer at this scope.** There are exactly two patterns of nine missing triples, up to relabelling. The diagram below describes the choices independently. Concatenating one choice from each column gives one missing triple.

| Pattern | First choice | Second choice | Example |
|---|---|---|---|
| I | one of $a,b,c$ | one of $de,df,ef$ | $ade$ |
| II | one of $a,b,c$ | one of $du,eu,fu$ | $adu$ |

The letters denote distinct points. Unused points are allowed. Thus **the number of labelled maximum families** is
$$
 M_n=20\binom n6+70\binom n7 .
$$
We also determine every family one triple below maximum. There are
$$
 M_n\left(\binom n3-9\right)+\binom n5+978\binom n6+3150\binom n7 .
$$
For example, on eight points the two counts are 1,120 and 105,280. These count sets of vertices, each once regardless of its colorings.

**Prior results.** [Naserasr and Wang, §7.1, p. 25](https://arxiv.org/pdf/2612.42004v1#page=25) already announce the numerical optimum for triples. Both December papers establish the structure at $r=2$. We give a direct argument for the structure for all $r$, the next size and the counts. Neither conjecture for arbitrary $k$ is settled by this argument.

## Why the two patterns work

On seven points take the triples using at least two of $a,b,c$ as one color. On the other four points $d,e,f,u$, take a second color that either uses $u$ and at least one of $d,e,f$, or contains $def$. This leaves exactly I. Alternatively let the second color take a majority of $d,e,f$. This leaves II. Both rules give intersecting color classes. Any points outside the seven get individual stars, each covering all triples through its center. Overlapping triples may be assigned to any eligible color.

These patterns agree with the proposed description. The balanced parameters are $1,1$ and zeros. A choice from each opposite pair of edges on four points is a triangle or a star. If the even block has size two, its losing singleton acts as the point $u$ of II.

## Strip off stars

Fix any coloring missing at most ten triples. If all triples of a color contain a point $x$, discard $x$ and all triples through it. This also works for an empty color. We get one fewer color on one fewer point and at most ten missing triples. We show that this step is always possible until only seven points remain.

Use the [intersecting-triple classification, Theorems 2–4 of Polcyn and Ruciński](https://arxiv.org/pdf/1608.06114v1#page=3), including the Hilton–Milner and Han–Kohayakawa bounds. Write $xy*$ for every triple containing the pair $xy$. A color with no common point has size at most $3n-8$. Unless it is contained in one of the first two forms below, its size is at most $2n-2$, with equality only for the third form. The three forms are

* $A(x;y,z,v)$ consisting of $xy*,xz*,xv*$ and $yzv$,
* $B(x,y,z)$ consisting of $xy*,xz*,yz*$,
* $C(x;y,z;v,w)$ consisting of $xy*,xz*$ and $xvw,yzv,yzw$.

All displayed arguments in a form are distinct. Call the points in the generating pairs its core. These are four points for $A$ and three each for $B,C$. Two forms sharing a core point share a triple, by taking a generating pair from each through that point and extending if necessary.

Suppose no color lies in a star. The shortfall of the desired size from the sum of the bounds is
$$
 r(3n-8)-\left(\binom n3-10\right)=r(5-r)(r-1)/6 .
$$
It is negative for $r>5$, zero for $r=5$ and two for $r=3,4$. Enlarge each color to its containing form when possible. The total of the individual deficits from $3n-8$ and the repetitions in the enlarged union cannot exceed this budget. A triple in $j$ forms contributes $j-1$ repetitions.

A class outside $A,B$ costs at least $n-6$. Thus it is possible only at $n=8$, where it must be $C$ and exhaust the budget. That forces disjoint cores, impossible since $3r>n$ for $r\ge3$. Zero budget is excluded in the same way.

For $A,B$ alone the following observations rule out even two repetitions.

1. Two $B$ cores meeting in one point give at least four common triples. Sharing a pair gives all its extensions. If a $B$ core meets an $A$ core, at least two triples are common. When they share just a leaf of $A$, use the center of $A$, this leaf and either other point of $B$. If the center belongs to $B$, either a generating pair is common or each of the three leaves can be used with either other point of $B$. If two leaves belong to $B$, the center with any pair of $B$ works. Hence any possible overlap involving $B$ uses the entire budget, sharing just one point with an $A$. All other cores are then disjoint from this pair and each other. At least $3r+1-1=3r$ points are needed.
2. For two $A$ forms the center of either cannot occur in the other's core. Equal centers with disjoint leaves give nine common triples. A common generating pair gives $n-2$. If the center of the first is a leaf of the second, use the two centers with any leaf of the first. This gives at least three common triples unless a generating pair is already shared. Thus only common leaves remain. Each common leaf gives a repeated triple with the two centers. These triples are distinct across all pairs and leaves. So the number of points saved by overlaps is at most two, since a leaf in $j$ cores saves $j-1\le\binom j2$ points. If any overlap occurs, there are at least two $A$ forms. Their extra core points raise the requirement to at least $3r+2-2=3r$.

This proves the stripping step.

## Finish on seven points

Two colors remain after stripping to seven points. A star covers at most 15 triples and an intersecting family on the other six takes at most one of each complementary pair, giving at most ten more. Without a star each color has at most 13 triples. To reach 26 they must therefore be two disjoint full forms $A,B$ or $B,B$, as two $A$ cores need eight points. These give I and II. Thus at least nine triples are missing, and at equality none was lost in stripping.

In I the point frequencies among missing triples are $3,3,3,6,6,6$ on the support. They identify both parts, so there are $\binom63=20$ choices there. In II the common point has frequency nine. Removing it from the triples displays a complete bipartite graph with two unordered parts of size three. This gives $7\binom63/2=70$ choices. This proves the first formula.

## What if ten triples are missing?

Call the family extendible if adding one triple can reach a maximum, allowing recoloring. Choosing a maximum and removing any one of its triples never double counts. Two different sets of nine omissions inside a given ten would differ by exchanging just one triple. This changes some frequency by one, whereas all maximum frequencies are multiples of three. Hence the extendible count is the first term of the second formula.

For every other family, all ten omissions must survive stripping to seven points. Otherwise the nine on the remaining points give an extension. We count the possible supports of these ten.

**A star at seven points.** Its center must be fully covered, as the remaining six allow at most ten triples. The omissions on these six choose one of each complementary pair. There are $2^{10}$ choices. Six live on just five points and are all the triples there. Exactly $20\cdot2$ are extendible on six points, since I occupies nine different complementary pairs. This leaves $1024-6-40=978$ on full support six. The support-five count is one per five points. Conversely every such selection works, by a star and the opposite selection.

**No star at seven points.** Enlarge the colors to maximal intersecting families. For a nonextendible family this adds nothing to their union. They have sizes 13 and either 13 or 12. Two size-13 forms must share exactly one triple, so they are $A,A$ with one common leaf by the overlap argument. A maximal size-12 form is $C$. Its core must be disjoint from the other core. Among the four remaining points $v,w,s,t$, a $B$ must take $s,t$ and one of $v,w$ to avoid $xvw$. An $A$ must use $s$ or $t$ as center for the same reason. These possibilities all work.

Here are the resulting omissions on $0,\ldots,6$. Digits in each group name the points of one triple.

| Two forms | Ten omissions | Labelled copies |
|---|---|---:|
| $A(0;1,2,3), A(4;3,5,6)$ | 056 124 125 126 135 136 156 235 236 256 | 630 |
| $C(0;1,2;3,4), A(5;3,4,6)$ | 036 046 125 126 134 136 146 234 236 246 | 1,260 |
| $C(0;1,2;3,4), B(3,5,6)$ | 045 046 125 126 134 145 146 234 245 246 | 1,260 |

The sorted frequency lists differ, and all seven points appear. The last two rows have a frequency congruent to two modulo three, precluding extension. The first row would require removing 034 to leave multiples of three, but 034 is absent.

For the copy counts, the first row permits interchanging the two points of frequency one and swapping the two partners on each of their incident triples. These give exactly eight symmetries. In row two the unique point of frequency one distinguishes its pair of partners among the four points of frequency five. There are just two independent pair swaps. In row three the two points of frequency two are distinguished by whether their triples meet a point of frequency four. The only possible swaps are $1,2$ and $5,6$, and both work. Dividing $7!$ by $8,4,4$ respectively gives the table. The sum is 3,150 per seven points.

Adding stars outside a support realizes each listed family. Extension depends only on the missing triples since a maximum has one of the two specified patterns. This completes the count.

## Further from the threshold

For $n\ge r+6$ there is a simpler conclusion. The maximum consists of $r$ distinct full stars, and every family within one triple of maximum is contained in such a union. Indeed, put $t=r-1,z=n-r-6$. The gap
$$
 \binom n3-\binom{n-r}3-r(3n-8)
 =2+\frac{t^3+11t}{6}+\frac{t^2z+tz^2+z^2+5z}{2}+3tz
$$
is at least two. Strip stars as before until no color remains. This also verifies the triple case of Zhang's Conjecture A despite its failure at other parameters.

## Independent replay

Run `python3 -IB verify.py`. The seven-point check enumerates maximal cliques in the intersection graph of triples from scratch. It gets 6,127 maximal classes and tests 168,126 pairs after a size cut. The second check uses the quoted classification and searches the labelled templates for $n=8,9,10$ with a fixed first form up to symmetry. It verifies that no union made only of nonstars reaches the target. The counting proof above does not require computation.
