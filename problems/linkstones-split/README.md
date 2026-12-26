# A strong solution of LinkStones on split graphs

Hiromi Oginuma and Masato Shinoda, [A New Combinatorial Game, LinkStones: Definition and Properties](https://arxiv.org/abs/2612.31793v1), [§6, p. 12](https://arxiv.org/pdf/2612.31793v1#page=12), ask for extensions of their tree characterization to other graph classes and for solutions from arbitrary positions. Here we solve both tasks for **connected split graphs**. The standard 8 × 8 board and higher hypercubes are separate questions.

Partition the vertices into a clique $C$ and a nonempty independent set $I$. Call a clique vertex **bare** if it has no neighbor in $I$, and **private to** $i$ if its only neighbor in $I$ is $i$.

**The second player wins exactly when there are no bare vertices and every vertex of $I$ has a private neighbor.** A complete graph may use a singleton $I$. This includes the one-vertex board, won by the first player.

For example, take a triangle and attach two leaves to each corner. The first player can win by opening at any leaf, since its neighbor is shared. Replace each pair of leaves by a single leaf and the second player wins. Both graphs can be tested by scanning the edges between the two parts once.

## Strategy after the opening

Following §§2 and 5, the opening occupies any one vertex. On later turns, call an empty vertex **black** if it neighbors an occupied vertex and **white** otherwise. A move occupies any nonempty subset of the vertices that were black before the turn. The last player to move wins.

First consider **any** graph in which the current whites form an independent set. Call a black vertex idle if it has no white neighbor. The player to move loses exactly when there are no idle vertices. Otherwise the unique winning move takes all idle vertices and nothing else.

To prove this, induct on the number of empty vertices. White vertices can only disappear. Taking only idle vertices leaves all whites white, so any untaken idle vertices stay idle. Taking them all leaves no idle vertex. A move taking any other black vertex reveals at least one white neighbor. That neighbor then becomes an idle black vertex, since none of its neighbors were white. Thus every move except the prescribed one leaves an idle vertex. This proves the criterion and uniqueness, including the terminal case, and complements the sufficient condition following Lemma 10 of the paper.

Once a clique vertex is occupied, every remaining clique vertex is black. The whites belong to $I$, so the preceding strategy applies. Equivalently, the next player loses precisely when both conditions hold.

1. Every empty vertex of $I$ is white.
2. Every empty clique vertex has a neighbor among the empty vertices of $I$.

Indeed, any black vertex in $I$ is idle. When the first condition holds, the second condition rules out all remaining idle vertices.

## First moves

An opening at a clique vertex wins exactly when it is the unique bare vertex, by the two conditions above.

After an opening at $i$ in $I$, every reply takes clique neighbors of $i$. A winning reply must leave every other vertex of $I$ white, so it can take only vertices private to $i$. It must take all of them, or an untaken one would be idle. A bare vertex would also be idle and could not have been taken. Conversely, when there are no bare vertices and $i$ has a private neighbor, taking all its private neighbors meets both conditions. Hence this is the unique winning reply whenever a winning reply exists.

Combining the opening cases gives the stated theorem. They exhaust the remaining reachable positions because an opening in $I$ forces the next move into $C$ whenever a move exists.

## Verification

Run from this directory with Lean 4.37.1 and Python 3.10 or later.

```sh
lean -DwarningAsError=true LinkStones.lean
python3 verify.py
```

[LinkStones.lean](LinkStones.lean) defines moves on occupied sets and recursively defines losing by the strictly decreasing number of vacant entries of a covering vertex list. In namespace `LinkStones.Board`, `white_test` and `unique_clear` prove the independent-white criterion and the forced move. Theorems `after_clique`, `clique_open`, `outside_open`, `unique_answer` and `split_winner` give the split-graph result. The proof works without assuming connectivity under the convention that no legal move loses. On the connected boards of the paper play always reaches a full board.

[verify.py](verify.py) independently explores legal moves using bit masks. It checks 21,134 positions with independent whites across all 772 connected labelled simple graphs of orders one through five, including positions that need not be reachable. It also tests all 53,936 openings on the 7,839 connected split incidence tables of orders two through seven with clique vertices listed first and both parts nonempty. Different tables can represent isomorphic graphs.
