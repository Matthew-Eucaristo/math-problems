# Sharp gaps between losing heaps in three-move subtraction games

Richard M. Low, [Equality of Outcome and Grundy Periods in Three-Move Subtraction Games](https://arxiv.org/abs/2612.36820v1), [§9, p. 13](https://arxiv.org/pdf/2612.36820v1#page=13), asks for sharper bounds on losing gaps. Here are two families with optimal uniform bounds. The paper's questions about preperiods and high middle-move edges are separate.

Take ordinary normal play without a pass, with legal subtractions $0<x<y<z$. A heap loses if none of its legal options loses. Measure gaps in steps of $x$ within one residue class modulo $x$. Theorem 3.2 gives the general upper bound $(y+z)/\gcd(x,y+z)$ in these units.

| Hypothesis | Upper bound in steps of $x$ | Equality examples |
| --- | --- | --- |
| $y=kx$, $k\ge 2$ | $k+2$ | $z=(k+1)x$ |
| $z-y=2qx$, $q\ge 1$ | $2q+1$ | $y=2qx$, $z=4qx$ |

The first inequality also holds when $z=kx$. Both bounds apply from the start, including any transient. In fact, **every** run of the stated number of sites spaced by $x$ contains a loss. For instance, the moves $3,12,101$ have a gap of at most six steps of three, compared with the general bound of 113 steps.

## Proof

Say a move *hits* at $n$ if it is legal and reaches a losing position. A winning position has a hit. The same move cannot hit at both $n$ and $n+x$, since its two targets differ by a legal subtraction.

**Divisibility.** Suppose $t+x,\ldots,t+(k+2)x$ all win. At the last two positions neither $x$ nor $kx$ hits, since their targets belong to this same run. Thus the remaining move hits twice in succession, a contradiction.

**Even separation.** Write $d=2q$ and suppose all positions $p_j=t+jx$ win for $1\le j\le d+1$. At sites $2$ through $d+1$, the move $x$ cannot hit. The hits by $y,z$ must therefore alternate, since neither can recur at neighboring sites. A hit by $z$ at $p_{j+d}$ is exactly a hit by $y$ at $p_j$, with identical target.

- If $y$ hits at $p_2$, then $z$ hits at $p_{d+1}$, forcing $y$ to hit at $p_1$ as well.
- If $z$ hits at $p_2$, then $z$ hits at $p_d$, so $y$ hits at $t$. This makes $t$ winning. At $p_1$ the move $x$ thus cannot hit, and neither $y$ nor $z$ can hit because they hit at the neighboring sites $t$ and $p_2$, respectively.

Both alternatives contradict the run.

## Why both bounds are optimal

Work on the multiples of $x$ and divide all sizes and moves by $x$ in the examples. In both games the positions below the middle move $k$ lose exactly at even indices, since only subtraction by one can be legal there.

For $\{1,k,k+1\}$ let $a$ be the largest even integer below $k$. Then $a$ loses, and all of $a+1$ through $a+k+1$ win. Below $k$ only the odd position $a+1$ can occur in this interval. At any $n\ge k$ in the interval, subtract $k$ if $n-k$ is even, or $k+1$ otherwise. The resulting even number is between zero and $a$. The bound forces the next loss at $a+k+2$.

For $\{1,k,2k\}$ with $k=2q$, the second block $[k,2k-1]$ loses at the odd indices. Every even index can subtract $k$ to an earlier even loss. Every odd index has only winning options, namely the preceding even index and an odd index below $k$. Thus $2k-1$ loses. All of $[2k,3k-1]$ win by subtracting $2k$ at even indices and $k$ at odd indices. The next loss must be at $3k$, a gap of $k+1$ steps.

## Verification

Run in this directory with Lean 4.37.1 and Python 3.10 or later.

```sh
lean -DwarningAsError=true Gaps.lean
python3 verify.py
```

[Gaps.lean](Gaps.lean) defines the losing positions recursively on heap size. In namespace `Subtraction.Game`, `multiple` and `even_separation` prove the two bounds. The corresponding `_sharp` theorems exhibit consecutive losses at the claimed distances for all parameters.

[verify.py](verify.py) computes the full Grundy sequence by taking the least missing nonnegative option label. It checks the bounds for all 15,447 applicable triples with largest move at most 75 and verifies 284 equality examples. Every run includes the entire transient and a full period determined by a repeat of all $z$ consecutive labels. Extra terms cover windows straddling that repeat.
