# Minimum degree four forces a connected 4-inseparable set

[Joseph Devine, *A Sharp Edge Bound for Graphs Without k-Blocks*, Problems 7.1 and 7.2, PDF p. 18](https://arxiv.org/pdf/2612.22879v1#page=18) asks for the least minimum degree forcing a $k$-block, and whether a bound forcing a block also gives an inseparable set inducing a connected graph.

**For $k=4$ the minimum-degree threshold is exactly four, including the connected version.** The following argument concerns finite simple graphs. It leaves larger $k$ and the general average-degree question open. No claim of priority is made.

Two vertices are 4-inseparable if deleting at most three *other* vertices never disconnects them. Inseparability is tested in the ambient graph. If four pairwise inseparable vertices induce a connected subgraph, they witness the connected version and extend to a maximal inseparable set, a 4-block. Conversely, in $K_{3,3}$ any four vertices include two on the same side, separated by deleting the other side. This proves the lower bound.

## Reduce to a 3-connected graph

Start with a connected component of a graph of minimum degree at least four. A side of a cut $S$ means a nonempty union of components after deleting $S$, leaving at least one component on the other side.

1. If there is a cut vertex, take a smallest side over all one-vertex cuts. Keep this side and its cut vertex. Otherwise keep the component. The resulting graph is 2-connected. Indeed any cut vertex in the retained graph would give a smaller side avoiding the original cut vertex, also separated in the original graph. If the new cut is the original one, use any resulting component. All vertices except possibly the retained cut vertex still have degree at least four.
2. If there is a two-vertex cut, take a smallest side over all such cuts **avoiding the possible exception**. There is always an eligible side since a single vertex cannot be on both sides. Keep the chosen side and its two cut vertices, joining these two by an edge if necessary. Otherwise do nothing.

Call the resulting graph $H$. It has at least five vertices since each reduction retains a vertex with four neighbors. It is 3-connected. To check the second step, both cut vertices have neighbors in every component on either side by 2-connectivity. If a cut of size at most two remains, all surviving old cut vertices lie in a single component by the added edge. A component avoiding them lies inside the chosen side and is also separated in the previous graph. It is strictly smaller than the chosen side. Indeed if it contained the whole side, an old cut vertex surviving would see the side, and deleting both old cut vertices leaves the chosen side connected by minimality. This contradicts the previous 2-connectivity or the minimal choice.

Let $E$ be the set of possible exceptions in $H$, namely the last pair of cut vertices if the second reduction occurred, or the previous exceptional set otherwise. It is a clique of size at most two. Every vertex outside $E$ has degree at least four. Any added edge has a replacement path through a discarded component whose internal vertices all lie outside $H$.

## A smallest side is inseparable

If $H$ has no three-vertex cut, all its vertices are pairwise 4-inseparable. Omit one endpoint of the added edge if present. At least four vertices remain, inducing a connected graph using only original edges.

Otherwise choose a smallest side $A$ of any three-vertex cut $S$ avoiding $E$ in the sense $A\cap E=\varnothing$. Such a side exists because $E$ is a clique. Write $B=V(H)\setminus(A\cup S)$. The side $A$ is connected by minimality, and every component of $B$ sees every member of $S$ by 3-connectivity.

Suppose deleting $T$ of size at most three separates two vertices of $A$. Split the surviving graph into two sides with vertices of $A$ on each. Let $x,y$ count the vertices of $S$ on those sides and put

$$
t=|T\cap A|,\quad r=|T\cap S|,\quad u=|T\cap B|.
$$

The portion of $A$ on the first side has at most $x+t+r$ external neighbors and the other portion has at most $y+t+r$. Each bound must be at least four. Otherwise a smaller side avoiding $E$ is separated by at most three vertices, with the opposite portion still present. But $x+y+r=3$ and $t+r+u\le3$, so adding the two lower bounds gives $8\le9-r-2u$. Thus $u=0$ and both $x,y$ are positive. An intact component of $B$ joins both surviving parts of $S$, a contradiction.

## When the side is small

Every vertex in $A$ has degree at least four, hence $|A|\ge2$. For $|A|\ge4$ the connected side itself works. In the remaining cases write $F=H-A$.

**Two vertices.** Both are adjacent to each other and to all three vertices of $S$. We need an inseparable pair $x,y$ in $S$ of degree at least two in $F$, with at most one in $E$. If $S$ contains at most one exception, take two nonexceptional vertices. Each loses just two neighbors on passing to $F$. If it contains two exceptions, take one exception and the nonexceptional vertex. Each exception in this case sees the other exception and also a vertex of $B$.

To separate $x,y$ requires deleting both vertices of $A$, leaving at most one deletion in $F$. If a single deletion separates them in $F$, one of their two components contains just one surviving terminal from $S$. That component has another vertex, by the degree bound. Removing its unique terminal together with the single deleted vertex would disconnect that other vertex from $A$ in $H$, contradicting 3-connectivity. With no deletion the connection follows from a component of $B$. Thus the chosen pair together with $A$ works.

**Three vertices.** Any member of $S$ adjacent to all of $A$ completes the set. Otherwise each sees at most two vertices of $A$. This gives at most six crossing edges, while degree four forces at least six. Equality makes $A$ a triangle and each member of $S$ sees exactly two members of $A$, and conversely.

Choose $x\in S\setminus E$ and let $a$ be its unique nonneighbor in $A$. The other two vertices of $A$ must both be deleted to separate $x$ from $a$. The vertex $x$ has degree at least two in $F$. With at most one further deletion it remains connected in $F$ to a surviving member of $S\setminus\{x\}$ by the same unique-terminal argument above. That member sees $a$, as required.

Finally, the sets found in the small cases are connected via edges touching $A$, so they stay connected without any added edge. In all cases 4-inseparability transfers to the original graph. Indeed no selected set contains both endpoints of the added edge. For any two selected vertices and any deletion of at most three other original vertices, keep just the deletions lying in $H$. If the deletion also hit the interior of the replacement path, use one of the remaining deletion slots to delete an endpoint of the added edge outside the selected set. The two chosen vertices still have a path in $H$. It either avoids the added edge or can use its intact replacement path. This proves 4-inseparability in the original graph.

## Verification scope

Run `lean Corners.lean` with Lean 4.37.1 to check the separator inequalities and degree counts. The graph arguments are written proofs. Run `python3 verify.py` for a separate exhaustive check of the conclusion on all labelled simple graphs of minimum degree at least four on five, six and seven vertices (1, 76 and 15,796 graphs, respectively), plus the lower-bound example. The script tests connectivity on the candidate set and separation in the full graph under every deletion of at most three vertices.
