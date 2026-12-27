# Minimum stacks on triangular cylinders

**Proposed exact counts.** At heights seven and nine the minimum numbers of surviving stacks for every integer circumference $m\ge2$ are

$$a_t(\mathrm{Cyl}(m,7))=\left\lceil\frac{13m}{7}\right\rceil,$$

$$a_t(\mathrm{Cyl}(m,9))=\left\lceil\frac{7m}{3}\right\rceil+\mathbf{1}_{m\in\{3,6,15\}}.$$

Try circumference 15. At height seven there are 210 cells and 28 stacks suffice. At height nine there are 270 cells. The first lower bound gives 35 stacks, but no configuration with 35 closes around the cylinder. Blocks of lengths 9, 2, 2 and 2 give 36 stacks in 234 moves.

These are partial results on [Hocquard, Section 9, question 12](https://arxiv.org/pdf/2612.32412v3#page=129). The proof adapts the column potential used for height five in [Proposition 7.15](https://arxiv.org/pdf/2612.32412v3#page=114) and its [computation](https://arxiv.org/pdf/2612.32412v3#page=115). Below we also give recurrences for every height when $2\le m\le8$, a hand bound for every odd height from five onwards and optimal additive bounds for the odd heights through 101. The exact counts use computation. General odd heights from eleven onward and the requested hand proof at height five remain unresolved here. No claim of priority is made.

## The board and the cut

Each triangular cell starts with one token. A move sends its whole stack to an adjacent cell holding at least as many tokens. An empty cell stays empty. Following the tokens to a final stack gives its *footprint*, the set of cells that built it. Different final stacks have disjoint footprints. Conversely, disjoint footprints can perform their own moves independently.

Use the paper's coordinates $(a,b,d)$ with $a$ modulo $m$, $0\le b<h$ and $d=0,1$ for up and down. Cell $(a,b,0)$ is adjacent to the downward cells at $(a,b),(a-1,b),(a,b-1)$ when those rows exist. Unroll the cylinder by allowing all integer $a$. Define

$$q=2a+b+d,\qquad i=hq+b.$$

At a fixed $q$ the $h$ possible rows form a slice. Given $q,b$, the parity of $q-b$ determines $d$. In these coordinates a cell has its two neighbors in the same row one slice away to the left and right. For odd $h$, within a slice the only edges join $i$ to $i+1$ when $i$ is odd and both are in the same slice. A column consists of two slices. A full turn advances $2hm$ indices. We first work at height seven and then change the height and the blocks.

## Height seven with four blocks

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

## The lower bound at height seven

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

## Height nine and the three exceptional circumferences

At height nine a natural lower bound is $7m/3$. Equality forces every single step of a scan to attain its potential inequality. A row of small local choices can fail to close up around a cylinder. Here this happens at $m=15$ even though it works at 9 and 12.

### Six compatible blocks

Use $S=\{0,1\}$ and replace $14l$ by $18l$ in the block rule above. The moves in [nine.json](nine.json) occupy the entire interval from $2$ through $18l+1$ inclusive. Thus the last two cells in a concatenation wrap back to the two initial holes. [Nine.lean](Nine.lean) checks the six blocks.

| Length $l$ | Stacks $k$ | Moves | Excess $3k-7l$ |
| ---: | ---: | ---: | ---: |
| 2 | 5 | 31 | 1 |
| 3 | 8 | 46 | 3 |
| 5 | 12 | 78 | 1 |
| 8 | 19 | 125 | 1 |
| 9 | 21 | 141 | 0 |
| 12 | 28 | 188 | 0 |

The last column adds under concatenation. This makes the rounding transparent.

- When $m\equiv2\pmod3$, take as many nines as possible and one block of length 2, 5 or 8. The excess is one.
- When $m\equiv1\pmod3$, take a two and apply the preceding rule to $m-2$. The excess is two.
- When $m=3q$, solve $q=3a+4b$ by taking $b$ to be the remainder of $q$ modulo 3. Then $q-4b$ is a nonnegative multiple of 3 except for $q=1,2,5$. Use $a$ nines and $b$ twelves for excess zero.
- Use $3$, $2+2+2$, and $9+2+2+2$ for the three exceptions. The excess is three in each case.

### Lower bound and obstruction to equality

Lift the trees and scan as for height seven, now with $i=9q+b$ and 18 phases. There are 1,006 normalized footprints. For a step $u\to v$ from phase $r$, set $c=3e-7\mathbf{1}_{r=17}$. The code in [nine.cpp](nine.cpp) constructs an integer function $P$ and verifies on all **445,608,447 edges** between **172,268,488 states** that

$$P(u)\le c+P(v).$$

One can use $\phi=-P$ to recover the earlier sign convention. The total slack on a closed walk is $3k-7m$. Thus $k\ge\lceil7m/3\rceil$. If $3k=7m$, every edge must be tight.

At phase zero let $R$ relate two cuts when there is an 18-step path of tight edges from one to the other. Start with all cuts and replace the set by its image under $R$ until stable. The sets decrease, and a closed walk retains every vertex since its predecessor is retained. This leaves 22,602 cuts and 81,351 ordered pairs. Start with the identity relation and multiply by $R$ over the Boolean semiring, allowing repeated vertices. Count the diagonal entries equal to one.

| Columns | 3 | 6 | 9 | 12 | 15 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Cuts admitting a return | 0 | 0 | 1,476 | 1,176 | 0 |

These count starting cuts, not distinct partitions. The zeros rule out equality at all three exceptions. The constructions already settle every other circumference.

### Checking the computation from the other direction

[nine.py](nine.py) compares the last-move enumeration with the incoming-branch enumeration after reversing each slice. [reverse.cpp](reverse.cpp) scans in that reversed order, checks prefix inequalities $P(v)\le P(u)+c$ and deletes states with no tight successor. It retains 22,898 phase-zero cuts. To test a return of length $m$, it intersects the cuts reachable in $\lfloor m/2\rfloor$ columns with the cuts that can reach the start in the remaining columns. The five diagonal counts agree. The two computations share the mask and edge builder in [transfer.hpp](transfer.hpp).

## Turn the board and fix the circumference

For a small circumference it is cheaper to scan along the axis of the cylinder. Here is an exact recurrence for **every height** for each indicated $m$. Write $F(h)=a_t(\mathrm{Cyl}(m,h))$ for the fixed $m$. Read the first values from left to right, starting at $h=1$. For $h\ge h_0$ use $F(h+p)=F(h)+c$.

| $m$ | Masks at a cut | $h_0$ | $p$ | $c$ | Values through $h_0+p-1$ |
| ---: | ---: | ---: | ---: | ---: | --- |
| 2 | 46 | 1 | 2 | 1 | 1, 1 |
| 3 | 325 | 3 | 4 | 3 | 2, 2, 3, 4, 5, 5 |
| 4 | 2,322 | 2 | 2 | 2 | 2, 2, 4 |
| 5 | 16,149 | 5 | 4 | 5 | 3, 3, 5, 6, 7, 8, 10, 11 |
| 6 | 112,363 | 11 | 2 | 3 | 3, 3, 6, 6, 9, 9, 12, 12, 15, 15, 18, 18 |
| 7 | 781,148 | 9 | 4 | 7 | 4, 4, 7, 8, 10, 11, 13, 15, 17, 18, 20, 22 |
| 8 | 5,426,642 | 13 | 2 | 4 | 4, 4, 8, 8, 12, 12, 15, 16, 19, 20, 23, 24, 27, 28 |

For example $F(17)=F(9)+2\cdot7=31$ at circumference 7. The start $h_0$ records a vector identity and need not be the earliest point at which the single sequence repeats up to a shift.

Normalize each planar footprint so that its lowest row is 0. Try all $m$ horizontal translates modulo $m$ and discard projections identifying two cells. The tree lift proves completeness. Conversely an injective projection preserves each move. We get 175 distinct masks for $m=2$ and $136m$ for each other listed circumference.

Number the cells by $2(bm+a)+d$, using representatives $0\le a<m$. Start with an empty mask and scan $2m$ cells per row. Use the same two transition rules as before. A footprint may temporarily mark cells beyond the top, but after the final row we require an empty mask. Such a mark could never have been cleared before this cut. Thus paths with both endpoints empty are precisely covers, with cost one per footprint.

Let $v_h$ store the minimum cost to reach each cut mask after $h$ rows, initially zero at the empty mask and infinity elsewhere. Its empty component is $F(h)$. One full row applies the same operation $T$ regardless of height. Each entry of $T(v)$ is the minimum of input entries plus fixed path costs. It follows that $T(v+c)=T(v)+c$. The program checks **all entries** of $v_{h_0+p}=v_{h_0}+c$ for each table row. Applying $T$ repeatedly proves the infinite recurrence.

[rings.py](rings.py) compares the projected shape sets of the two enumerations and calls [rings.cpp](rings.cpp) in both orders within each row. They share the transition code. The footprint span proved below ensures that four rows suffice and that the nine-row catalogue includes every required shape.

## A hand bound for every odd height

Write $h=2s+1$ with $s\ge2$. Assign these weights to the two cells of row $b$ in each column,

$$U_b=s-\lceil b/2\rceil,\qquad D_b=\lfloor b/2\rfloor.$$

We will prove a cap of $4s-2$ per footprint. Each orientation contributes $s^2$ per column. Thus the minimum is at least

$$\left\lceil\frac{s^2 m}{2s-1}\right\rceil
=\left\lceil\left(\frac h4+\frac1{4(h-2)}\right)m\right\rceil.$$

This gives an explicit constant for Proposition 7.15(1). At height five this argument gives only $4m/3$ before rounding. It falls short of the requested hand proof of $7m/5$.

### Why five rows suffice

Each final root receives branches of sizes at most 1, 2 and 4, in that order. A branch root reserves its edge to its parent. It can receive at most twice. Hence a branch of four must consist of two pairs, each with one cell of each orientation. A branch of three is a path with at most two cells of each orientation. Including the root, each orientation thus occurs at most four times.

A path in a merger tree spanning five rows would require at least four upward row changes, separated by at least one other edge each since each cell has at most one edge changing row. This needs seven edges. It would use the whole tree of eight vertices, whereas such a tree has a root of degree three. Thus the footprint occupies at most four consecutive rows.

It fits in a window of five rows starting at some even row $2a$. Round the lowest row down to an even integer and cap it at $h-5$. Relative to the height-five weights, every up cell in this window gains $s-2-a$ and every down cell gains $a$. Both are nonnegative. Together they add at most $4(s-2)$, so a cap of 6 on the short window gives the claimed $4s-2$.

### The five-row calculation by hand

The up weights are $(2,1,1,0,0)$, the down weights $(0,0,1,1,2)$. For a neighbor $v$ sending to its parent, write three digits for upper bounds $A_0,A_1,A_2$ on the weight of a branch of size at most 1, 2 or 4. If $w$ denotes cell weight, then $A_0(v)=w(v)$. For $A_1$ add the largest weight of a neighbor other than its parent. For $A_2$ add the largest $w(u)+A_1(z)$ over distinct remaining neighbors $u,z$, where $z$ now excludes $v$. Allow missing terms of weight zero. This is an upper estimate since it can ignore collisions. All weights are nonnegative.

For an up root the two horizontal branches have the same bounds H. There may also be a vertical branch V. Add the root and the digits for successive receipts in the most favorable order, using each edge at most once. With two neighbors use only the first two positions.

| Row | Root | H | V | Upper bound |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 2 | 023 | — | 4 |
| 1 | 1 | 013 | 024 | 6 |
| 2 | 1 | 123 | 012 | 6 |
| 3 | 0 | 113 | 124 | 6 |
| 4 | 0 | 222 | 112 | 6 |

For example, row 1 with order H, H, V gives $1+0+1+4=6$. Reversing rows and interchanging orientations gives the same table for down roots. This proves the cap by hand.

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

## Optimal cell weights through height 101

The same two-sided test gives the following finite table. Let $B_h$ be the best per-column lower bound obtained by assigning cell weights with sum at most one on each planar footprint. For $m\ge8$, averaging proves it is optimal among all such assignments on the cylinder. For smaller $m$ it is still a valid lower bound per column. Round $mB_h$ up.

| Odd heights $h$ | $B_h-h/4$ |
| --- | --- |
| 5 through 13 | $5/(12h-16)$ |
| 15 through 31 | $9/(28h-112)$ |
| 33 through 77 | $23/(84h-672)$ |
| 79 through 101 | $65/(252h-3024)$ |

At height nine this gives $53/23$, strictly below $7/3$. For circumference 15, weights give only 35 stacks after rounding. Testing which cuts can close rules out 35. The formulas in this table are certified separately at each listed odd height. No extrapolation beyond 101 is assumed.

For heights 5 and 7 see the explicit multisets above. For the remaining heights [weights.json](weights.json) records four fields per height, in order.

1. The downward weights in row order. Reverse them for the upward weights.
2. A positive integer cap $C$ for each footprint.
3. An integer $d>0$ specifying the multiplicity of coverage.
4. Pairs $[i,n]$ referring to the zero-based lexicographic order of distinct row profiles at this height. Take $n$ copies of that profile and $n$ copies of its reversal. Reversing the vector reverses rows and swaps orientations.

[verify.py](verify.py) generates the profiles, tests every weight inequality and sums the recorded multisets. Each coordinate occurs $2d$ times. If there are $N$ profiles with multiplicities and the sum of the proposed row weights is $W$, the check is $NC=2dW$. Consequently any cap-one weighting has total at most $N/(2d)$ per column, and the displayed weights divided by $C$ attain it. A linear program helped find the lists. Only integer and rational arithmetic is needed to check them.

## Reproduction and scope

Use Python 3.10+, g++ with C++20 and Lean 4.37.1. Keep assertions enabled. From this directory run the shorter checks first.

```sh
python3 -I -B verify.py
python3 -I -B crosscheck.py
lean -DwarningAsError=true Seven.lean
lean -DwarningAsError=true Nine.lean
lean -DwarningAsError=true Weights.lean
```

- [verify.py](verify.py) checks the weights, generates strip patterns and runs the height-seven potential check. It checks all ten blocks against the Lean trees, then tests projected moves and exact coverage at both heights for $m=2$ through 100. At height seven, if $m=6$ and $k=11$, the unused weight is $34\cdot11-62\cdot6=2$. Only 720 placements have slack at most two. A separate direct cover test fails with that budget.
- [crosscheck.py](crosscheck.py) runs the independent height-seven computation using only the Python standard library.
- [Seven.lean](Seven.lean) and [Nine.lean](Nine.lean) check the block trees, assembly arithmetic and abstract closed-walk inequalities. The height-nine exception lemma assumes the three exclusions. [Weights.lean](Weights.lean) checks the two earlier linear implications at heights five and seven. Lifting trees, proving the correspondence with tilings, the exhaustive graph calculations, the recurrence tests and the general weight arguments are outside the Lean checks.

Run the larger checks separately, one at a time. Allow several minutes and several GiB of memory per scan. The last command for circumference eight is the most expensive. A machine with 16 GiB of memory is recommended.

```sh
python3 -I -B nine.py
python3 -I -B nine.py --reverse
python3 -I -B rings.py 2 3 4 5 6 7
python3 -I -B rings.py 8
```

The scripts compile temporary executables and need no downloads or optimization packages. All counts concern different cases or checks of this one question.
