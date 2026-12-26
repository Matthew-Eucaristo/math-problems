# A recurrence and a conflicting permutation interpretation

Left to Solve already credits [A000382 by @landvaluetaxfan](https://github.com/lefttosolve2/open-math-agents/pull/23817) for the program recurrence. This companion also analyzes the conflicting permutation interpretation.

The [A000382 entry](https://oeis.org/A000382) of N. J. A. Sloane lists $6,11,20,36,65,\ldots$ starting at $n=4$. Its comment identifies the values with one quarter of column four in Sloane's [A008305](https://oeis.org/A008305). These two prescriptions separate at $n=8$. The [Left to Solve target](https://lefttosolve.com/p/oeis-a000382) already points out the discrepancy in its Lean file, and uses the matrix program in A000382. We give both general answers.

| $n$ | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Matrix sequence $a_n$ | 6 | 11 | 20 | 36 | 65 | 119 | 218 |
| Permutation count divided by four $b_n$ | 6 | 11 | 20 | 36 | 66 | 121 | 222 |

## The program has a conserved quantity

In Alois P. Heinz's alternative program start with $(11,7,4,2)$ and iterate
$$(w,x,y,z)\mapsto(2w-z,w,x,y).$$
The value $w-x-y-z$ is initially $-2$ and unchanged by each iteration. Let $z_j$ be the last coordinate after $j$ iterations. In any row the next three last coordinates are $y,x,w$. Hence $z_{j+3}=z_{j+2}+z_{j+1}+z_j-2$.

The program takes $a_4=6$ separately and $a_n=z_{n-2}$ for $n\ge5$. Consequently
$$a_n=a_{n-1}+a_{n-2}+a_{n-3}-2\qquad(n\ge8).$$
At $n=7$ the right side is 35. This covers the entire range where all three preceding terms have indices at least four. Taking first differences of the recurrence and checking the first five coefficients gives the generating function associated with Simon Plouffe's conjecture in the entry,
$$\sum_{j\ge0}a_{4+j}t^j=\frac{6-t-2t^2-4t^3-t^4}{1-2t+t^4}.$$

## Counting the literal permutations

For $n\ge4$ the allowed images of $i$ are $i,i+1,i+2,i+3$ modulo $n$. Repeat the chosen displacements periodically on the integer line. A residue permutation is equivalent to a periodic choice with each integer hit exactly once, since every source in a residue class makes the same displacement.

Just before processing $i$, keep the subset of offsets $0,1,2$ at which the target has already been taken by earlier sources. Choose a free offset in $0,1,2,3$, insist that zero is now occupied and shift the window one step. The population of the mask stays constant. Periodic choices correspond bijectively to length-$n$ closed walks starting at the cut before source zero. Indeed the initial mask is forced by the preceding three sources in the periodic extension. Conversely a closed walk prevents double hits, and the zero check ensures every target is hit. The cut is labeled, so there is no division by rotations.

Populations zero and three contribute one permutation each. At population one order the states by the occupied offset $0,1,2$. At population two order them by the missing offset $0,1,2$. Their transition matrices are
$$M_1=\begin{pmatrix}1&1&1\\1&0&0\\0&1&0\end{pmatrix},
\qquad M_2=\begin{pmatrix}0&0&1\\1&0&1\\0&1&1\end{pmatrix}.$$
Both have characteristic polynomial $u^3-u^2-u-1$. The traces of the zeroth, first and second powers are $3,1,3$ for both. By Cayley–Hamilton the two traces agree for all powers, with common value $L_n=L_{n-1}+L_{n-2}+L_{n-3}$. Hence
$$b_n=(2+2L_n)/4,\qquad b_n=b_{n-1}+b_{n-2}+b_{n-3}-1\quad(n\ge7).$$
The difference $b_n-a_n$ is zero through seven and thereafter equals one plus the preceding three differences. The discrepancy persists at every index from eight onward. In particular the recurrence with constant $-2$ cannot be applied to the fourth-column interpretation.

## Replay

[Recurrence.lean](Recurrence.lean) checks the matrix recurrence for all indices in the formal range and the failure at seven. It uses the integer iteration in the statement credited to @maxarndt132-svg, with Lean Std. The permutation argument is written. [verify.py](verify.py) compares a direct subset permanent with the closed walks through order 18, tests the traces and program through 200 and optionally compares both exported records.

Run `lean -DwarningAsError=true Recurrence.lean` and `python3 -I -B verify.py`. Supply an OEIS data directory containing `seq` as an optional script argument.

This note adapts statements and formulas from the OEIS Foundation and contributors under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The derivations and checks were added here. No priority or upstream acceptance is claimed.
