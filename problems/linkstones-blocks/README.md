# When can the second player win LinkStones on a tree of cliques?

Oginuma and Shinoda, [LinkStones, §6, p.12](https://arxiv.org/pdf/2612.31793v1#page=12), ask to extend the perfect matching theorem for trees to other graphs. Here is an exact extension to **all connected block graphs**, together with a strategy at every reachable position.

Build the graph from one vertex by adjoining cliques of size at least two, each meeting the previous graph at a single vertex. Call these cliques blocks. A vertex is private to a chosen block if it lies in no other chosen block.

**Criterion.** The second player wins exactly when one can choose blocks covering every vertex so that each chosen block has at least two private vertices.

In a tree, every chosen edge needs both endpoints private, recovering a perfect matching. Two triangles joined at one vertex form a second-player win despite having odd order. Take both triangles and count their two outer vertices each.

```text
  a       c
  | \   / |
  |   v   |
  | /   \ |
  b       d
```

## Why the test works

The opening takes one arbitrary vertex. Every later move takes any nonempty subset of unoccupied vertices adjacent to the previously occupied set. Last move wins. Call a position N if the next mover wins, P otherwise.

The incidence graph on vertices and blocks is a tree by construction. Root it at the opener. Upon occupying the first vertex of a block, all other vertices in it become available individually. Edges between those siblings can never change availability again. Consequently each available vertex heads an independent branch, and a move plays in any nonempty selection of these branches. Such a position is P precisely when all branches are P. Indeed one can win by moving every N branch to P at once, while playing from all P necessarily produces at least one N. This is also the paper's Theorem 4.

For a vertex $v$ in block $B$, put $a(v,B)=1$ if the unplayed branch rooted at $v$ away from $B$ is N. The only first move in that branch takes $v$ alone. Hence

$$
a(v,B)=1 \iff
\sum_{D\ni v,\ D\ne B} \sum_{w\in D,\ w\ne v} a(w,D)=0 .
$$

This recursion has a unique solution because each dependency goes strictly farther into a finite component of the cut incidence tree. It computes all orientations independently of the eventual opener. Put $m(B)=\sum_{v\in B} a(v,B)$. Opening at $v$ wins if all other-vertex messages in every incident block vanish.

* If some $m(B)=1$, open at its sole contributor. By the recursion all other incident blocks have no other contributors either.
* Conversely a winning opener contributes one in every incident block and is alone there. The graph of order one is exceptional here and plainly satisfies the criterion, since there is no cover and the opener wins.

So in a second-player win of order at least two, no block has exactly one contributor. Choose blocks with $m(B)\ge2$. Every vertex sees a contributor other than itself somewhere, so the blocks cover. A contributor in a chosen block cannot be in another chosen block, by the recursion. This gives two private vertices per chosen block.

For sufficiency, start with any cover as stated. Assign ones exactly to the private incidences of chosen blocks and zeros elsewhere. A private vertex has no other chosen block, so its one obeys the recursion. For every zero incidence $(v,B)$, some other chosen block covers $v$ and contains a private vertex different from $v$. This forces zero as required. By uniqueness these are the actual messages. No block has just one contributor.

## Playing from a position

After the opening, root at any occupied vertex. The occupied set stays connected, so the frontier branches still have the interpretation above. Put stones on all available vertices with message one to their parent block. If there are none, the position is losing. All messages can be computed in two tree passes. At a block sum incoming messages and subtract the recipient's contribution. At a vertex count nonzero incoming block replies and exclude the destination before testing for zero. This costs linear time in the incidence tree size.

## Verification

Run `python3 -I verify.py` to generate all labeled block graphs through six vertices, compare the cover criterion to direct minimax, and test the proposed response at every connected occupied set. Run `lean Blocks.lean` for the local counting equivalences behind the cover and opening tests. The structural proof of the branch decomposition and global theorem is above.
