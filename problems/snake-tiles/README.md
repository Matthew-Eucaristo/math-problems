# A snake that has to fill larger and larger squares

Picture a path that goes through every cell of a square, entering and leaving at the middles of two sides. Replace each cell with a smaller copy of the same idea, using the entry and exit dictated by the path. We want to **force the replacement to run backwards**. On seeing a sufficiently long path we must be able to group cells into squares, contract each square to a single step of the description and do it all again.

These are proposed answers to three questions in [Andrey Marikov, Section 8](https://arxiv.org/pdf/2612.24925v1#page=9).

| Problem | Conclusion | Extra ingredient |
|---|---|---|
| 1 | An explicit finite family has infinitely many avoiders and no eventually periodic avoiding snake. | Repeated contraction |
| 3 | Deciding whether an eventually periodic avoiding snake exists is undecidable. | Allow contraction to stop only after a successful computation |
| 2 | Deciding finiteness of the avoiders remains undecidable for some absolute bound on the number of forbidden polyominoes. | Put outputs on columns numbered by powers of two |

All three use forbidden snakes. We allow closure under rotations and reflections, so the answers work under all three conventions of the paper. The bound for Problem 2 is huge. The input-dependent part needs at most **24 snakes before symmetry closure**. Their lengths grow with the input. The common fixed part for that reduction is also finite.

The proof has two constructions. The first turns labeled paths into ordinary snakes using bumps along the sides. The second gives the actual labels by a finite circuit. The last two sections add computations to those labels. Code below describes the finite rules and checks examples. It does not enumerate the enormous forbidden lists.

## 1. Turning all neighbor tests into geometry

A **tile** has an entry side, a different exit side, and one color on each of its four sides. A strong path uses distinct points of the unit square grid, carries one tile per point, and follows the designated entries and exits. At the first and last point only the connections actually made are required. Whenever two occupied points share a side their colors there must agree, even if they are far apart in the path order.

Here is a variation of [Marikov's encoding in Section 4](https://arxiv.org/pdf/2612.24925v1#page=4). The extra issue is enforcing the tests *away* from consecutive steps. Everything in this section works for any fixed finite supply of tiles.

### One tile inside a square

Choose injective binary codes of fixed lengths $J,K\ge1$ for whole tiles and colors respectively. Use least significant bit first. Set
$$m=64(1+J+K),\quad a=m/4,\quad b=m/2.$$
Each tile gets a square of cells $[-m,m]^2$ with pitch $2m+1$. Visit the entry midpoint, trace the following axis-parallel segments and finish at the exit midpoint. Include every integer point along each segment.

* From west to east, start at $(-m,0)$ and go to
$$(-b,0),\ (-b,m-2),\ (b,m-2),\ (b,0),\ (-a,0),$$
$$(-a,2-m),\ (b+8,2-m),\ (b+8,0),\ (m,0).$$
* From west to north, start at $(-m,0)$ and go to
$$(0,0),\ (0,-a),\ (-a,-a),\ (-a,2-m),$$
$$(m-2,2-m),\ (m-2,b),\ (0,b),\ (0,m).$$
* Reflect the second path in the horizontal axis for west to south. Rotate these three templates to obtain all other entries.

Make the next two changes **after** choosing the template. A bump of height $h$ and width $w$ replaces $w$ forward steps by $h$ steps to one side, $w$ forward and $h$ back.

1. After five steps put height-one bumps on the left of the entering arm. The widths in order are $2,3,8+j$, then $4+$ each tile bit. Here $j=0,1,2,3$ means entry from east, north, west, south respectively. Leave exactly seven forward steps between bumps.
2. Along each of the two unused sides the path runs two units inside the square, covering tangential coordinates from $-a$ through $a$. For color bit $v$ at index $i$ starting at zero, put an outward bump of height and width two on the interval $[t,t+2]$, where
$$t=8(2i+1+v') .$$
Use $v'=v$ on east and north and $v'=1-v$ on west and south. Measure the tangential coordinate in the global positive direction, $y$ on vertical sides and $x$ on horizontal sides, irrespective of travel direction.

The resulting path still passes through the center. It is neighbor-avoiding. Indeed, the two templates have no crossings, with nonincident segments separated by at least eight units. The first decoration uses less than the first $b-5$ units and stays within one of its arm. The other intervals end strictly before $a$ and are separated by at least six. An individual bump of width at least two leaves its two ends nonadjacent. These observations also show exactly which cells are on the boundary. There is just the midpoint on a used side, and just the indicated three-cell intervals on an unused side.

Append the one step through the exit into the next square to make a **block**. A compatible concatenation requires matching entries, exits and colors of successive tiles only. Do not impose any global path condition in forming this language.

In a concatenation which is a snake, complete blocks cannot revisit a square, since all use its center. If two squares with unused facing sides have different colors, some bit differs. The two intervals for that bit coincide across the boundary, making a forbidden contact. If the colors agree, all facing intervals are disjoint. For interior blocks a used side always leads to the actual predecessor or successor. Thus after trimming the ends, the labels of a snake give a strong path. Conversely, trace a segment strictly inside a strong path, omitting the final connecting step. The result is a snake. This also holds for a whole filled square when the first entry and last exit point out of it. In these cases no unused end connection faces the other end, and a midpoint cannot touch an unused interval.

### A finite forbidden list and unambiguous reading

Take $B=(2m+1)^2$, an upper bound in moves for a block including its connector, and $L=5B$. Keep the length-$L$ factors of compatible concatenations in all 16 frames, allowing the eight grid symmetries and reversal of travel. Forbid every snake of $L+1$ cells whose move word is absent. Call this finite family $F_0$. Both readings of a snake give the same decision. Checking concatenations of at most $L+2$ blocks suffices.

Here are details of synchronization. The only maximal straight runs of length one are the rises and falls in the entry decoration. Among successive unit runs, the intervening lengths include $2,7,3$ exactly at the beginning of a marker, and never $3,7,2$. Neither a block joint nor a side test creates a unit run. Hence a complete marker determines the direction of reading. The width $8+j$ then gives the absolute entry, and the left-hand choice determines the frame. The start is five moves before the first rise. Reading the remaining bits identifies the entire tile.

Two consecutive length-$L$ windows overlap in more than three full block lengths. In any allowed reading their overlap contains a complete marker, with its flanking moves, so they agree on direction and frame. All complete markers there give identical positions and labels. In particular, along a long avoiding word the starts in the interior are spaced at most $B$ apart. Each such start, the entire block and the next marker fit in one window, fixing the predicted joint and compatibility. Equivalently one may discard $2L$ moves at each end and then trim to consecutive complete blocks. The number left tends to infinity with the word length. In the other direction a traced compatible path avoids $F_0$, since each length-$L$ factor is kept and a connected subset of a snake is an interval of its path.

We will also use the synchronization fact for a **whole decorated segment**, starting at its first entry and ending at its last exit. Any occurrence in a traced concatenation in any frame must recover the same ordered labels, aligned at the same block starts in the reading direction. The first marker fixes the frame even when the segment starts at the very first cell.

Finally, arbitrarily long avoiding snakes suffice for infinitely many avoiders. Conversely, connected subsets of the lattice of bounded graph diameter have bounded size. A shortest path between two distant cells is induced, so unbounded avoiders give arbitrarily long avoiding snakes. This is also [Marikov's Theorem 3.3](https://arxiv.org/pdf/2612.24925v1#page=3).

## 2. A finite tile set whose squares decode to tiles

We use the idea of [self-simulating tiles of Durand, Romashchenko and Shen, Section 2](https://arxiv.org/pdf/0910.2415v7#page=5) and the space-filling property of Kari's paths, discussed in [Barbieri and Bitar, Example 5.9](https://arxiv.org/pdf/2611.36593v1#page=40). We specify a circuit here to make the family explicit and to control exactly what data can be read back inside a single square. No preexisting tileset is needed as input.

Write $N=3125=5^5$. A shape is an ordered pair of distinct sides. For each shape fix a Hamiltonian path in an $N\times N$ square from the first side midpoint to the second. Start with the following two $5\times5$ paths, with first cell $(0,2)$ in coordinates $0,\ldots,4$.

| Exit | Moves |
|---|---|
| East | `EENWWNEEEESWSSWWWSEEEENN` |
| North | `EEESWWWSEEEENNNNWSWWWNEE` |

Each visits all 25 cells once. Use the same reflection and rotations as above. Substitute a fresh $5\times5$ path at each cell, with the sides dictated by that visit. Opposite midpoints line up. Four substitutions give the required paths.

### The information on one tile

An ordinary tile has a record
$$D=(q,\sigma,u)$$
and four signals $w_E,w_N,w_W,w_S$. The position $q=(x,y)$ is in $\{0,\ldots,N-1\}^2$. The shape $\sigma$ and a finite tag $u$ are common to the square. Initially the tag has one possible value. The tile's own entry and exit $h(D)$ are the sides used at $q$ by the Hamiltonian path for $\sigma$, including the exterior sides at its endpoints. Write $s(D)$ for a specified update of $u$ using $q$. In the one-tag case this is constant.

Edge colors are pairs $(f_i(D),w_i)$. The first component on an internal edge records the axis, position of the lower or left endpoint, shape and tag. Both sides of the edge use the same convention. An exterior edge uses a disjoint set of colors, recording no traffic or the compass direction of the crossing at an entry or exit midpoint. These colors ensure agreement of position within a square, and of path connections when two full squares abut.

Along a path following the arrows, the position advances modulo $N$ with every step. This holds even across the boundary because all crossings are at midpoints. Thus the squares really do have a common alignment. Within one square the path follows the prescribed Hamiltonian order. After a possible initial partial square, every square traversed before a final partial one is visited in full. Distinct full visits cannot use the same square.

### The requirement inside a full square

The signals enforce the following rule. There must be one **parent tile** $(D',w')$ satisfying the very same tile rules, such that
$$ (\sigma,u)=(h(D'),s(D')). $$
On each side the only signals exposed are $f_i(D')$ and $w'_i$ on two designated ports. Each valid parent has exactly one such expansion. A full square determines its parent, including all four signals.

The next paragraphs give a finite implementation. In particular, testing validity of a parent will not require assuming this requirement at the next scale.

### Local gates and their placement

Only one of 22 gate names is assigned at each position $q$. All signals use the same integer alphabet containing zero, positive codes for all records, gate indices and the first edge colors. For example, enumerate ordinary records starting at one in order of tag, shape, $y$, $x$, using directions east, north, west, south in that order. With $M$ ordinary records, take $0,\ldots,32+2M$. Number internal edge colors from 32 by twice the zero-based record index of the lower or left endpoint plus the axis bit. Smaller codes suffice for exterior edges. Names are ordered as in [hierarchy.py](hierarchy.py).

Each gate tests a relation on its four incident signals. A missing leg is required to be zero.

* Idle requires all zero. A join equates the signals on a specified pair or triple of legs. There are ten choices. A crossing independently equates opposite legs.
* Seven unary gates take west input and east output. They give the gate index at the input record's position, saturated decrement, the indicator of input one, or one of the four functions $f_i$. Record lookups on invalid codes give zero. Gate indices start at one.
* Mask passes the south input to the east if the west input is one, returning zero otherwise.
* Relation accepts all zero or requires a valid ordinary record $A$ on the west and a valid record $C$ on the east with $(\sigma(A),u(A))=(h(C),s(C))$. Its north and south legs are zero.
* Head is the single gate using its own record. The west input must be a valid record $C$ with $(\sigma,u)=(h(C),s(C))$ for the square it is in. The other three legs are zero.

Here a valid **record** just means an in-range code. Every gate except Head accepts the all-zero tuple.

Build the following fixed circuit with five free values $D',w'_E,w'_N,w'_W,w'_S$.

1. Feed $D'$ to Head, to the four edge lookups for the first ports and to the gate-index lookup. Send the four $w'_i$ to the second ports.
2. From the index form 22 control bits by testing for one and successively decrementing. Head has required a valid record, so exactly one bit is on.
3. For each name, mask all four $w'_i$ by its bit. Apply a physical gate of that name to the resulting four signals, except for Head. For Head put the masked $D'$ and masked west input into Relation, and force the other three masked inputs to zero using Idle.

All nonselected tests pass on zeros. The selected test checks exactly the parent gate at $D'$. In particular a simulated Head is checked by Relation, with the correct parent record as first argument. The index lookup is a finite table of **names** at coordinates. The layout below can be drawn before filling in a single lookup value. This removes any recursive definition of a predicate.

For precision, here is the wiring convention implemented by `circuit` and `layout` in [hierarchy.py](hierarchy.py). Put the 161 logic stations in construction order at $(20+10j,16)$ for $0\le j<161$. At a station with abscissa $X$, bring its four legs to vertical lines as follows.

| Leg | Route to its vertical line |
|---|---|
| East, west | Go four units horizontally in the given direction |
| North | Go straight up |
| South | Go down two, right two, then up through the east run |

Number the five variables from zero, followed by the computed values as they are created. Give variable $v$ one horizontal wire at height $32+v$ between its extreme pin columns. Attach all its vertical lines there. The two ports on west and east have heights 6 and 8. Go in by the same distance and then up. The north and south ports have abscissas 2 and 4. North goes down to its wire. From the south go up to heights 1 and 3 respectively, right to columns 10 and 12, then up.

All 142 wires have distinct heights, and the vertical lines at the stations are in disjoint sets of columns. The short south and north leads at the same abscissa are separated by the wire region. Use joins at bends and branches, independent crossings at intersections and Idle elsewhere. The outer lanes do not reach any station. This gives a concrete finite map from coordinates to names. The [independent check](independent.py) recovers the 142 connected sets of pins from those names and checks every prescribed connection.

The free values are recoverable at the Head input and the four second ports. Every remaining wire is forced by them. This proves the expansion requirement, including uniqueness. In the reverse direction, expanding adjacent matching parents produces full matching sides. The two ports compare the parent colors, the other signals are zero and the first components match by the parent's traffic. In particular, *all* side contacts of full squares pass the parent test.

### Contraction and the answer to Problem 1

Start with an ordinary tile at an idle position with zero signals. Expand it $j$ times. The filled square of side $N^j$ has a Hamiltonian path, since each substitution uses the correct entry and exit. The geometric tracing gives arbitrarily long snakes avoiding the explicit $F_0$ of Section 1. To specify the binary labels one can pack the zero-based record index and the four signals in mixed radix, and pack each color pair in the same way, using the fixed lengths in `encode` in [geometry.py](geometry.py).

Conversely, from a long strong path discard at most two partial squares and contract the full ones. The result is a strong path by the port tests and midpoint matching. From $k$ tiles we retain at least $k/N^2-2$ parent tiles. Iterating for any fixed $j$, every sufficiently long such path contains all the positions of some square of side $N^j$.

An eventually periodic snake has a periodic tail with nonzero displacement. All its cells lie in a strip of finite width, since the tail is a union of translates of one finite segment along one direction. But its arbitrarily long segments would contain the centers of arbitrarily large square arrays at pitch $2m+1$, by synchronization and contraction. Such arrays have unbounded width in every direction. This contradiction proves the first answer.

## 3. When can a periodic path exist?

For Problem 3 use a variant of the same tile set. Add one special record called Stop. It has west entry, east exit, Idle signals, and a new first edge color on all sides compatible only with Stop. It is a possible parent record in every lookup, with the gate index of Idle. Relation still requires its first nonzero argument to be ordinary. This is correct since a tile checking Head must be ordinary.

Give an ordinary square a tag consisting of a subset of its four sides, called walls. At position $q$, let $s(D)$ be the walls incident to that cell. On exterior edges include the wall bit in $f_i$. For Stop, $s(D)$ consists of all four sides. The same circuit applies. Matching parents have the same wall status at a shared edge, so their expansions fit. Descendants of Stop at depth $j$ have walls precisely on the outside of the $N^j$ square. This follows by induction since a wall passes to just the children lying along it.

### A finite computation test at ground level

Fix a deterministic machine with a one-sided tape, starting at the left end on blanks. We use the usual undecidability of its blank-input halting problem. Let it freeze when halted. Add one layer of finite labels and colors **only on the actual tiles**, outside the circuit's record and signals. It is checked on all contacts by the geometry of Section 1. Erase it before any contraction.

A walled square is required to be a space-time table with the first row at the bottom. A tape cell symbol includes the control state if the head is there. On a row, each tile stores the three symbols centered there, using a sentinel beyond a wall. Horizontal colors match the two-symbol overlaps, with neutral colors at walls. Bottom centers are blank, with the initial head exactly at the left wall. At a step the next center is a function of three old symbols, since the head moves at most one cell. Match that output above to the next tile's center below. Reject exits through the right wall. On the top row require no nonhalting head. No update out of the top row is needed. Use neutral colors at the bottom and top walls.

These are all finite local tests. In particular the top test works because the first row has exactly one head and each transition preserves that fact. An accepting square gives actual halting. If the machine halts, every sufficiently large square works.

### The two implications

If the machine halts, take a doubly infinite horizontal line of Stop tiles and expand uniformly to a sufficient depth. Each resulting square can carry the same accepting computation. The walls separate the tables. The traced path is a periodic avoiding snake.

If there is an eventually periodic avoiding snake, take arbitrarily long segments in its periodic strip and decode strong paths. A Stop at any contraction stage exhibits a whole square of its descendants on the actual tiles. All adjacencies there were checked, so its computation proves halting. If no Stop occurs, we may contract to any fixed depth by starting with a sufficiently long segment. This again contradicts the strip width. A decision algorithm for existence of such a snake would therefore decide halting.

## 4. A bounded number of forbidden snakes

For Problem 2 remove Stop and the walls. We now fix **one** machine and **one** system of tile rules for all inputs. We will be able to forbid a specific machine output by excluding finitely many segments, with a constant bound independent of the index.

### What the fixed machine prints

Number tape cells $0,1,\ldots$. A deterministic enumerator on a blank one-sided tape runs the machines of a fixed effective enumeration on blank input by dovetailing. For every index $n\ge1$ found to halt, it sets a permanent bit at tape position $2^n$. It never sets any other bits. This is an ordinary computable procedure. Take successively larger finite simulation stages, and use a separate output track initially all zero, setting a bit only when the head reaches its destination. Use unit head moves, starting at zero, and continue forever. The set of printed indices is undecidable.

In a computation with $2^r$ cells and $2^r$ rows, read the output track after exactly $2^r-1$ moves. The head can never have stepped beyond the available tape in that time. Thus each such table is determined by a bounded simulation. A bit ever set is set in every sufficiently large such table.

### Where to put all these computations

Inside a square obtained by expansion, coordinates have base-$N$ digits, with digit zero the finest. A rank-$r$ tile represents an $N^r$ square of ground tiles. Its own position gives digit $r$. Whenever that position is $(3,3)$, use the square for a computation of the above size. Choose the columns whose $r$ lower digits are all in $P=\{1,2\}$, and choose rows in exactly the same way. There are $2^r$ of each, in their usual increasing order. Run signals along each such line across the square, doing the computation at the intersections.

**Different grids do not interfere.** If a smaller triggered square is inside a larger one, its two digits at the smaller rank are both 3. Every point of that smaller square therefore lies off every selected line of the larger grid. Squares at the same rank are disjoint. This leaves room for computations of every finite size even though the alphabet is fixed.

### How to recognize the lines with finite tags

For two sets $S,T$ of possible digits use a bit $U(S,T)$. It says that at some rank the digit pair is $(3,3)$, with all lower horizontal digits in $S$ and all lower vertical digits in $T$. Write $*$ for all digits, $z=N-1$ and a single digit for its singleton. Use the following twelve tests.

| Tests at the site | Meaning |
|---|---|
| $(P,*),(*,P),(P,P)$ | Vertical line, horizontal line, intersection |
| $(0,P),(z,P),(P,0),(P,z)$ | Ends on the four boundaries |
| $(1,P),(2,P),(P,1),(P,2)$ | First and last selected columns and rows at intersections |
| $(1,2)$ | First column with last row, also used to identify a target |

The common tag $u$ records these bits for the digits strictly above the present position. The bit of $s(D)$ is true precisely when
$$q=(3,3)\quad\text{or}\quad (x\in S,\ y\in T,\ u(S,T)=1).$$
This is a finite lookup in the preceding circuit. At ground level consult $s(D)$. When expanding a seed, start with all bits false above it. The digit interpretation follows by induction. Inside any complete triggered square the update at $(3,3)$ has already set every bit to one, so the interpretation **there** is forced independently of any unspecified digits above the square.

### The local computation layer

Use a ground-level auxiliary layer as in Section 3. It has a single inactive value off the lines. Consecutive intersections along a line communicate by copying the signal unchanged through the intervening sites. At intersections match the horizontal two-symbol overlaps of triples. Use the first and last selected columns as the ends of the tape, and the first selected row for the initial centers. At the last selected row send the current output bit upward in place of a transition. The vertical signal from there to the top of the square is that bit. At a line end facing out of the square export a neutral color, independently of the incoming signal. The stretches before the first active row and before and after the active columns carry the neutral signal. For rank zero the unique site is both first and last in both directions.

One may store exactly the triples at intersections and the copied symbol on each intervening site, computing edge colors from them and the tag. This gives no free decoration on completed grids. For a vertical output bit use two symbols distinct from the neutral symbol. Bottom, top, left and right tests apply to the indicated line, using the boundary flags in the table. Together with the structural tile this gives a fixed finite alphabet, to which we apply Section 1 once to obtain $F_0$.

### Isolating an index with at most 24 extra shapes

Fix input $n\ge1$. In a rank-$r$ computation with $r>n$, take the rank-$n$ subsquare specified as follows.

| Digit(s) | Horizontal | Vertical |
|---|---:|---:|
| $r$ | 3 | 3 |
| $n+1,\ldots,r-1$ | 1 | 2 |
| $n$ | 2 | 4 |
| Below $n$ | free | free |

Digit 4 puts this subsquare strictly above the last selected row and away from the cap at the outer boundary. There are no horizontal signals of rank at least $n$ inside it. The selected columns of rank $r$ passing through it have indices
$$2^n,\ 2^n+1,\ \ldots,\ 2^{n+1}-1,$$
because replacing each selected digit 1 by 0 and 2 by 1 gives the binary column index. Only the **first** of those columns can ever carry a one. For example, $n=2$ isolates the four columns numbered 4 through 7, and only 4 is a power of two.

At rank $n$ the position is $(2,4)$, which is idle in the displayed layout. Its signals are zero. Its tag above the position is either the all-ones vector (when $r=n+1$) or that vector updated once by $(1,2)$. Repeating the latter update has no further effect. There are just twelve shapes, giving at most 24 possible parent tiles.

For each of these tiles expand exactly $n$ times. Fill every smaller triggered grid by actually running its prescribed finite simulation. These grids are entirely internal. On the columns with all $n$ low horizontal digits in $P$ put a one throughout the first column and zeros throughout the rest. All remaining sites off the grids are inactive. This describes the entire ground decoration. Indeed, digit 4 prevents every higher horizontal line, digit 2 allows the stated vertical lines, and a triggered grid below rank $n$ cannot cut one of them.

Trace this square from first entry midpoint to last exit midpoint in the encoding of Section 1. Forbid its snake and take the symmetry closure. This is an effective finite instruction even for an index whose halting is unknown. No simulation of unbounded duration occurs in forming the list. If a putative local label is outside the allowed alphabet or the tracing fails to be a snake, omit that variant. Every variant used below in a genuine strong path is included.

### Why these exclusions work in both directions

**If machine $n$ halts**, choose $r>n$ large enough for its output to appear. Any sufficiently long avoiding snake for the fixed part decodes a strong path containing a complete rank-$(r+1)$ square. In that square there is a rank-$r$ tile at $(3,3)$. Its descendants give the forced computation, including the specified rank-$n$ subsquare. All internal contacts have been checked. Its vertical outputs are exactly the ones just prescribed, and its smaller grids are forced independently of anything outside. Since every expansion follows the Hamiltonian order, the whole subsquare is visited consecutively. Its trace is forbidden. Thus there is a bound on avoiding snake length and only finitely many avoiders.

**If machine $n$ never halts**, expand an ordinary idle seed at $(0,0)$ with all higher bits false to arbitrary depths. All triggered grids are complete and can be filled by the actual finite computations. The outer entry and exit point out of the square, so the resulting traces are snakes avoiding $F_0$.

Suppose an extra exclusion occurred. The marker recovers the exact ordered ground tiles, including the signals and auxiliary labels. Their positions within a structural square are part of their records. Thus the occurrence consists of aligned complete first-level squares. Read back their parents at the Head input and ports, and repeat. After $n$ contractions this recovers a tile at $(2,4)$ with one of the two specified tags. If the seed depth were smaller than $n$, there would not even be enough tiles. The recovered tag has the $(1,2)$ bit set. Since the seed started with all bits false, there really is a higher trigger with the intervening digits as in the table. Its actual computation would have printed a one in column $2^n$, impossible. Reversal or reflection cannot supply a different reading, by the marker test.

Consequently finiteness is equivalent to halting for these inputs. In particular $|F_0|+8\cdot24$ bounds the family size even counting all fixed orientations. Reversal of travel gives the same polyomino. This proves undecidability with a bounded number of members.

## Reproducing the finite checks

Save the source files together and run the following with Python 3.10 or newer.

* `python3 -IB verify.py` checks 24 expansions at the 55,592 wired positions, 528 signal trials, all 12 full-size geometric templates with one tile apiece, and 135 tests of the readout for prescribed outputs. It uses [hierarchy.py](hierarchy.py), [geometry.py](geometry.py) and [tracks.py](tracks.py).
* `python3 -IB independent.py` traces the wires from the physical gate names, checks the paths in 12 squares of side 125 and compares 9,216 facing-side pairs with three-bit colors. It decodes 576 markers across all frames. It builds the sparse lines independently at 117,649 sites for a smaller radix and compares them with the tag rule.

See the [first check](verify.py) and the [second check](independent.py). These test the constructions at finite scales. The undecidability arguments are mathematical proofs proposed for review. They do not depend on an experimental extrapolation or claim a proof-assistant verification.
