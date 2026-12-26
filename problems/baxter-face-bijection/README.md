# From Baxter cube faces to colored arcs

**Proposed direct bijection for [Han, Pun, Yan and Zhao, Section 6.4](https://arxiv.org/pdf/2612.13315v1#page=25).** Each nonempty face of $X_n$ gives a two-colored noncrossing partition on $n+1$ vertices. A free direction $i$ becomes a place where vertex $i$ opens nothing and $i+1$ closes nothing. Fixing that direction adds just the arc $(i,i+1)$ in the chosen color.

The map acts on a single input, in either direction. It uses word operations, rectangular tableau symmetry and finite cancellation. It needs neither a list of the objects nor a ranking by their counts. Cancellation can require many iterations.

## An example first

Write down the rows of the entries in increasing numerical order, using T, M, B from top to bottom. In the gaps between successive M's, a star means the choice TB or BT remains free. Consider the four gaps

$$
(\mathrm{T},\ \mathrm{BTBT},\ *,\ \mathrm{B}).
$$

The two vertex words are obtained by starting with TM, appending each gap and an M, then appending B. The map below turns the gaps into four slots

$$
(A,\ ACCB,\ *,\ B)\quad\longmapsto\quad(AC,\ AB,\ *,\ CB).
$$

These give a blue arc from 1 to 3 and a red arc from 2 to 5. Different colors may cross. Choosing TB at the star adds a red arc from 3 to 4. Choosing BT adds a blue one instead. The construction will also explain how the long middle gap with two C's became two slots with at most one C each.

## Two ways to cut a ballot word

A tableau row word has the same number of T, M, B and satisfies $\#T\ge\#M\ge\#B$ on prefixes. Consecutive letters differ. It starts TM and ends MB. Each of its $n$ internal gaps is a nonempty alternating word on T,B. By [Lemma 6.7](https://arxiv.org/pdf/2612.13315v1#page=22), exactly the gaps TB and BT are cube coordinates. A face fixes some of these coordinates and leaves the others free. For now take a vertex, so every gap is specified.

Use a second alphabet in order $A<C<B$. A ballot word has $k$ of each letter and $\#A\ge\#C\ge\#B$ on every prefix. Distribute it in order into $n$ slots, allowing empty slots. The two rules are

| Rule | Allowed adjacent letters within one slot | Nonempty slots |
| --- | --- | --- |
| J | AC, CC, CB | A, B, or a positive run of C with optional initial A and optional final B |
| K | AC, AB, CB | Any strictly increasing word |

**Tableaux give J.** For each gap write an A if the gap ends in T, one C for each adjacent BT, and a B if it starts in B, in that order. The inverse writes an initial T if the slot lacks B, then BT for each C, then a final B if the slot lacks A. Even an empty slot decodes, to TB.

If a slot has counts $a,c,b$, the gap has $1-b+c$ top letters and $1-a+c$ bottom letters. Just after each M, the two margins $\#T-\#M$ and $\#M-\#B-1$ start at zero and change by $c-b$ and $a-c$ over a gap and the following M. Both must stay nonnegative and end at zero. These tests are sufficient since only B's in a gap can threaten the second row inequality, and only the next M can threaten the first. Within a slot the order A,C,B makes the endpoint tests sufficient for ballotness too. This proves the equivalence, including equal total row lengths. Also $0\le k\le n$.

**K gives walks.** Record the changes $(a-c,c-b)$ of the two ballot margins in K. They make a quarter-plane walk from zero to zero with six nonzero steps and two kinds of zero. The slots empty and ACB are precisely those zeros in both rules. Eventually a star will supply the third zero. We use the [arc correspondence of Theorem 3.1](https://arxiv.org/pdf/2612.13315v1#page=7) at the end.

## The recursive bijection

Here is the cancellation rule we will use twice. Suppose a finite bijection links two sets, each split into a wanted part and a remainder. Suppose also that we have a separate bijection between the remainders. From a wanted input follow the full bijection. If the result is in the remainder, come back by the remainder bijection in reverse and continue. Every intermediate vertex has a unique predecessor and the start has none. Thus the trace never enters a cycle and must finish in the wanted part. Tracing from the other side is the inverse.

For a nonempty ballot word let $m$ be its minimum number of slots, one plus the number of adjacent pairs forbidden by the chosen rule. A placement is specified uniquely by a list of $3k+1$ nonnegative integers of sum $n-m$. Record the empty slots at the two ends, and for each adjacent pair record the increase of slot index beyond its minimum (zero for an allowed pair, one otherwise). Call this list the slack. The empty word has $m=0$ and one slack entry $n$.

We construct a bijection of **bare words with the same $k,m$**, using J to compute $m$ at the input and K at the output. It immediately gives the map on placements by carrying the slack unchanged. For $k=0$ use the identity. Induct on $k$, using the following two symmetries.

1. **On placements with $n$ slots, exchange $k$ and $n-k$.** For J reverse each original gap separately. The numbers of T and B in each gap are fixed, so all margin tests still hold. The new number of BT pairs counts old TB pairs. Their sum with the old BT count is the total number of adjacencies within gaps, $2n-n=n$. For K reverse slot order and complement each subset of the three letters, listing it in increasing order again. Each margin at a slot boundary is the old margin at the reflected boundary. Both operations are involutions.
2. **On bare words, exchange $m$ and $4k-2-m$.** For J reverse each block between C's, including the outside blocks. A and B can be reordered freely at fixed C-count because the A margin only rises and the B margin only falls. If $[XY]$ counts adjacent occurrences, the number of allowed joins is
$$
[AC]+[CB]+[CC]=k+[AC]-[CA]=k+1+[BA]-[AB].
$$
   Indeed each C has a successor, and the word starts in A and ends in B. Block reversal exchanges AB and BA. For K use [Elizalde's Theorem 2.1](https://arxiv.org/pdf/2501.07573v2#page=4) on the standard tableau of three rows of length $k$ encoded by this ballot word. The K joins are exactly descents (the next entry lies in a lower row). The involution complements their number to $2(k+1)$. Since $m=3k$ minus the number of joins, both transformations have the claimed effect.

**Low range, $m<2k$.** Process these minima in increasing order, beginning with $m=k$ (at most one A per slot). Consider all placements into exactly $m$ slots with $k$ copies of each letter. Apply the first symmetry on J, convert at the smaller multiplicity $m-k<k$ using the already defined word map and the slack, then apply the first symmetry on K. This gives a full bijection of placements. Our wanted placements have zero slack and thus encode precisely the words of minimum $m$. The remainders have smaller minimum, so they already correspond by carrying the slack through the bijection at that smaller minimum. Apply cancellation and discard the zero slack.

**High range, $m\ge2k$.** Apply the second symmetry on J. The new minimum $4k-2-m$ lies below $2k$. Convert there, then apply the second symmetry on K. This finishes the induction. Every instruction works backwards by interchanging J and K, including the cancellation trace.

For the example without its star, the word AACCBB has minimum three under J. The placements with zero slack pass through

$$
(A,ACCB,B)\ \to\ (A,C,B)\ \to\ (A,C,B)\ \to\ (AC,AB,CB).
$$

The middle map has $k=1$ and only one possible bare word. No cancellation is needed in this example.

## Keeping all cube coordinates in place

The preceding bijection does not prescribe the positions of the two zero slots. We make it do so. Work by induction on slot count, starting at zero, with the wanted parts consisting of placements without either zero. For the remainder map delete **all** zeros, use the already constructed zero-free bijection at the shorter length and put the same zeros back at the same positions. Deletion and insertion preserve ballotness because a zero slot returns both margins to their starting values. Cancel with the full placement bijection just constructed. This yields a zero-free bijection.

For a face, set aside TB, BT and star positions, apply the zero-free bijection on the rest, and restore them as empty, ACB and star respectively. At slot $i$ perform the following two events in order.

| Slot | Open at $i$ | Close at $i+1$ |
| --- | --- | --- |
| A | red | none |
| B | none | blue |
| C | blue | red |
| AC | blue | none |
| AB | red | blue |
| CB | none | red |
| empty | red | red |
| ACB | blue | blue |
| star | none | none |

Close the most recently opened arc of that color. The walk keeps both stacks nonnegative and ends with both empty. Each vertex has at most one incoming and one outgoing arc, so the increasing chains give a partition including any isolated vertices. Matching by stacks is forced by the absence of crossings within each color. Conversely the opening at $i$ and closing at $i+1$ specify one table entry, hence recover every slot, and all previous steps are reversible.

Thus a face of dimension $d$ corresponds to exactly $d$ star events. Replacing one star with either zero pushes and immediately pops the same arc, leaving every other arc unchanged. In particular the map respects the entire face order when inclusion on the partition side is defined by these choices.

## Implementation and verification

Run `python3 -I -B verify.py` with assertions on. The callable `forward(gaps)` returns triples of endpoints and colors. The inverse is `inverse(n, arcs)`. For the K symmetry, `mirror_k` implements [the arrow encoding](https://arxiv.org/pdf/2501.07573v2#page=5) and [the adjacent-row toggles](https://arxiv.org/pdf/2501.07573v2#page=7) of Elizalde. The proof uses that involution as a lemma.

Through $n=8$ the check builds tableaux directly by prefix inequalities, generates each face once, tests both directions and compares the whole image with an independent enumeration of set partitions, coloring each new arc and rejecting crossings. It also tests both refinements at the first star of each positive-dimensional face. These checks illustrate the all-size argument. They give no general running-time guarantee or formal verification.

Run `lean Cancellation.lean` with Lean 4.37.1. For arbitrary finite inputs and maps satisfying the inverse hypotheses, the file proves that cancellation reaches a wanted output and the reverse trace has the original input as its unique wanted endpoint. The two applications to words, the tableau involution and the Python implementation are outside that formal proof.
