# Two walkers, one graph and a parity test

[Taranenko, *Mobile spans of graphs*, Problems 7.1–7.3](https://arxiv.org/pdf/2612.33132v1#page=21) asks for characterizations of three types of equality. Here is a proposed answer by splitting vertices according to their far neighborhoods. It gives a structural test for each class, including a parity obstruction for individual coverage. For $n$ vertices and $m$ edges the tests for all six spans take $O(nm\log n)$ time and $O(n^2)$ space on connected graphs with $n\ge2$. The [configuration graph algorithm in Proposition 3.4](https://arxiv.org/pdf/2612.33132v1#page=6) takes $O(m^2\log n)$ time for mobile spans.

Two walkers choose starting vertices freely. Under the **strong** rule either walker can wait or follow one edge. Under **active** both move. Under **lazy** exactly one moves. Safety is the least graph distance between them at any recorded instant. For joint coverage each vertex must be visited at least once between them. For individual coverage each walker must visit every vertex.

## Split the vertices of the original graph

Fix an integer $D\ge1$. Write $F_x=\{y:d(x,y)\ge D\}$ and use open neighborhoods $N(x)$. At each vertex $x$, start with the elements of $F_x$ in separate groups. Perform the following unions transitively.

* **Lazy.** Unite adjacent elements of $F_x$. These groups are just the components left after deleting the closed ball of radius $D-1$ about $x$.
* **Active.** For each $z$ form two lists
$$A_{xz}=F_x\cap N(z),\qquad A_{zx}=F_z\cap N(x).$$
When **both** are nonempty, unite all members of the first list at $x$ and all members of the second at $z$. Record a bridge between the resulting groups.
* **Strong.** Apply the lazy rule and also the active unions and bridges for $d(x,z)=D-1$ only.

Replace $x$ by one vertex labeled $x$ per group. If $F_x$ is empty there will be no copy of $x$. Write $[x:y]$ for the copy whose group contains $y$. Draw the recorded bridges. Also draw a link between $[x:y]$ and $[y:x]$ for every far pair. Keep loops, even when $x=z$ in the bridge rule. The resulting graph is $K_D$. Each edge of it switches which walker the label refers to.

Call a component **full** if its labels cover the original vertex set. Use the following two tests.

1. $J(D)$ passes if there is a full component.
2. $I(D)$ passes if some full component contains an odd cycle (including a loop), or is bipartite with **each side** containing every label.

At zero declare both tests true. This includes the one-vertex graph, where a walk of length zero suffices.

## Answers to the three questions

Use the rule as a subscript. Let $r$ and $b$ denote the radius and diameter.

| Question | Necessary and sufficient condition |
|---|---|
| 7.1, joint strong span equals the radius | $J_{\mathrm{strong}}(r)$ |
| 7.2, joint strong span equals the diameter | $J_{\mathrm{strong}}(b)$ |
| 7.2, joint equals individual coverage | At the last threshold where a full component exists, some full component passes the odd-cycle or two-sided test. This works for each rule separately. |
| 7.3, joint strong span equals the active span | At the last full strong threshold, the active split graph has a full component. |
| 7.3, joint strong span equals the lazy span | At that same threshold, the lazy split graph has a full component. |
| 7.3, strong strictly exceeds both | Neither restricted split graph has a full component at that threshold. |

These are tests on neighborhoods, connectivity and bipartiteness. They do not require a list of successful walks. The two equality classes in 7.3 can overlap. All tests are monotone in the threshold by the proof below.

## Why the split graph works

Think of a copy labeled $x$ as a statement that one specified walker is at $x$ and the other is somewhere in its group. Keep one extra bit to say which walker is at $x$.

**Within a group.** With that bit fixed we can reach every partner in the group. A lazy union is one move. In an active union, take $y,y'\in A_{xz}$ and any $w\in A_{zx}$. Both
$$(x,y)\ \longrightarrow\ (w,z)\ \longrightarrow\ (x,y')$$
are legal simultaneous steps and all distances are at least $D$. This also works for any bridges retained by the strong rule. Concatenation gives the assertion for transitive unions.

**Between groups.** A far-pair link describes the very same position by naming the opposite walker first. A bridge uses the first step in the display. Both operations flip the bit. Since each group is internally traversable, every walk on copies with the prescribed bit changes is realizable.

**No transition is lost.** A lazy move stays in the waiting walker's group. An active move from $(x,y)$ to $(w,z)$ has $y\in A_{xz}$ and $w\in A_{zx}$. For a strong simultaneous move, try inserting $(x,z)$ or $(w,y)$. If either is safe, two lazy moves suffice. If both are unsafe, each of their distances must equal $D-1$ by the triangle inequality, and the two endpoint distances equal $D$. This is precisely a retained bridge. Waiting together adds no coverage.

Thus for joint coverage, any full component works. A finite walk can visit all its copies, and its bit can start arbitrarily. Conversely a joint walk gives a connected set of copies, using far-pair links to record both coordinates. For individual coverage both bit values must be reachable for each label in one lifted component. In a connected nonbipartite component a detour to an odd cycle and back toggles the bit anywhere. In a bipartite component it is fixed on each side, with opposite bits on opposite sides. This proves the two tests. The radius bounds all spans since someone must visit a central vertex.

### Two consequences without building the split graph

**Bipartite graphs.** Strong and active coverage have equal optima for both coverage requirements. Assume the connected graph has an edge. Given a safe strong walk, retain each position at distance congruent to $D$ modulo two. Replace every other position by the set of all positions one single move away. Each replaced position had distance at least $D+1$, so all replacements are safe. They form a connected set for active moves, since changing the first or the second coordinate gives two nonempty sets with every cross pair joined. Both original coordinate values are retained somewhere among the replacements.

A single move flips distance parity, so the retained endpoint belongs to the replacement set of the other. A double move preserves parity. If both positions were replaced, the intermediate position obtained by changing just the first coordinate belongs to both sets. Otherwise the retained positions are actively adjacent. This gives a connected active region preserving both projections. Traverse it to get the required walk.

**Graphs with unique shortest paths.** At any $D\ge2$ where all pairs at distance $D$ have a unique shortest path, every safe strong walk can be serialized into lazy moves. Indeed a blocked simultaneous move as above gives two shortest $x$–$y$ paths, one starting through $w$ and one ending through $z$. If they coincided, $d(w,z)\le D-2$ would contradict safety. In particular joint lazy and strong spans agree on geodetic graphs, using the source's lower bound of one for nontrivial connected graphs. On trees all three joint spans equal the radius by the diameter bound. The individual qualification at $D=1$ matters even on a path.

## Costs and checks

For each $x$ build just its local adjacency lists. Connect each list to its first member by a star. Save only one representative at each end of a bridge. For each ordered pair $x,z$ scan the two neighborhoods, using a distance table for membership in $F_x,F_z$. The sum of the scanned degrees is $4nm$. Lazy edges cost another $O(nm)$ in total. Local components can be labeled by breadth-first search and discarded before the next vertex. The at most $n^2$ copies and $O(n^2)$ links then suffice for the global component and parity tests. Counting distinct labels takes linear time in this graph using timestamp arrays. All-pairs breadth-first search costs $O(nm)$ once. Binary search in $[0,r]$ gives the stated complexity.

| Graph | Strong joint / individual | Active joint / individual | Lazy joint / individual |
|---|---|---|---|
| Five-vertex path | 2 / 1 | 2 / 1 | 2 / 0 |
| Four-cycle | 2 / 2 | 2 / 2 | 1 / 1 |
| Triangle with one leaf per vertex | 2 / 2 | 1 / 1 | 2 / 2 |
| Nine-vertex graph of Proposition 5.6 | 3 / 3 | 2 / 2 | 2 / 2 |

Run `python3 -I -B verify.py`. [The checker](verify.py) compares the two criteria with the full ordered configuration search at each positive threshold through the radius. There are 149,301 rule and threshold combinations on 27,476 connected labeled graphs through six vertices, plus 100 seeded connected samples and the examples above. [Local.lean](Local.lean) checks the tight distance calculation, parity slack and bit toggling with `lean -DwarningAsError=true Local.lean`. The structural arguments are written proofs. See also [the span-one characterization](../active-span-one/README.md).
