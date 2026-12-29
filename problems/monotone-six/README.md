# Exact saturation for degree-monotone paths on six vertices

**Q380 · proposed answer to the question following [Ranđelović, Problem 15](https://arxiv.org/pdf/2612.26514v1#page=12).** Let $h(n,k)$ be the fewest edges in an $n$-vertex simple graph with no path on $k$ distinct vertices in order of nondecreasing degree, but with such a path after **every** missing edge is added. The test uses the new degrees, even on the old edges.

For $n\ge6$ put $r=n\bmod 12$. Then
$$
 h(n,6)=\frac{5n+D}{4}.
$$

| $r$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $D$ | 0 | 11 | 10 | 9 | 4 | 11 | 6 | 13 | 8 | 3 | 10 | 9 |

**Exceptions.** Use $D=26,17,5$ at $n=6,7,15$, respectively. For $n<6$ the answer is $\binom n2$.

For example, 15 vertices take 20 edges. On 27 vertices one might try adding the known twelve-vertex graph with fifteen edges, for a total of 35. A missing edge between the two blocks spoils that idea. The minimum is **36**, achieved by three nine-vertex graphs.

Both Ranđelović and [Davoodi](https://arxiv.org/pdf/2612.23384v1#page=2) give $5n/4+O(1)$. Davoodi proves equality at multiples of twelve and gives structural lemmas used here. We derive the residue table by isolating all parts of a graph that can grow without increasing $4m-5n$. A finite search then suffices for the remaining parts, even at arbitrarily large orders.

## 1. How to build the graphs

Write $B_j$ for the graph of order $j$ in [blocks.txt](blocks.txt). Each row starts with the order, followed by edges. Both vertex labels are single hexadecimal digits starting at zero, so `8b` joins 8 to 11.

| Remainder | Start with | Starting order | Starting edges |
|---|---|---:|---:|
| 0 | Empty | 0 | 0 |
| 1 | $B_{13}$ | 13 | 19 |
| 2 | $B_{14}$ | 14 | 20 |
| 3 | Three $B_9$ | 27 | 36 |
| 4 | $B_4$ | 4 | 6 |
| 5 | $B_8$ and $B_9$ | 17 | 24 |
| 6 | Two $B_9$ | 18 | 24 |
| 7 | $B_9$ and $B_{10}$ | 19 | 27 |
| 8 | $B_8$ | 8 | 12 |
| 9 | $B_9$ | 9 | 12 |
| 10 | $B_{10}$ | 10 | 15 |
| 11 | $B_{11}$ | 11 | 16 |

Add disjoint copies of $B_{12}$ until the desired order. Use $B_6,B_7,B_{15}$ alone at the three exceptions. The repeated block consists of two triangles joined by a matching with each matching edge subdivided twice, as in [Ranđelović, Proposition 13](https://arxiv.org/pdf/2612.26514v1#page=9) and [Davoodi, Section 5.2](https://arxiv.org/pdf/2612.23384v1#page=7).

The programs test each building block, every required pair and the negative test $B_{15}\sqcup B_{12}$. In this last graph try joining vertex 8 of $B_{15}$ to vertex 0 of $B_{12}$. One insertion can affect only the blocks containing its endpoints. Hence the checks cover any number of copies. This proves all upper bounds.

## 2. The part shared with the seven-vertex problem

Set $q=k-1$, with $q=5$ here and $q=6$ in [Q381](../monotone-seven/README.md). A graph under consideration has $n>q$ and maximum increasing path order at most $q$. Increasing allows ties. The order of a path counts vertices.

We use [Davoodi, Lemmas 2.1 and 2.2](https://arxiv.org/pdf/2612.23384v1#page=3).

* There are no isolated vertices. Each component contains a **high** vertex, of degree at least three. Call a high vertex **cubic** at degree three and **upper** at degree at least four.
* Vertices of degree two induce singles and adjacent pairs. A single joins two distinct high vertices. Each endpoint of a pair touches one high vertex, its owner. The two owners may coincide.
* There is at most one leaf. If present, it touches the unique maximum-degree vertex, of degree at least four. That vertex owns no pair endpoint.
* A **local maximum** has no neighbor of strictly larger degree. On adding an edge between nonadjacent local maxima, no old step becomes available. An increasing path through the new edge ends with that edge. Thus if both have equal degree, one must already end an increasing path of order $q$ avoiding the other. If their degrees differ, the smaller one must do so.

Call a local maximum *deficient* if it ends no increasing path of order $q$. All deficient local maxima are pairwise adjacent.

### A small classification of the cubic vertices

Let $C$ be one connected component of the subgraph induced by degree-three vertices. For $v\in C$ record two numbers.

* $L_v=2$ if it owns a pair endpoint. Otherwise use 1 if it has a degree-two neighbor and 0 if it has none.
* $U_v=1$ if it has an upper neighbor and 0 otherwise.

The longest increasing path ending at $v$ has order
$$
 P_v=\max_{w\in C}\{L_w+\text{maximum order of a simple path from }w\text{ to }v\text{ in }C\}.
$$
A path may start at $v$ itself. An upper vertex cannot precede a cubic vertex. Write $P_v^{(-y)}$ for the same maximum avoiding $y\in C$, with unreachable starts omitted. The following are necessary.

1. $P_v\le q-U_v$, since an upper neighbor can extend the path. The available slots $3-\deg_C(v)$ must supply all the indicated neighbor types, and a positive number of slots requires at least one such type.
2. If any upper vertex exists and $U_v=0$, then $P_v=q$. Join $v$ to a global maximum and use the last observation above.
3. If $U_i=U_j=0$ and $ij$ is missing, then $\max(P_i^{(-j)},P_j^{(-i)})=q$.
4. Suppose $L_i=2$, with adjacent pair endpoint $x$ owned by $i$. For any other cubic local maximum $j$ of $C$, add $xj$. Then $P_i^{(-j)}\ge q-1$. Indeed $x$ now has degree three and $j$ is terminal. The only newly allowed step on old edges is $i\to x$. Without that step a path using the new edge has at most three vertices. After $i\to x$ only $j$ can follow. Thus the prefix ending at $i$ must have at least $q-1$ vertices, avoiding $j$. The same reasoning with any upper global maximum gives $P_i\ge q-1$ whenever there is an upper vertex. It also works with a local maximum in another cubic component.

Here is the entire classification needed from those four tests.

| Setting | What can occur inside $C$ |
|---|---|
| No upper vertex | One vertex, an edge using only singles, a triangle using only singles, or $K_4$. For $q=5$ also a triangle with a pair endpoint at each vertex. |
| Some upper vertex and some $U_v=0$ in $C$ | Only for $q=5$. A triangle with $U=0$ and $L=2$ throughout. Call it a regular triangle. |
| Every $U_v=1$, some $L_v=2$ | For $q=5$ an edge. For $q=6$ a three-vertex path. In both cases exactly the two ends own pair endpoints. |
| Every $U_v=1$, no $L_v=2$ | A path, including a single vertex, or a cycle of order at most $q-1$. |

**Finite proof of the table.** Every path of $C$ has at most $q$ vertices and the maximum degree is at most three. Start with one vertex. Attach a new vertex to one, two or three previous vertices with space left. Reject paths longer than $q$ and test all slot-compatible assignments using rules 1–4. This covers every graph, since deleting a spanning tree leaf preserves connectivity, and deletion preserves the degree and path bounds. Stop when the next layer is empty. The resulting numbers of connected shapes by order before assigning $L,U$ are

| $q$ | Counts starting with order one | Total |
|---|---|---:|
| 5 | 1, 1, 2, 6, 10, 6, 3, 2, 1, 1 | 33 |
| 6 | 1, 1, 2, 6, 10, 29, 14, 12, 7, 8, 4, 3, 1, 1 | 99 |

[components.py](components.py) checks the table, testing an actual isomorphism before dropping any duplicate. The second program below gives vertices names in breadth-first order, without an isomorphism test.

### Consequences for maximum degree three

Here all cubic vertices are local maxima. All listed components except the regular triangles are deficient throughout. At most one such component can occur. The regular triangles have no single incidences.

An isolated cubic vertex cannot own a pair endpoint if a regular triangle is present, by rule 4 and $P_i\le3$. If it is the only cubic vertex, the number of odd degrees would be odd. And an isolated cubic vertex with only singles has no second owner available. A triangle using only singles would have an odd number of single incidences. An edge using only singles forces two singles joining the same two high vertices. Joining those singles cannot create the required path inside this four-vertex component.

This leaves the regular triangles and at most one $K_4$. The number of triangles is even, since their pair endpoints must match. Thus for $q=5$ the order is a multiple of twelve or four more than one, giving $4m-5n=0$ or 4 as required. For $q=6$ this case is impossible since $n\ge7$.

## 3. Counting what remains when there is an upper vertex

Write $\ell$ for the number of leaves. If $\ell=1$, its neighbor $z$ is the only high local maximum. Joining the leaf to a different one could only create a two-vertex path through the new edge, and enables no old step.

If a degree-two pair endpoint is owned by an upper vertex $z$, the same uniqueness holds. Otherwise join the endpoint to another high local maximum. No old step becomes available, and the new edge can give order at most three. Two such endpoints at $z$ must be adjacent. Joining nonadjacent ones could only give a path with at most one low predecessor, the two raised vertices, and $z$, which is terminal. As the cubic table gives all other pair incidences in twos except on regular triangles, and uniqueness precludes regular triangles, the upper incidences come in twos. Thus there is at most one pair returning to an upper vertex. Let $w$ be its indicator. We have $\ell+w\le1$.

Let $t$ count the regular triangles, taking $t=0$ at $q=6$. Each remaining cubic component has zero or two incidences to pairs. Consequently $t$ is even and $t>0$ forces $\ell=w=0$. Remove the $3t$ triangle vertices and the $3t$ pair endpoints they own **from the count**. A low pair can still connect a triangle to a remaining owner. The calculation keeps its remaining endpoint.

Write $m=n+s$, $N=n-6t$, $S=s-3t/2$. Use the following quantities on the remaining high vertices.

| Symbol | Meaning |
|---|---|
| $h,c$ | Counts of upper and remaining cubic vertices |
| $K$ | Sum of $d(v)-4$ over upper vertices |
| $a$ | Number of upper-upper edges |
| $z$ | Number of upper-cubic edges in excess of $c$ |
| $b$ | Number of edges between remaining cubic vertices |
| $r$ | Number of remaining cubic components owning pair endpoints |

There are $2r+2w$ remaining paired low vertices. Every remaining cubic vertex has an upper neighbor, so $z\ge0$. Every component counted by $r$ has an edge, so
$$
 F=K+a+z+b-r\ge0.
$$
The degree sum gives $2S=c+2h+K-\ell$. To count singles, start from $4h+K+3c$, subtract twice the $a+c+z+b$ high edges, then subtract $\ell+2r+2w$. Divide by two. Adding the high vertices, leaf and paired low vertices gives
$$
 N=3S-F+2\ell+w,\qquad
 \delta=4m-5n=4S-N=S+F-2\ell-w .
$$
In particular $S\ge1$ and $N\le3\delta+8\ell+4w$. These equalities are also used at $q=6$ in Q381.

## 4. A bounded exclusion for six vertices on the path

We now use $q=5$. If a graph beats Section 1, its defect $\delta$ falls below the tabulated target by a positive multiple of four. When $t=0$ use the exceptions at orders 6, 7 and 15. When $t>0$, $N\ge5$ since an upper vertex and all its neighbors remain, so $n\ge17$ and the ordinary table applies to $N\bmod12$. Apart from orders 6 and 7, this gives $\delta\le9$, hence $N\le35$.

Here are the steps of [residual.py](residual.py). No supposition on which low vertices of a triangle connect to which other triangle is needed.

1. For each $\ell,w$ and defect below target, use $1\le S\le\delta+2\ell+w$, $N=4S-\delta$ and $F=\delta-S+2\ell+w$. Take $1\le h\le S$, and upper degrees in descending order from $N-1$ down to 4 with total excess $K\le F$. Then $c=2S+\ell-2h-K$.
2. List the upper edges. If there is a leaf or a returning upper pair, put it at the unique maximum and require each other upper vertex to have a strictly higher neighbor. Every remaining cubic component is either an edge owning two pair endpoints or an ordinary path or cycle on at most four vertices.
3. List each such piece with its upper contacts. It contributes one unit for every contact after the first at each vertex, plus its internal edges, minus one for a pair-bearing edge. Use multisets of pieces on exactly $c$ vertices contributing $F-K-a$. The remaining slots must pair off into singles, always with distinct owners.
4. First check missing edges between high vertices, then all missing edges between displayed vertices including the singles and leaf. For each hidden pair endpoint allow a prefix of length two at its owner. If $t>0$, display one regular triangle with such a prefix at each vertex. These screens are necessary. Before and after these insertions a hidden pair can only start a path. No increasing path can go from one high vertex to another through a degree-two pair. Every other hidden triangle can only support old paths of order at most five.
5. When $t=0$, try all pairings of the remaining pair endpoints and check the complete graph description directly. When $t>0$ just one description reaches this stage. Expose a paired endpoint $x$ of a remaining cubic vertex $i$ and test insertions from $x$ to each displayed high vertex other than $i$. Give $x$ degree three and a possible one-vertex prefix from its old mate. Remove the old prefix at $i$, which has no other low neighbor. Keep all other prefixes, even if the owner of the mate should lose one. This can only overestimate the available paths, and even this test fails.

| Regular triangles | Descriptions before screens | Residual orders after the two screens, with repetitions |
|---|---:|---|
| Absent | 121,815 | 6, 7, 11, 13, 13, 13 |
| Present | 120,033 | 13 |

The first row produces 22 fully paired descriptions. None passes. The second row fails as in step 5. This finishes the lower bound for every order.

## 5. Replay and independent checks

Save all files together. Run `python3 -IB verify.py` with Python 3.10 or later. [verify.py](verify.py) includes the formula, a graph builder, the insertion test and both finite parts of the proof.

An independent [C++17 program](independent.cpp) reads only the block file. Compile with `g++ -std=c++17 -O3 independent.cpp -o replay` and run `./replay`. Its breadth-first searches consider 219 and 1,619 connected descriptions with repeats. It assigns actual counts of outside neighbors. For the residual search, it designates one upper neighbor per cubic vertex, chooses the pair-bearing edges and fills arbitrary additional high edges, without the list of ordinary pieces. It represents hidden pair prefixes by private two-edge pendant paths. This keeps every possible increasing entrance and may give extra choices when a pair endpoint is raised. Of 668,857 designated descriptions, 9,445 pass its high-vertex test. It tries 23 full completions with repeats and finds no counterexample.

The counts differ because the two generators keep different repetitions. Both check the bounded exclusions and the construction. This is a proposed computer-assisted proof. We make no claim of formal verification or priority.
