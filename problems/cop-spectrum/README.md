# Every rational ratio for cops and attacking robbers

**Proposed theorem.** For any integers $1\le k\le\ell\le2k$ there is a finite connected simple graph with ordinary cop number $c=k$ and attacking cop number $cc=\ell$. The construction uses $O(k^4)$ vertices.

This answers [Brendle, Lacaze-Masmonteil and Ueckerdt, Question 7.3](https://arxiv.org/pdf/2612.35905v1#page=29) and the stronger [interpolation question at the start of `4](https://arxiv.org/pdf/2612.35905v1#page=13). Every rational in $[1,2]$ occurs by taking its denominator for $k$ and numerator for $\ell$. Conversely both numbers are integers, an attacking robber can play as an ordinary robber, and doubling each cop protects an ordinary strategy. Thus the ratio set is exactly $\mathbb Q\cap[1,2]$ and its closure is $[1,2]$.

The endpoint $\ell=2k$ is already [Theorem 3.8](https://arxiv.org/pdf/2612.35905v1#page=11). The idea here is to vary [Construction 3.6](https://arxiv.org/pdf/2612.35905v1#page=10) by using two kinds of intermediate vertices. Exactly $d=\ell-k$ of the $k$ classes need a pair of cops. The other classes require only a stationary guard each. We prove the ordinary lower bound separately since halving the attacking bound would be too weak.

## Rules and two escape tests

The cops choose their initial positions, then the robber chooses an unoccupied vertex. The cops move first. Each piece can wait or traverse one edge. A cop landing on the robber captures immediately. In the attacking game the robber can land on a cop and remove one cop there. If another cop remains on or next to that landing vertex, capture follows on the next cop move. See [the source rules](https://arxiv.org/pdf/2612.35905v1#page=2) and [the original attacking game](https://arxiv.org/abs/1308.2843v1).

Call a robber position safe if every cop is at distance at least two. From a safe position $v$ the cops cannot capture on their next move. For the following tests assume no four-cycle, even as a non-induced subgraph.

- **Ordinary game.** If $v$ has $k$ pairwise nonadjacent neighbors, a cop anywhere except $v$ covers at most one of them with its closed neighborhood. A cop in this set covers only itself. A cop outside the set covering two would give a four-cycle through $v$. With fewer than $k$ cops the robber can move to a safe neighbor.
- **Attacking game.** If $v$ has at least $\ell$ neighbors, fewer than $\ell$ cops leave a safe move, possibly by attack. A pile of $b\ge1$ cops at $w\ne v$ protects at most one neighbor of $v$ other than $w$. It protects $w$ itself against attack only if $b\ge2$, so its contribution is at most $b$. Coverage of $w$ by a different pile is charged to that pile. This is the counting argument of [Lemma 3.1](https://arxiv.org/pdf/2612.35905v1#page=5).

We must also give the robber a safe initial vertex and make the tests apply again after every escape.

## A small building block

Take a prime $q\ge\ell$ with $q=O(k)$, possible by Bertrand's postulate. For $1\le r\le k$ form a bipartite graph $H_r$. Left vertices are $(x,b)$, right vertices $(a,y)$, where $0\le x,a<r$ and $b,y$ are residues modulo $q$. Join them when

$$
b=ax+y\pmod q .
$$

At a left vertex there is one neighbor per $a$, and at a right vertex one per $x$. Two distinct points are on at most one common line. Indeed equality of their first coordinates prevents any common line, and otherwise subtraction determines the slope. Thus $H_r$ has no four-cycle. Label each edge $(x+a)\bmod r$. Each label occurs once at every vertex, giving $r$ perfect matchings. For $r=1$ a single edge with its two coordinate labels zero suffices instead. Connectivity of this ingredient is unnecessary.

## Interpolation when $1\le d=\ell-k\le k$

Take $q^2$ copies of $H_d$, indexed by $(\alpha,\beta)$ in the field squared. Call their vertices **core vertices**. Add hubs $s_0,\ldots,s_{k-1}$. For each class $i$ partition the vertices of the model $H_d$ into parts as follows.

| Class | Parts | Cops initially at its hub in the attacking game |
| --- | --- | --- |
| $0\le i<d$ | The endpoint pairs of matching $i$ | Two |
| $d\le i<k$ | Single vertices | One |

For every class $i$, field element $t$ and part $P$ of that class create one middle vertex $M(i,t,P)$. Join it to $s_i$ and to the copies of every vertex of $P$ in the $q$ blocks satisfying $\alpha i+\beta=t$. Keep the core edges, with no further edges. Each core vertex has one middle neighbor per class. Each middle vertex reaches a core vertex, and every core vertex reaches all hubs, proving connectivity.

**Example.** For $(k,\ell)=(2,3)$ take $q=3$ and $H_1$ one edge $uv$. There are nine core edges, three middle vertices for the pair class, six for the singleton class and two hubs. If the robber chooses $u$ in block $(1,2)$, the two cops at hub 0 move together to $M(0,2,\{u,v\})$. The cop at hub 1 stays put. The pair threatens both ends of the edge and survives an attack. The stationary guard covers the singleton exit $M(1,0,\{u\})$. This graph has 29 vertices.

### Why no four-cycle is introduced

Two distinct middle vertices of the same class have disjoint core neighborhoods. Different field labels give disjoint block sets, and different parts in one partition are disjoint. For different classes the two block equations have a unique joint solution since the slopes are distinct modulo $q$. In that one block the two parts meet in at most one vertex. Two pair parts from different matchings cannot be the same edge.

A cycle of length four through a hub would require two middle vertices of its class to share another neighbor. Without hubs, two middle vertices on such a cycle would need two common core neighbors. With just one middle vertex, two of its neighbors must be joined by a two-edge core path. They would have to be in the same block, hence the endpoints of one matching edge, creating a triangle in a bipartite graph. A cycle entirely in a core block was excluded above.

### Lower bounds

Let $N=|V(H_d)|\ge2$. There are $q^2N$ core vertices. Any one closed neighborhood contains at most $2q$ of them. For a core vertex this follows from $d+1\le 2q$, for a middle vertex from the block count, and a hub touches none. Since $(\ell-1)2q<q^2N$, fewer than $\ell$ cops leave a safe initial core vertex.

A core vertex has degree $k+d=\ell$. A middle vertex has degree $q+1$ or $2q+1$. Every hub has at least $q$ middle neighbors. Thus the attacking escape test applies everywhere.

For ordinary play, the $k$ middle neighbors of any core vertex form an independent set. Each hub also has at least $k$ independent middle neighbors. At a middle vertex choose one core neighbor in each of its $q$ different blocks. These are independent too. Hence fewer than $k$ ordinary cops cannot win.

### Upper bounds

Use the initial positions in the table. A robber starting outside the core is occupied or immediately caught. If the robber starts at a core vertex $v$, move every pair to its unique middle neighbor of that class and leave all single guards at their hubs.

There is at least one pair, so waiting at $v$ loses. Each core neighbor of $v$ lies on one of its matching edges and is threatened by the corresponding pair. Moving onto a pair removes at most one cop, so the other captures. Every other middle exit is guarded from its own hub. Thus the robber loses by the second cop move. The total is $2d+(k-d)=\ell$. In the ordinary game one cop in place of each pair gives the same win with $k$.

The order is $q^2N+q(dN/2+(k-d)N)+k=O(k^4)$. For $d>0$ a matching edge and its middle vertex form a triangle. The separate triangle-free question Q042 remains open here.

## The diagonal $\ell=k$

With no pair the preceding strategy would allow the robber to wait. Instead take a single copy of $H_k$ and add $k$ hubs, joining hub $i$ to every left vertex with $x=i$ and every right vertex with $a=i$. There is an edge between every prescribed left and right group, so the hubs lie in one component. Occupying the hubs dominates the graph and wins either game with $k$ cops.

Fewer than $k$ cops leave an initially safe core vertex. For $k\ge2$ there are $2kq$ core vertices and each closed neighborhood contains at most $2q$ of them. The case $k=1$ is immediate. Stay in the core and consider the $k$ core neighbors of the robber. A core cop can cover only one, by bipartiteness and absence of four-cycles in the core. A hub covers only one because those neighbors have distinct group indices. This gives indefinite ordinary evasion and proves both numbers equal $k$.

## Checks and scope

Run `python3 -I -B verify.py`. The [program](verify.py) constructs all 27 pairs through $k=6$. It checks connectivity, initial coverage, local escapes and every first-turn reply of the proposed strategy on graphs totaling 148,063 vertices and 897,759 edges. In the diagonal case the validator uses only the core for evasion. An independent greatest-fixed-point game solver checks 15 small choices of graph, budget and game rule, including ordinary two-cop capture and attacking two-cop evasion for the 29-vertex example.

The earlier [cycle-constraint paper](https://arxiv.org/abs/2408.02225v1) discusses large differences and the upper endpoint. The interpolation proof here is written. The finite checks do not establish priority or formal verification.
