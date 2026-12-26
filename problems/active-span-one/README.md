# When two walkers can only keep one step apart

A proposed answer to [Problem 7.4 in *Mobile spans of graphs*](https://arxiv.org/pdf/2612.33132v1#page=21). Let $G$ be a finite simple connected graph on at least two vertices, and let $H$ be its complement. Two walkers jointly cover all vertices. We maximize their minimum distance, measured at the recorded positions. Under the lazy rule exactly one moves along an edge per turn. Under the active rule both must move. Either joint span is at least one by the [source's Corollary 4.2](https://arxiv.org/pdf/2612.33132v1#page=7). A single vertex has both spans zero.

**Lazy.** The span is one exactly when $H$ is disconnected.

**Active.** The span is one exactly when the edges of $H$ can be tagged by vertices of $G$ subject to both conditions below.

1. The tag of an edge is neither endpoint.
2. In any four-cycle of the complete graph alternating between $H$ and $G$, the two $H$ edges have equal tags. Chords are allowed.

The second criterion is a local equality test with forbidden tags. No search over assignments is needed. Only diameters two and three require a nontrivial test, by the sharper diameter bound proved below. A complete graph passes vacuously.

## Why the complement decides the lazy question

A position at distance at least two is an unordered edge of $H$. Forgetting names is harmless for joint coverage. A sequence of unordered positions lifts from either initial ordering by following a valid assignment of the next pair at each step.

Under the lazy rule a transition joins two edges of $H$ forming an induced three-vertex path. Put those edges into the same class, closing transitively. A walk at distance at least two can visit all the endpoints of one class by traversing a connected graph of these transitions. If $H$ is disconnected, no class meets every vertex.

Suppose $H$ is connected. Choose a class with a largest endpoint set $U$. Its edges connect $U$. Any vertex outside $U$ is adjacent in $H$ to all or none of $U$. Otherwise, along a path in the class its adjacency changes across a class edge. This gives an induced three-vertex path extending the class outside $U$.

If $U$ were proper, let $A$ be the outside vertices complete to $U$ and $B$ the remaining outside vertices. Connectivity of $H$ gives $A\ne\varnothing$. Connectivity of $G$ gives $B\ne\varnothing$. Some $H$ edge $ab$ joins $A$ to $B$, since no $H$ edge joins $B$ to $U$. For every $u\in U$, the path $b,a,u$ is induced in $H$. The class of $ab$ thus covers $U$ and two extra vertices, a contradiction. This proves the criterion. The edge classes used here are the components of the Gallai graph of $H$.

## Active moves and alternating four-cycles

Two successive safe pairs have no common endpoint. A common endpoint would have to stay put or move to the other member of its own nonadjacent pair. The four distinct endpoints form an alternating cycle using the two safe pairs and the two traversed edges. Conversely any such cycle supplies an active transition.

A tagging as above forces a constant tag throughout any safe walk. That vertex is never covered. If no safe walk covers all vertices, identify opposite $H$ edges in every alternating cycle and close transitively. A tour of any one class visits all its endpoints, so every class omits a vertex. Use one such vertex for its tag. These implications prove necessity and sufficiency.

**Fast implementation.** For distinct $x,z$ form
$$A=N_G(z)\setminus N_G[x],\qquad B=N_G(x)\setminus N_G[z],$$
where brackets denote the closed neighborhood. If both lists are nonempty, identify all edges $xa$ with $a\in A$ and $zb$ with $b\in B$ in a single group. Every cross pair gives the alternating cycle $x,a,z,b,x$, and every alternating cycle occurs this way. Connecting the group in a star incurs only $O(|A|+|B|)$ links. Across all centers the degree scans cost $O(nm)$ for $m$ edges. A disjoint-set implementation uses $O(n^2)$ space and $O(nm\,\alpha(n))$ time. Check the union of endpoints once per class to select the tags.

If $H$ is disconnected, the active criterion simplifies to the existence of an isolated vertex in $H$. Such a vertex can never be covered at separation two. Otherwise all edges in different components are forced equal by alternating cycles, hence all edges have the same tag and every vertex is excluded. Thus both spans are one simultaneously exactly when $G$ has a universal vertex.

## A sharp diameter bound for active walks

For $b=\mathrm{diam}(G)$ the joint active span is at least $\lfloor b/2\rfloor$. This gains one for even diameter over [Corollary 5.3](https://arxiv.org/pdf/2612.33132v1#page=14).

Take $k=\lfloor b/2\rfloor\ge1$, endpoints $a,b_0$ at distance at least $2k$ and arbitrary neighbors $a',b'$ respectively. Let a guard oscillate on $b_0 b'$ while the other walker follows a shortest path from $a$. Start the guard at $b_0$ for even $k$ and at $b'$ for odd $k$. The guard will be at $b_0$ at time $k$. Through time $k-1$ separation is at least $2k-(k-1)-1=k$. At time $k$ it is at least $2k-k=k$.

Perform the symmetric construction starting from the other end. The two starting positions coincide for even $k$. For odd $k$ the two positions $(a,b')$ and $(a',b_0)$ are one legal active step apart. Thus all excursions can be made from the same starting position by reversing each one before the next. They cover the closed radius-$k$ balls about both endpoints.

For a vertex outside both balls take a path to it from inside, and consider the last vertex of the path in their union. Reach that vertex by the corresponding shortest-path excursion, then follow the remaining path while the same guard keeps oscillating. Every remaining vertex is at least $k+1$ from both centers and therefore at least $k$ from the guard. Reversal again allows concatenation. This proves the bound.

For even diameter the path attains it by its radius. For odd diameter $2k-1$, $k\ge2$, attach one path of length $k-1$ to every vertex of a clique of size at least three. The radius is $k$. At separation $k$, a visit to a clique vertex forces the partner to be a leaf of a different branch. A step across a clique edge is impossible since the partner must move inward and would be too close. Each walker is therefore confined to one branch. Two branches cannot cover the graph, so the active span is exactly $k-1$. The lazy span is $k$ by the diameter lower bound in the source. The smallest instance is the net in Example 5.5. The family illustrates why a bound based on the radius alone loses information.

## Replay

Run `python3 -I -B verify.py`. [The checker](verify.py) constructs and validates tags, checks connectivity of the complement, and compares both decisions against ordered legal moves on all 27,475 connected labeled graphs of orders two through six. It also checks the guard starting positions and the 35 clique examples with sizes three through seven and path lengths one through seven. These are finite checks of the written arguments. See the [related parity and vertex-splitting criteria](../mobile-spans/README.md) for general thresholds.
