# Sharp recoloring thresholds for graphs of bounded width

A proper coloring can change one vertex at a time. How many colors are needed before the largest distance between two colorings stabilizes for good?

[Section 6 of Wouter Cames van Batenburg's paper](https://arxiv.org/pdf/2612.41364v1#page=7) asks about classes defined by forbidden minors and subgraphs. Here are two such classes. A tree decomposition has bags of vertices indexed by a tree. Each vertex occurs in a nonempty connected subtree of bags, and each edge lies in a bag. Its width is the largest bag size minus one. For a path decomposition the tree is a path. A bound on either width is preserved by taking minors, since contracting an edge joins two intersecting bag subtrees.

**Result.** Fix $\Delta\ge4$, write $k=2\Delta-2$, and put
$$b(k)=\sum_{j=2}^k\lceil\log_2 j\rceil.$$
Among graphs of maximum degree at most $\Delta$, the largest stability threshold is $2\Delta-1$ even under **either** one of the following additional restrictions.

- Treewidth at most $k-1$.
- Pathwidth at most $b(k)+3$.

In either class one may also require connectivity, triangle-freeness, 2-degeneracy and a perfect matching simultaneously. For example, at degree four, treewidth five already permits threshold seven. These are sufficient width bounds. The minimum possible widths and the [planar question](https://arxiv.org/pdf/2612.41364v1#page=7) remain open here.

## What changes in the construction

We use [Theorem 1 and the permutation obstruction in §§4–5](https://arxiv.org/pdf/2612.41364v1#page=5) of the paper. Its upper bound is $2\Delta-1$, and the stable diameter is $n+\mu$ for matching number $\mu$. Its lower bound coordinates blocks through cycles for all unordered color pairs. The key change is to compare colors locally while inserting a new color into a path. Different branches of the construction can make independent choices. Only the comparisons needed by later steps must travel through the decomposition.

Give each vertex a label $a\to b$ with distinct colors, meaning initial color $a$ and target $b$. A swap edge joins opposite labels. Every graph below comes with a perfect matching of swap edges. Thus every vertex must move, and each matched pair needs at least three moves between them. If a walk uses at most $3n/2$ moves, each matched pair has exactly one **single** vertex moving just once, and its mate moves twice.

A single vertex forces the mate of every swap neighbor to be single. To transmit the fact that a vertex $s$ is single, introduce a matched pair $t,s'$ with labels opposite to and equal to that of $s$, respectively, and join $s$ to $t$. Then $s'$ is single. We may repeat or branch this operation. It is a one-way implication. The converse is unnecessary.

## A block for an ordered palette

For an ordering $p_1,\ldots,p_k$ of the colors, take a path $x_1,\ldots,x_{k-1}$ with labels $p_i\to p_{i+1}$. Add a hub $w$ labeled $p_k\to p_1$, adjacent to the odd-indexed path vertices. Give each of the $k$ vertices a new matched mate with the opposite label. To require $x_i$ to be single when a signal with its label is single, join that signal to the mate of $x_i$.

If all path vertices are single, they must move in the order $x_{k-1},\ldots,x_1$. The hub must give up $p_k$ before the first move and cannot take $p_1$ until after the last. Thus if it moves at most twice, one intermediate color must last throughout the path moves. The odd neighbors between them start or end at every color, ruling out every choice. This is the obstruction of Claim 2 in the paper.

At $k=6$ the odd neighbors have labels $p_1\to p_2$, $p_3\to p_4$, $p_5\to p_6$. Each forbids two possible intermediate colors. We will force exactly the path information needed for one such obstruction, regardless of how the matching pairs choose their single endpoints.

## Build a tree of comparisons

Begin with one color. In a given branch we have a word of distinct colors, and one signal for each consecutive ordered pair. The invariant is that all of these signals are single if we followed the single outcomes of the comparisons so far. To insert a new color $c$, comparing it with a current letter $p$ means introducing a fresh matched pair labeled $c\to p$ and $p\to c$. Build **both** subtrees. In a hypothetical walk follow the branch corresponding to the single endpoint.

One way to insert is to scan from the left. On a $p\to c$ outcome, pass $p$ and keep this signal as the new left boundary. On a $c\to p$ outcome insert immediately before $p$. The previous boundary, if present, handles the other side. If we pass the last letter, append $c$. Drop the signal for any adjacency that was split. For example, inserting 4 into 1,2,3 with outcomes $1\to4$ and $4\to2$ needs only the old $2\to3$ in addition to those two new signals.

A second way is binary search among the gaps. Maintain an interval of gaps. At a pivot keep the gaps on the side indicated by the outcome. The new endpoint of the interval has the requisite directed comparison, and any other endpoint retains its earlier comparison. At a single remaining gap we have both new adjacency signals whenever needed. No transitivity assumption is involved. At the insertion of color number $j$ the depth increases by at most $\lceil\log_2 j\rceil$.

In both trees every complete ordering occurs exactly once. Indeed the final position of the last inserted letter determines the sequence of comparisons at that stage. Removing the letter recovers the previous order. At a leaf attach its block and transmit the final adjacency signals to its path vertices. Following the single outcomes to a leaf forces a contradiction. It remains to realize the transmissions at the claimed widths.

## Treewidth via the linear scan

If there are $p$ letters before insertion, immediately before a comparison the input signals are the $p-1$ old adjacencies and at most one left boundary. Every child needs at most $p$ signals. Give each child a separate new copy of every signal it retains by the matched-pair operation. This bounds the degree of even the most frequently retained signal.

Here is a decomposition with bags of size at most $p+1$ during that insertion.

1. Put the input signals and the endpoint for inserting before the current letter in one bag. Branch off the insertion child there.
2. Drop the old left boundary, if any. Use the old adjacency signals and **both** comparison endpoints in the next bag. Branch off the passing child there. The comparison edge is covered.
3. On the way into either child keep only its selected signals. Replace them one by one. To replace $s$ by $s'$, add $t$, drop $s$, add $s'$ and drop $t$. At most one extra vertex is present. The containing bags of every signal stay connected.

At a terminal replace the $k-1$ signals by their path vertices through their mates in just this way. Put all path vertices and $w$ together, then use a bag for the hub and its mate. Every edge is covered and no bag has size above $k$.

## Pathwidth via binary search

For this version use the binary tree and give each comparison its own path of swap edges. List the leaves from left to right. Put the comparison's two matched endpoints between its left and right subtrees in this order. The endpoint for the left outcome serves only leaves on the left, and similarly on the right. On each side, starting from its endpoint and going outwards, add one matched transmission pair $t,s'$ for each leaf **using** that outcome as a final adjacency. Start from the nearest such leaf. Use $s'$ for that leaf and to transmit to the next pair. This makes one continuous path in the left-to-right ordering. No transmission to a leaf is needed for an adjacency later split by another insertion.

At a leaf visit the hub and its mate first. Then, in path order, visit the two transmission vertices for each adjacency, in their left-to-right order, followed by $x_i$ and its mate. At an internal comparison visit its two endpoints between the visits to its subtrees.

After each prefix, count the visited vertices with an unvisited neighbor. There is at most one last visited vertex of each comparison path crossing the cut. The comparison intervals are nested or disjoint. Only ancestors of the current event, counting the event itself for a comparison, can be active, at most $b(k)$. At a block, at most three extra vertices are needed. They are the hub, the most recently visited path vertex, and possibly the sending vertex of the current transmission if it precedes its partner and is still waiting for the mate of $x_i$. Earlier attached mates have no future neighbor. This bounds the count by $b(k)+3$. Taking those boundary vertices together with the next vertex as the next bag proves the pathwidth bound.

## The remaining graph conditions

Both endpoint colorings are proper. Outside the path and hub edges, every edge is a swap. Path edges have different initial and different final colors, and the same holds for hub edges. The hub has degree $k/2+1=\Delta$, each path vertex has degree at most four, each transmitting vertex at most three and the attached mates at most two. The transmission structures alone are forests. Each comparison outcome reaches at least one block, since after the comparison one can insert at the boundary just selected and later append all new colors. Thus the two sides of each comparison connect through its matched edge, and induction gives connectivity.

The hubs meet only alternate vertices, so no triangle occurs inside a block. Each attachment to a transmission uses a distinct mate adjacent only to its path vertex and signal. No triangle is introduced. To see 2-degeneracy, remove the attached mates, then peel the paths from their ends, delete the hubs and finally remove the forests. Each deletion has current degree at most two.

The perfect matching gives $\mu=n/2$. At $k$ colors the obstruction forces more than $3n/2$ moves, while at every larger palette the source theorem gives diameter $3n/2$. This proves both class thresholds.

## Reproduction

Run `python3 -IB verify.py` and `python3 -IB independent.py` with Python 3.10 or later. The examples use $k=6$.

| Construction | Vertices | Edges | Exhibited width | Distance at least |
| --- | ---: | ---: | ---: | ---: |
| Linear scan | 23,866 | 27,467 | Tree 5 | 35,800 |
| Binary insertion | 17,278 | 20,879 | Path 11 | 25,918 |

[The builder](verify.py) checks the matchings, both endpoint colorings, all 720 leaves per graph, the degree and structural conditions, and actual width certificates. [A separate checker](independent.py) derives implications directly from the swap edges and the matching. It explores both outcomes of every decision, checking the forced path, its cyclic label constraints and the absence of a possible intermediate color in every leaf. The data shared with the builder are the graph, matching, labels and branching certificate. This is a lower-bound check, with no claim of exact distance, optimal width or formal verification.
