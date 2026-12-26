# Five unresolved partizan codes have regular outcomes

Kai Liang, [The Budgetary Hierarchy of Partizan Octal Games, Problem 8.1, pp.19–20](https://arxiv.org/pdf/2612.33204v1#page=19), lists the five codes below among the unclassified pairs. **All five are in alternative (ii)**. Their outcomes have deterministic finite automata. The apparent extra move for Left always has a substitute available to both players.

| Left : Right | Common code after reduction | Tail starts at $s$ | Period $p$ | Largest heap checked |
| --- | --- | ---: | ---: | ---: |
| 0.42:0.4 | 0.4 | 54 | 34 | 177 |
| 0.43:0.41 | 0.41 | 34 | 34 | 137 |
| 0.46:0.44 | 0.44 | 143 | 24 | 335 |
| 0.47:0.45 | 0.45 | 498 | 20 | 1037 |
| 4.6:4.4 | 4.4 | 72 | 12 | 169 |

The classification is the point here. Periods of the reduced impartial games may already be known. The finite certificates below are independent of any external period table.

## A move that adds no choice

An octal digit at index $k$ says what may remain after removing $k$ tokens. Bits 1, 2 and 4 permit respectively zero, one and two nonempty heaps. A singleton has no legal move in any of the five games. We may erase singletons throughout play without changing whose turn it is or any subsequent options.

In the first four games Left alone may reduce $h$ to $h-2$ for $h\ge3$. Both players may instead remove one and split into $1,h-2$. In the fifth game Left alone may reduce $h$ to $h-1$ for $h\ge2$. Both may instead split into $1,h-1$ without removing anything. These replacements have identical effects after erasure. Every other move is already common to both players. The game terminates because each surviving descendant heap is strictly smaller, including after a zero-removal split.

## Certificate and proof of continuation

For each common code let $g(h)$ be its Sprague–Grundy value. It is the least nonnegative integer missing from the option values. A whole take contributes zero and a split into $a,b$ contributes $g(a)\mathbin{\mathrm{xor}}g(b)$. The verifier evaluates this recurrence in increasing order and checks

$$
g(n)=g(n+p) \qquad (s\le n<2s+p+2).
$$

This needs only the heaps through $2s+2p+1$ listed above. To continue by strong induction let $n\ge2s+p+2$. Both $n$ and $n+p$ have only splitting moves. The number removed $k$ lies between zero and two.

* For a split of $n$, the two parts total $n-k\ge 2s+p$. Increase a part of size at least $s$ by $p$. Its old size was less than $n$, so induction preserves its value.
* For a split of $n+p$, the parts total at least $2s+2p$. Decrease a part of size at least $s+p$ by $p$. Its new size is at least $s$ and strictly below $n$.

The two option-value sets coincide. Taking the least excluded value proves the next equality.

## Reading a position

While scanning one unary heap, keep its exact size up to $s-1$, then cycle through $s,\ldots,s+p-1$. At a separator or end marker, xor that heap value into the running total. Four bits suffice for the total in every row by the finite check and periodicity. The second player wins exactly at total zero by the Sprague–Grundy theorem. No single heap wins for one named player independently of who starts. This also rules out any mixed budget.

## Verification

Run `python3 -I verify.py` for all five finite certificates, including a comparison of the two actual option sets after erasing singletons. Run `lean Period.lean` for the induction theorem on every continuation, conditional on the mex recurrence beyond two and the stated finite certificate. The Python computation supplies the finite data. The reduction and automaton construction are given above.
