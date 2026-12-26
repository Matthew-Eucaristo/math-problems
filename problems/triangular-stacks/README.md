# Two exact stack counts on triangular boards

A board $T_n$ has $n^2$ small triangular cells. Each starts with one token. A move sends an entire stack across a shared edge to a stack at least as large. How few nonempty cells can remain?

| Rows | Cells | Published bounds | Proposed minimum | Moves to reach it |
|---:|---:|---:|---:|---:|
| 17 | 289 | 41–42 | **42** | 247 |
| 22 | 484 | 66–67 | **67** | 417 |

These are two cases of [Hervé Hocquard's question 5, p. 128](https://arxiv.org/pdf/2612.32412v3#page=128). See [Table 16](https://arxiv.org/pdf/2612.32412v3#page=87). The upper bounds and the partitions attaining them are his. This note proposes computer-assisted lower bounds. The other sizes, including 21, 23, 24 and 26–29, remain undecided here. No priority or peer review is claimed.

## Why the same budget works twice

An empty cell stays empty. Trace a final stack back to its original cells, called its *footprint*. The footprints partition the board. Conversely, any partition into individually attainable footprints works, since the moves in one part never need a cell of another.

Each stack can receive at most three times at its final cell. Each incoming neighbor becomes empty and each move at most doubles the mass. Thus eight is the maximum size. To list every possible footprint rooted at $v$, start with single cells. For a larger footprint, try every possible last move from $w$ to $v$. Join two disjoint smaller footprints rooted at those adjacent cells, with the one at $w$ no larger than the one at $v$. This is exact by induction on size. Forget the root only after finishing the list.

Call the number of upward cells in a footprint $u$. Every footprint has $u\le 4$ by [Lemma 5.8](https://arxiv.org/pdf/2612.32412v3#page=63), also checked during enumeration. Following the paper, charge the footprint a **loss** of $4-u$. For example a footprint of six cells with three upward cells costs one. For $k$ stacks the loss totals

$$D=4k-\frac{n(n+1)}2.$$

The first candidate on each board gives exactly **11**. Indeed $4\cdot41-153=11$ and $4\cdot66-253=11$. Excluding every partition of loss at most 11 proves both lower bounds. The difficulty is avoiding a double charge when one footprint reaches two regions.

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

## Replay and scope

Run these commands in this directory with Python 3.10+, g++ supporting C++20 and Lean 4.37.1.

```sh
python3 -I -B verify.py
lean -DwarningAsError=true Upper.lean
python3 -I -B crosscheck.py
```

- [verify.py](verify.py) checks all 664 moves, the original partitions via normalized hashes, and correspondence with the trees in [Upper.lean](Upper.lean). It compiles and runs [exclude.cpp](exclude.cpp) in a temporary directory. Both exclusions use the full catalogue, 14,516 distinct footprints on the first board and 26,141 on the second.
- Lean checks two explicit covers. A leaf is one cell. A merge must be disjoint, adjacent and legal. Each board must be covered exactly once with the indicated number of trees. Two further lemmas check numerical deductions under explicit hypotheses. Catalogue completeness, the geometric reductions and the exclusions still rely on the written argument and computation.
- [crosscheck.py](crosscheck.py) independently generates the catalogue. It tries all moves on connected sets of at most four cells to determine possible incoming branches. No incoming branch at the root can exceed four since it is at most half the resulting mass. Attaching these branches in all orders to each root generates every footprint. The program repeats the searches with integer masks and memoization. This slower check can take several minutes.
- [moves.json](moves.json) groups directed moves by final stack. Cell $j$ of row $r$ has index $r^2+j$, starting at zero. In the author's ancillary files `anc/triangular/partitions/T_17_42.json` and `T_22_67.json`, the triple $[x,y,z]$ corresponds to $r=x+y+z$ and $j=2x+z$. For the hash, sort indices in each part, sort the parts lexicographically, encode as compact JSON without a final newline, then take SHA-256. The [source deposit](https://arxiv.org/abs/2612.32412v3) supplies the partitions. The move orders were reconstructed here.
