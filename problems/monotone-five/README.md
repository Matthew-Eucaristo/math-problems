# Exact saturation for degree-monotone paths on five vertices

**Q379 · proposed answer to the exact-value question after [Problem 15 of Ranđelović](https://arxiv.org/pdf/2612.26514v1#page=12).** Write $h(n,5)$ for the fewest edges of a simple graph on $n$ vertices having no five-vertex path with nondecreasing degrees, but having one after **any** missing edge is inserted. Always use the degrees after the change. The new path may avoid the new edge.

For $n\ge6$ the answer is
$$
 h(n,5)=n+\lceil n/6\rceil+
 \mathbf 1_{n\bmod6\in\{2,3,4,5\}}-\mathbf 1_{n=9}.
$$
For $n<5$ it is $\binom n2$, and $h(5,5)=9$.

For example, six vertices need seven edges. Nine vertices need only eleven, yet fifteen need nineteen. The tempting union of the six- and nine-vertex examples fails when we add an edge **between** them. The last section gives a replacement that works at every larger order in that residue.

Ranđelović proves the values in residues zero and one modulo six. Independently [Davoodi, Theorems 1.1 and 3.1](https://arxiv.org/pdf/2612.23384v1#page=2) gives the sharp general lower bound $\lceil 7n/6\rceil$, the two residues and the equality structure. His $\sigma_4$ is $h(n,5)$. We use that lower bound and his structural restrictions below. The four remaining residues are the target here. The general limit question with variable path order is separate.

## 1. The gap to rule out

Let $G$ be saturated on $n\ge5$ vertices, with $m=n+s$ edges. By the lower bound,
$$
 D=6s-n=6m-7n\ge0 .
$$
As $m$ increases by one, $D$ increases by six. When $n$ has remainder $2,3,4,5$ modulo six, attaining the lower bound means $D=4,3,2,1$ respectively. We prove that **$1\le D\le4$ forces $n=9$**.

Call vertices of degree at least three high. Let $H$ be the subgraph they induce, $b=|V(H)|$ and $e=|E(H)|$. Put
$$
 T=\sum_{v\in H}(\deg_G(v)-3),\qquad \beta=2e-b .
$$
By [Davoodi, Lemma 2.2](https://arxiv.org/pdf/2612.23384v1#page=3) there are no isolates in $G$, the degree-two vertices form singles or adjacent pairs, and there is at most one leaf. If present, it is adjacent to the unique maximum-degree vertex of degree at least four. Let $\ell$ be the number of leaves and $a$ the number of single degree-two vertices. Each single joins two distinct high vertices. Each pair gives a path of three edges between high vertices, with the two ends possibly the same. We call an end an owner of the pair.

Degree sums give $b=2s+\ell-T$. The number of singles plus pairs is $(3b+T-2e-\ell)/2$. Counting their vertices with multiplicity one for singles and two for pairs yields
$$
 D=2T+\beta+a-3\ell .
$$

A local maximum has no neighbor of larger degree. Call it deficient if no increasing four-vertex path ends there, with “increasing” allowing ties. Two deficient local maxima must be adjacent. Indeed, raising two nonadjacent local maxima enables no old step. Any increasing path through their new edge must end with that edge. Its preceding four vertices would have worked before the insertion as well. The same argument shows that a deficient local maximum of smaller degree must be adjacent to **every** vertex of maximum degree. This is the local observation in Davoodi's Section 3.

A vertex isolated in $H$ is a deficient local maximum, since at most two low vertices can precede it. There is at most one, so $\beta\ge-1$. Each component on $r\ge2$ vertices contributes at least $r-2$ to $\beta$, and at least $r$ if it contains a cycle.

## 2. A high vertex of degree at least four

Assume $T>0$. We reduce to at most five high vertices.

**With a leaf.** The leaf's neighbor $z$ is the only high local maximum. Otherwise join the leaf to a different high local maximum. Its old neighbor $z$ has degree at least four, so raising the leaf to degree two creates no new step on the old edge. The other raised vertex is last, and nothing can precede the leaf. This insertion fails. Thus every high vertex except $z$ has a strictly higher neighbor, so $H$ is connected. Now
$$
 4\ge D\ge2T+b-5.
$$
If $T\ge2$ this gives $b\le5$. If $T=1$, every other high vertex is cubic and adjacent to $z$, which also has the leaf, giving $b\le4$. Also $T\le4$ since $\beta\ge-1$.

**Without a leaf.** We claim that every cubic vertex has a higher neighbor. Suppose a cubic local maximum $y$ exists. Then every degree-two vertex $x$ has a cubic neighbor. Otherwise insert $xy$. No old step becomes possible, because $x$ had no neighbor of degree three and $y$ was a local maximum. The path must end in $x,y$, and at most one low vertex can precede $x$. This is too short.

In particular at a maximum-degree vertex $z$ of degree $\Delta$, no pair can be incident, so $a\ge\Delta-\deg_H(z)$. The component of $z$ contributes at least $\deg_H(z)-1$ to $\beta$. The other components contribute at least $-1$ altogether. For $T\ge2$ this gives
$$
 D\ge 2T+\Delta-2>4.
$$
For $T=1$ there can be no isolate in $H$ outside this component. It would be a deficient cubic local maximum not adjacent to $z$. Hence $D\ge2T+\Delta-1\ge5$ here too. This proves the claim.

Every component now contains a vertex above degree three. There are at most $T$ components, so $\beta\ge b-2T$ and $b\le D\le4$. We also have $T\le2$.

## 3. If every high vertex is cubic

Here $\ell=0$, $b=2s$ is even and $D=\beta+a$. Every high vertex is a local maximum. An owner of a pair cannot start a three-vertex path in $H$, since prepending the pair would give the forbidden five vertices.

First suppose a component of $H$ on $r$ vertices with $f$ edges contains a cycle. Every vertex in it can start a three-vertex path, for example by taking a route towards and then around a cycle. Its $3r-2f$ incidences to low vertices all use singles. The component therefore accounts for at least
$$
 (2f-r)+(3r-2f)/2=f+r/2\ge 9/2
$$
in $\beta+a$. To have $D\le4$ we need an isolated high vertex, a triangle, $a=2$ and only matching edges as further components. The three incidences of the triangle must use both singles. One single $x$ joins two triangle vertices and the other touches the third vertex $c$. Insert $xc$. In the changed high component there are four vertices, and the only entrance from below is at $c$, now of degree four and necessarily last. No increasing path of order five is created.

Thus $H$ is a forest. Every internal vertex in a nontrivial tree component is deficient. A four-vertex increasing path ending there would approach through at most one branch of that tree and could be extended along an unused neighbor. It follows that at most one tree component has order at least three, and it cannot coexist with an isolate. If such a tree occurs, its order $r$ is even and at least four. In a star its leaves need at least six incidences to singles. In any other tree every vertex starts a three-vertex path, so all $3r-2(r-1)=r+2$ exterior incidences go to singles. In either case $D\ge r-2+3\ge5$.

Only a matching remains, by parity and the limit of one isolate. For a matching edge $AB$, a vertex $A$ cannot be incident with both a single and a pair. Write $x$ for the member of the pair adjacent to $A$. Insert $xB$. Now $B$ has degree four and the changed high component consists of $A,B,x$. A five-vertex path would need a low prefix of length two entering $A$ or $x$. Both have only single low neighbors after this change. Hence each endpoint has either two single incidences or two pair incidences.

If one endpoint uses only singles, its mate is deficient. There can be at most one matching edge with any single incidences. Each single needs two different owners, forcing both endpoints of that edge to have two common singles. This is a four-vertex component in which joining the singles cannot create a five-vertex path. We conclude $a=0$ and $D=0$.

## 4. Checking the short remaining list

For Section 2 the following finite computation suffices.

1. Use $1\le b\le4+\ell$ high vertices. List degrees $3+t_i$ in nonincreasing order with $1\le\sum t_i\le2+2\ell$ and $b+T-\ell$ even. If there is a leaf, give it to vertex zero and require a unique maximum degree.
2. Take all simple graphs on those high vertices. With a leaf, require every other high vertex to have a strictly higher neighbor. Without one, require this of all cubic vertices. Discard negative residual degrees after counting high edges and the leaf.
3. For each $D=1,2,3,4$ get $a$ from the counting identity. Match the remaining incidences into paths using exactly $a$ singletons, with distinct ends on these paths. A pair of low vertices can return to its starting owner. Test every completion on at least five vertices directly.

[verify.py](verify.py) chooses the next unused incidence and tries every partner and permitted path length. It gives 561 constructions, counting repetitions. [independent.py](independent.py) instead chooses multisets of short and long paths, calculating $D$ from the finished order and edge count. It gives 197 labelled descriptions. The first checks simple paths by recursive extension. The second tracks the possible last vertices for every reachable vertex set. Both recompute degrees after every insertion.

| Order | First search | Second search | Surviving descriptions in each |
|---|---:|---:|---:|
| 5 | 2 | 2 | 0 |
| 8 | 65 | 34 | 0 |
| 9 | 51 | 29 | 1 |
| 10 | 23 | 14 | 0 |
| 11 | 6 | 5 | 0 |
| 14 | 414 | 113 | 0 |

The only survivor in these searches is $X$ below. This proves the required exclusion. Separately, a direct check of all $2^{10}$ graphs on five labelled vertices gives minimum nine. For $n<5$ only the complete graph can satisfy saturation.

## 5. Constructions for every order

Each line of [blocks.txt](blocks.txt) gives a name, the number of vertices, then the edges, reading `9a` for the edge from 9 to 10. Add disjoint copies of $R$, the six-cycle with one diameter, to the indicated block. A blank start means just copies of $R$.

| Remainder modulo six | Starting block | Vertices | Edges |
|---|---|---:|---:|
| 0 | Empty | 0 | 0 |
| 1 | $A$ | 7 | 9 |
| 2 | $B$ | 8 | 11 |
| 3 | $C$ | 9 | 13 |
| 4 | $K$ | 4 | 6 |
| 5 | $D$ in the file | 11 | 14 |

Use the separate eleven-edge block $X$ at order nine. Block $A$ and the repeated $R$ are the constructions of [Ranđelović, Proposition 9](https://arxiv.org/pdf/2612.26514v1#page=5). For the two different nine-vertex blocks, $X$ has a triangle at its unique degree-four vertex. In $C$ that vertex is instead the center of a four-leaf star, with the leaves paired and each pair joined by two additional two-edge routes.

Both programs verify every block and its union with one $R$. In particular $R\sqcup R$ passes and $X\sqcup R$ fails. In any number of copies a single inserted edge involves at most two blocks, so these tests prove saturation at every indicated order. Each further $R$ adds six vertices and seven edges. Together with the exclusion above, the table gives the formula.

Save both programs and the block file together. Run `python3 -IB verify.py` and `python3 -IB independent.py` with Python 3.10 or newer. The computations are exact and use only the standard library. This is a proposed proof with a finite calculation, without a claim of formal verification or priority.
