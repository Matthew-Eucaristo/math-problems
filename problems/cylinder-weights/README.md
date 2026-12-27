# Minimum stacks on a triangular cylinder of height seven

**Proposed result.** For every integer circumference $m\ge 2$, the minimum number of surviving stacks is

$$a_t(\mathrm{Cyl}(m,7))=\left\lceil\frac{13m}{7}\right\rceil.$$

For example, at $m=15$ there are 210 cells. We can finish with 28 stacks by joining blocks of lengths 7 and 8. To rule out 27, the important information is which cells the stacks have already occupied across a cut.

This is one height in [Hocquard, `9, question 12](https://arxiv.org/pdf/2612.32412v3#page=129). The proof adapts the column potential used for height five in [Proposition 7.15](https://arxiv.org/pdf/2612.32412v3#page=114) and its [computation](https://arxiv.org/pdf/2612.32412v3#page=115). It leaves the odd heights from nine onward and the requested hand proof at height five unresolved. The result is computer-assisted and carries no claim of priority.

## The board and the cut

Each triangular cell starts with one token. A move sends its whole stack to an adjacent cell holding at least as many tokens. An empty cell stays empty. Following the tokens to a final stack gives its *footprint*, the set of cells that built it. Different final stacks have disjoint footprints. Conversely, disjoint footprints can perform their own moves independently.

Use the paper's coordinates $(a,b,d)$ with $a$ modulo $m$, $0\le b<7$ and $d=0,1$ for up and down. Cell $(a,b,0)$ is adjacent to the downward cells at $(a,b),(a-1,b),(a,b-1)$ when those rows exist. Unroll the cylinder by allowing all integer $a$. Define

$$q=2a+b+d,\qquad i=7q+b.$$

At a fixed $q$ the seven possible rows form a slice. Given $q,b$, the parity of $q-b$ determines $d$. In these coordinates a cell has its two neighbors in the same row one slice away to the left and right. Within a slice the only edges join $i$ to $i+1$ when $i$ is odd and both are in the same slice. A column consists of two slices. A full turn advances $14m$ indices.

## Four blocks give the upper bound

Think of a block starting at index zero. Seven of the cells near its left edge already belong to the previous block. Their indices are

$$S=\{4,5,6,11,12,13,19\}.$$

The new stacks in a length-$l$ block occupy exactly

$$\big(\{0,\ldots,14l-1\}\setminus S\big)\ \cup\ (14l+S).$$

Thus the block takes seven cells at the next cut, exactly those the next block leaves free. All four blocks start and end with the same pattern.

| Length $l$ | Cells | Stacks | Legal moves |
|---:|---:|---:|---:|
| 2 | 28 | 4 | 24 |
| 3 | 42 | 6 | 36 |
| 7 | 98 | 13 | 85 |
| 8 | 112 | 15 | 97 |

[blocks.json](blocks.json) gives the ordered moves grouped by final stack. For instance, in the length-two block, send $18$ to $25$, $39$ to $32$, then $25$ to $32$. Two unit transfers make two pairs and the final transfer makes a stack of four. The cells $32$ and $39$ lie in the next copy of $S$. [Seven.lean](Seven.lean) checks the legality and the exact occupied sets of all four blocks.

Translating by $14l$ preserves adjacency. In a concatenation, every interior cut is filled exactly once. At the last cut, reducing the final copy of $S$ modulo $14m$ fills precisely the initial holes. No two used cells coincide under this reduction, even for $m=2$, so all moves survive projection.

Write $m=7s+r$ with $0\le r<7$. Use $s$ blocks of length seven. If $r=1$, replace the last seven by an eight, possible since $m\ge2$. For $r=2,\ldots,6$ use extra blocks of lengths two and three totaling $r$. These choices cost $13s+2r$ stacks for $r>0$, and $13s$ for $r=0$. This is exactly the displayed ceiling.

## Why fewer stacks are impossible

### All footprints can be listed

A final root receives from at most three neighbors. Each transfer at most doubles its mass, so the stack has at most eight tokens. Its merger history gives a tree on its original cells. Lift that tree starting at any copy of the root in the strip. Each vertex projects to its own original cell and thus distinct vertices lift to distinct cells. Translates by $14m$ of the lifted footprints partition the strip. This argument only lifts the tree edges actually used in the moves.

To list all possibilities, build rooted footprints by size. A singleton works. For size $k$ try every last transfer from an adjacent root of mass $j$ to one of mass $k-j$, where $1\le j\le k/2$. Combine every disjoint pair of such smaller rooted footprints. Induction gives both completeness and legality. Each footprint can be anchored at its final root. Translate it to every possible row and normalize its least $q$ to 0 or 1 by an even shift. After forgetting the root and removing duplicates there are **734** patterns including this parity.

### Score the cells one at a time

Scan the strip in increasing $i$. A state consists of the phase $i\bmod14$ and a bit mask. Bit $j$ marks cell $i+j$ if it belongs to a footprint already started. All earlier cells have been dealt with. Only a finite number of future cells can be marked, since each footprint has bounded span.

1. If bit zero is marked, shift right one place. No new stack starts.
2. Otherwise try every normalized footprint starting here in this phase that avoids the marked cells. Mark it in full and shift right one place. This starts one new stack.

Advance the phase modulo 14 in either case. Every cut in a periodic tiling is reachable from an empty mask at phase zero. To see this, start sufficiently far to the left to include all footprints crossing the cut. Place exactly those crossing footprints at their starting cells and fill other earlier cells with singletons. This gives the same mask at the cut. Hence generating all reachable states from the empty one includes every possible cylindrical solution, including those with no empty cut.

The lifted partition is periodic. Its walk returns to the same state after $14m$ steps, starting exactly $k$ footprints if the cylinder has $k$ surviving stacks. Each family of translates contributes one start per turn.

### An integer certificate on all transitions

Let $e$ equal 1 for a start and 0 for a shift without a start. Give an edge from phase $r$ the charge $7e-13\mathbf{1}_{r=13}$. [potential.cpp](potential.cpp) generates **3,430,418 states and 8,752,240 edges**. It starts all potentials at zero, relaxes the inequalities and then checks again without changing any value. On every edge $u\to v$ it verifies

$$\phi(v)-\phi(u)\le 7e-13\mathbf{1}_{r=13}.$$

The last pass checks the whole graph. Its validity does not depend on a guess about how many relaxation passes suffice. Summing around the walk cancels the potentials and gives $0\le7k-13m$. This matches the construction.

### Independent check in the opposite row order

[crosscheck.py](crosscheck.py) generates footprints by trying every legal move on connected sets of up to four cells. It uses these as branches at the final root. Each arriving branch has size at most four because it is at most half the resulting mass. Trying up to three disjoint branches in all legal orders therefore covers all possibilities.

The program scans rows from 6 down to 0 within each slice. For every starting state $s$ at phase zero, let $D_j(s)$ be the minimum number of starts over $j$ whole columns, with unrestricted final state. Starting with $D_0=0$, take the minimum over successor costs plus the cost of the current step, working backwards through the phases. On all **212,130** starting states the program finds

$$D_{28}(s)=D_{21}(s)+13.$$

Adding a constant to every terminal cost adds the same constant to every minimum. The identity therefore persists for every pair $j+7,j$ with $j\ge21$. Repeat any length-$m$ closed walk $t$ times. Its cost satisfies $tk\ge D_{tm}(s)\ge13\lfloor(tm-21)/7\rfloor$ for $tm\ge21$. Divide by $t$ and let $t$ grow to obtain $k\ge13m/7$ again.

## What can cell weights alone prove?

The best translation-invariant cell-weight bounds in heights five and seven, allowing negative weights and using all planar footprints, are $15m/11$ and $31m/17$ respectively. For $m\ge8$ even arbitrary cell weights on the cylinder cannot improve them. This explains why retaining the occupied cells across a cut helps.

| Height | Upward | Downward | Maximum per stack |
| --- | --- | --- | --- |
| 5 | 9, 4, 4, −2, 0 | 0, −2, 4, 4, 9 | 22 |
| 7 | 13, 8, 8, 3, 3, −4, 0 | 0, −4, 3, 3, 8, 8, 13 | 34 |

The first row of this table is the certificate already given on p. 115 of the paper. Total weights are $30m$ and $62m$. Dividing by the last column gives the claims.

The same enumeration by the last move, retaining every legal vertical placement, gives 193 and 301 distinct row profiles at the two heights. Checking the weights on those profiles proves the per-stack maxima.

## Why no cell weights can do better

For $m\ge8$ every listed planar shape projects injectively, since it spans at most seven horizontal steps along its tree. It remains constructible. Average any feasible weight assignment over all column translations. This preserves both its total and its cap per footprint, so row weights suffice.

A row profile records the upward then downward count in each successive row. For example, the height-five profile 0000002222 consists of two of each orientation in each of the last two rows. The following short lists give a multiset of feasible profiles, with multiplicities.

| Height 5 | Copies | Height 7 | Copies |
| --- | ---: | --- | ---: |
| 0000000112 | 4 | 00000000000132 | 2 |
| 0000002222 | 6 | 00000000002212 | 6 |
| 0000012122 | 12 | 00000000002222 | 3 |
| 0000221200 | 4 | 00000000012122 | 6 |
| 0000221210 | 4 | 00000000221210 | 4 |
| 0121220000 | 8 | 00000022220000 | 4 |
| 2110000000 | 3 | 00000121220000 | 6 |
| 2122000000 | 6 | 00002212100000 | 6 |
| 2212100000 | 12 | 00002222000000 | 4 |
| 2310000000 | 1 | 01212200000000 | 4 |
| | | 21220000000000 | 6 |
| | | 22121000000000 | 6 |
| | | 22220000000000 | 3 |
| | | 23100000000000 | 2 |

The first multiset has 60 members and covers every coordinate 44 times. The second has 62 members and covers every coordinate 34 times. Adding the corresponding inequalities, each with cap one, bounds the sum of the row weights by $60/44$ or $62/34$. Multiplication by $m$ proves optimality for additive weights. The multisets do not assert the existence of compatible placements.

## Reproduction and scope

Use Python 3.10+, g++ with C++20 and Lean 4.37.1. Keep assertions enabled. From this directory run

```sh
python3 -I -B verify.py
python3 -I -B crosscheck.py
lean -DwarningAsError=true Seven.lean
lean -DwarningAsError=true Weights.lean
```

- [verify.py](verify.py) checks the two weight certificates, generates the strip patterns and runs the C++ potential check. It checks every block against the Lean trees, then tests projected moves and exact coverage for every $m$ from 2 to 100. As a small separate example, if $m=6$ and $k=11$, total unused weight is $34\cdot11-62\cdot6=2$. Only 720 projected placements have slack at most two. Direct exact cover with that budget fails.
- [crosscheck.py](crosscheck.py) uses only the Python standard library and no files from the first computation. It rebuilds the strip graph and verifies the cost shift by exact integer comparisons.
- [Seven.lean](Seven.lean) checks all block trees, the existence of a concatenation of the required length and cost, and the abstract telescoping inequality for a closed walk. [Weights.lean](Weights.lean) checks two linear implications over integers. Scaling handles rationals and the same positive combinations work over the reals. The geometric correspondence, exhaustive graph checks and averaging arguments are outside the Lean proofs.
