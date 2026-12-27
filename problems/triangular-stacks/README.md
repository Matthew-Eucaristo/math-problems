# Five exact stack counts on triangular boards

A board $T_n$ has $n^2$ small triangular cells. Each starts with one token. A move sends an entire stack across a shared edge to a stack at least as large. How few nonempty cells can remain?

| Rows | Cells | Published bounds | Proposed minimum | Moves to reach it |
|---:|---:|---:|---:|---:|
| 17 | 289 | 41–42 | **42** | 247 |
| 22 | 484 | 66–67 | **67** | 417 |
| 23 | 529 | 72–73 | **73** | 456 |
| 24 | 576 | 78–79 | **79** | 497 |
| 29 | 841 | 112–113 | **113** | 728 |

These are five cases of [Hervé Hocquard's question 5, p. 128](https://arxiv.org/pdf/2612.32412v3#page=128). See [Table 16](https://arxiv.org/pdf/2612.32412v3#page=87). The upper bounds and the partitions attaining them are his. This note proposes computer-assisted lower bounds. The other sizes, including 21 and 26–28, remain undecided here. No priority or peer review is claimed.

## Counting unused capacity

An empty cell stays empty. Trace a final stack back to its original cells, called its *footprint*. The footprints partition the board. Conversely, any partition into individually attainable footprints works, since the moves in one part never need a cell of another.

Each stack can receive at most three times at its final cell. Each incoming neighbor becomes empty and each move at most doubles the mass. Thus eight is the maximum size. To list every possible footprint rooted at $v$, start with single cells. For a larger footprint, try every possible last move from $w$ to $v$. Join two disjoint smaller footprints rooted at those adjacent cells, with the one at $w$ no larger than the one at $v$. This is exact by induction on size. Forget the root only after finishing the list.

Call the number of upward cells in a footprint $u$. Every footprint has $u\le 4$ by [Lemma 5.8](https://arxiv.org/pdf/2612.32412v3#page=63), also checked during enumeration. Following the paper, charge the footprint a **loss** of $4-u$. For example a footprint of six cells with three upward cells costs one. For $k$ stacks the loss totals

$$D=4k-\frac{n(n+1)}2.$$

The smaller candidate on each of the first two boards gives exactly **11**. Indeed $4\cdot41-153=11$ and $4\cdot66-253=11$. Excluding every partition of loss at most 11 proves the first two lower bounds. On 23 and 24 rows a budget of twelve forces three tight corners. On 29 rows a budget of thirteen still forces two tight corners connected by a side without extra loss. The difficulty is avoiding a double charge when one footprint reaches two regions.

## The two finite tests

Use coordinates $(a,b,c)$ of nonnegative integers summing to $n-1$ on upward cells and $n-2$ on downward cells. A downward cell is adjacent to the three upward cells obtained by increasing one coordinate by one. Permuting coordinates preserves the game. The first $h$ rows of tip $A$ mean $a\ge n-h$. The band of width $h$ along side $AB$ means $c<h$. Other labels follow by symmetry.

1. A *tip profile* records the union of **whole** footprints meeting the tip and their total loss. Scan the tip in row order. At the first uncovered cell, branch over every footprint containing it and disjoint from the used cells. Skip a branch only if it exceeds the budget. Merge identical pairs of union and loss. All later choices see exactly the same occupied cells and remaining loss. Since losses are nonnegative, every affordable profile survives.
2. To test an extension, require a specified set of additional cells to be covered. Pick a required uncovered cell with few available options. Try all allowed footprints covering it, always marking the entire footprint occupied. Stop successfully when all required cells are covered. A footprint that covers none of the required cells can be omitted in this test. Thus failure rules out a completion even when the rest of the board is ignored.

Both procedures terminate because each step covers another cell or advances the scan. The programs use exact integers. There is no solver tolerance, random sampling or time cutoff.

## Seventeen rows

Take the first seven rows at each tip. No footprint meets two of these tips or reaches the opposite three-row band from one. The catalogue checks these claims directly. There are 40 profiles of loss 3, 5,242 of loss 4 and none below 3 per tip.

**Two tips costing three force a side payment.** Take tips $A,B$ of loss 3. For each of $40^2$ pairs require the two-row band along $AB$ to be covered using only loss-zero footprints on the cells left over. Every test fails. Hence some positive footprint outside the three profiles meets that band. The third profile cannot help there. The catalogue also checks that such an outside positive footprint misses the three-row bands on the other two sides and misses the first nine rows of the opposite tip.

Order the three tip losses. If they are all 3, each side needs its own extra unit, giving at least 12. If two are 3 and the third is at least 5, their side payment again brings the total to at least 12. If at most one is 3 then the only affordable triple is $(3,4,4)$. This leaves two cases.

| Tip losses | Outside allowance | Triples tested in C++ | Completions |
|---|---|---:|---:|
| 3, 3, 4 | One unit on the side joining the 3s | 880 | 0 |
| 4, 4, 3 | Zero | 36,708 | 0 |

Here is how to reproduce the reduction before testing the entire board.

- Put the exceptional tip at $C$. Each side joining a 3 to a 4 must admit a zero-loss extension across its first three rows. In the first case the only possible outside payment is along $AB$ and it cannot reach either of those other bands.
- C++ first discards a loss-4 profile if it cannot extend through the ninth row using zero-loss footprints and arbitrary footprints meeting either other seven-row tip. This generous test is necessary because any outside payment misses those nine rows of the 4-tip. It leaves 980 profiles. The three-row test then leaves 1,564 ordered mixed pairs in each direction.
- Join the two mixed pairs on their identical $C$ profile. For every resulting triple cover all remaining cells with the stated allowance. No triple works. The second program skips the ninth-row filter. It uses 3,340 mixed pairs per direction. In the zero-allowance case it also requires the third side to pass the three-row test. This is necessary because no footprint meeting the opposite seven-row tip reaches that band. It tests 1,424 and 2,938 whole-board triples respectively.

## Twenty-two rows

Every eleven-row tip costs at least four by [Lemma 5.31](https://arxiv.org/pdf/2612.32412v3#page=79). The programs repeat the scan and find no profile of cost at most three. They also find no eight-row profile below three, and exactly eight nine-row profiles at three with none cheaper.

If $D\le11$, some positive footprint $P$ must meet **two** eleven-row tips, say $A,B$, since three disjoint charges of four are too much. No positive footprint can meet all three. Also, no positive footprint can meet a nine-row tip and a different eleven-row tip. Both facts are direct tests on the catalogue.

We may therefore add four disjoint charges. The first nine rows at $A$ and $B$ cost at least three each, the first eleven at $C$ cost at least four, and $P$ costs at least one. They already sum to eleven. In particular both nine-row profiles must be among the eight cheapest.

Now require the first **twelve** rows at $A$ and $B$. A positive footprint meeting those required cells cannot reach the first **eight** rows of $C$, another checked separation. Reserve three units there. After paying six for the two profiles and at least one for $P$, at most one unit remains for the extension. This step allows a footprint reaching row eleven of $C$ to contribute to the extension.

The catalogue gives 19 possible shared footprints, 16 costing one and three costing two. We even grant the latter the same extra allowance of one. For every compatible pair of profiles and shared footprint, test the required twelve-row regions. All $8\cdot8\cdot19=1,216$ tests fail. This excludes the smaller candidate.

## Twenty-three and twenty-four rows

Here $D=12$ at the two smaller candidates, since $4\cdot72-276=12$ and $4\cdot78-300=12$. Three eleven-row tips cost at least four apiece by Lemma 5.31, checked again below. No footprint meets two of those tips, by inspection of the complete catalogues. Thus every partition of loss at most twelve must cost **exactly four at each tip and zero everywhere else**. This leaves a local question. Can three choices of corners fit together along all three sides?

### What a side needs to see

There are 70,372 eleven-row profiles of loss four and none cheaper on either board. Take one such profile at each tip. For a width $w\le6$, consider the cells of the band $c<w$ along $AB$ that lie outside all three tips. Call this set $S$. A footprint meeting tip $C$ cannot touch $S$, a separation checked directly. Therefore all of $S$ must be covered by the profiles at $A,B$ and by loss-zero footprints avoiding all three tips.

Form a set $V$ from $S$ and **all cells** of every allowed loss-zero footprint touching $S$. The trace of a profile is its intersection with $V$. For example, with 24 rows and width six the test has 60 required cells and retains 102 cells in $V$. Keeping the extra 42 prevents an extension from silently reusing an occupied cell just outside the band.

Two traces fit if they are disjoint and one can cover the leftover cells of $S$ by disjoint allowed footprints that avoid both traces. We ignore any conflict of the two profiles outside $V$. This weakens the test in a safe direction. A genuine tiling must pass it.

### One corner has two neighbors

Rotate cyclically to compare each side in the order $AB,BC,CA$. For a profile $p$ in the standard orientation at $A$, let $x(p)$ be its trace at the start of $AB$, and $y(p)$ the trace when the same profile is rotated to $B$. Write $p\to q$ if $x(p)$ fits $y(q)$.

Checking that each corner has some neighbor on either side is insufficient. The two neighbors must also fit **each other**. Keep $p$ exactly when the current list contains $q,r$ such that

$$p\to q,\qquad q\to r,\qquad r\to p.$$

Repetitions are allowed. The three extensions may even disagree away from the chosen corners. Any actual partition supplies a closed walk satisfying all three tests by using its own footprints. Thus all three of its profiles survive each pass, by induction. An empty list proves impossibility without searching the board center.

| Band width | Surviving profiles on 23 rows | Surviving profiles on 24 rows |
|---:|---:|---:|
| Before side tests | 70,372 | 70,372 |
| 3 | 7,327 | 10,967 |
| 4 | 984 | 1,205 |
| 5 | 0 | 653 |
| 6 | Already excluded | 0 |

For each width C++ groups equal traces, tests pairs with the fewest-options rule, and checks whether the outgoing traces of possible successors fit the incoming traces of possible predecessors. Python starts one width earlier, leaving 59,156 and 43,858 profiles at width two. It branches from the side inward, caches exact residual cell sets, and composes the side relation three times, turning through a live profile between sides. Both computations give the displayed counts from width three. These are counts of profiles, not partitions.

The two exclusions imply at least 73 and 79 stacks. The move lists reach these bounds.

## Twenty-nine rows

Here the lower candidate allows **one more unit**. With 112 stacks the loss would be $448-435=13$. The previous argument forcing an exact split of the loss into three fours no longer applies. Instead we will find one side where those four-unit corners must still fit.

Use the first **fourteen** rows of each tip and a band of width **seven** along each side. The catalogue on 29 rows has 48,128 footprints. It verifies three geometric facts.

1. No footprint meets two of the tips.
2. No footprint meeting a tip reaches its opposite band.
3. No positive footprint outside the tips meets all three bands.

Each fourteen-row tip costs at least four, since its first eleven rows already do. If there is no loss outside the tips then at least two tips cost four. Choose their connecting side. Otherwise there is exactly one positive footprint outside the tips and it costs one. All three tips cost four. By fact 3, choose a side missed by that footprint. In either case, after relabeling the tips, $A$ and $B$ cost four each, and their band must be covered by the two profiles and loss-zero footprints. Fact 2 keeps the third tip out of this test.

### A side that cannot be filled

There are 871,760 fourteen-row profiles of loss four. C++ generates them directly. Python starts with the eleven-row list and extends it through three rows using only loss-zero footprints, scanning each extra row in reverse. Compare the traces at $A$ and $B$ on successively wider views using the side test defined above.

| Band width | Compatible ordered pairs of traces |
|---:|---:|
| 4 | 1,252 |
| 5 | 1,876 |
| 6 | 1,008 |
| 7 | 0 |

The increase in the second row is intentional. A wider view sees additional cells, so a single narrow trace can split into several different traces. The views are nested. Restricting a feasible wider pair to the smaller view gives a feasible narrower pair, since we can retain just the footprints meeting the smaller target. Hence each pass may inspect only refinements of the previously surviving pairs. A genuine partition would give a surviving pair at every width. The last row rules out 112 stacks and the construction reaches 113.

## Replay and scope

Run these commands in this directory with Python 3.10+, g++ supporting C++20 and 128-bit integers and Lean 4.37.1.

```sh
python3 -I -B verify.py
lean -DwarningAsError=true Upper.lean
python3 -I -B crosscheck.py
```

- [verify.py](verify.py) checks all 2,345 moves, the original partitions via normalized hashes, and correspondence with the trees in [Upper.lean](Upper.lean). It compiles and runs [exclude.cpp](exclude.cpp) in a temporary directory. The five catalogues contain 14,516, 26,141, 28,874, 31,743 and 48,128 distinct footprints respectively.
- Lean checks five explicit covers. A leaf is one cell. A merge must be disjoint, adjacent and legal. Each board must be covered exactly once with the indicated number of trees. Four lemmas check the budget and choice of side under explicit hypotheses. The theorem `keepCycle` checks the abstract implication that all three profiles of a feasible loop survive one pass. Catalogue completeness, the geometric reductions and the exclusions still rely on the written argument and computation.
- [crosscheck.py](crosscheck.py) independently generates the catalogue. It tries all moves on connected sets of at most four cells to determine possible incoming branches. No incoming branch at the root can exceed four since it is at most half the resulting mass. Attaching these branches in all orders to each root generates every footprint. The program repeats the searches with integer masks and memoization. This slower check can take several minutes. For the new cases alone run `python3 -I -B crosscheck.py 23 24 29`.
- [moves.json](moves.json) groups directed moves by final stack. Cell $j$ of row $r$ has index $r^2+j$, starting at zero. In the author's ancillary files `T_17_42.json`, `T_22_67.json`, `T_23_73.json`, `T_24_79.json` and `T_29_113.json` under `anc/triangular/partitions/`, the triple $[x,y,z]$ corresponds to $r=x+y+z$ and $j=2x+z$. For the hash, sort indices in each part, sort the parts lexicographically, encode as compact JSON without a final newline, then take SHA-256. The [source deposit](https://arxiv.org/abs/2612.32412v3) supplies the partitions. The move orders were reconstructed here.
