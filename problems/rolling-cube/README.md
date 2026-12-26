# A rolling cube loses its memory exponentially fast

Erik Bryant asks in [A403386](https://oeis.org/A403386) (8 December 2026)
whether one twelfth of all closed walks of length $2n$ return a marked cube
to its starting orientation, asymptotically. The entry also predicts a
geometrically decaying relative error. Both predictions follow from the
same counting argument.

## Why twelve?

A roll is a quarter turn. On the four unoriented body diagonals it acts
as a 4-cycle, an odd permutation. The 24 rotations act faithfully on those
diagonals. For instance, fixing every diagonal line forces equal signs on
any three independent diagonal directions, by preservation of their
nonzero pairwise inner products. A proper rotation then has all signs
positive. There are therefore just twelve possibilities of each parity.

## An exact cancellation

For each displacement $z$ after 14 steps, count the words giving each
even rotation. Subtract the smallest of the twelve counts from every
count. Each unit of this subtraction sets aside one packet of twelve
words with **the same displacement** and all twelve different rotations.
The sum of these minima is 16,400,296. The short recurrence below
verifies this integer using only addition. Even a single packet would
suffice to prove geometric decay.

Split a walk into $b=\lfloor n/7\rfloor$ blocks of fourteen steps and
a final remainder. Among walks that use a packet, freeze everything
except the choice within the **first** packet used. This divides the walks
into disjoint classes of size twelve. They either all close or all fail to
close. Preceding and following rolls multiply the middle rotation on the
two sides by fixed rotations. Thus exactly one of the twelve ends upright
with the original front face if the class closes.

Only walks avoiding every packet can cause an imbalance. Their number,
even before requiring closure, is $16^n\rho^b$, where
$\rho=1-12\cdot16400296/4^{14}<0.27$. There are
$C_n=\binom{2n}{n}^2$ closed walks, since the two coordinates
$x+y$ and $x-y$ make independent sign steps. Every exceptional closed
walk contributes either $11$ or $-1$ to $12a(n)-C_n$. Consequently

$$
\left|12a(n)/C_n-1\right|\le 11\,16^n\rho^b/C_n
=O(n\rho^{n/7}).
$$

Stirling's formula gives $a(n)\sim 16^n/(12\pi n)$ and, for example,
relative error $O(0.84^n)$ since $0.84^7>0.27$.

## Reproduction

Run `python3 -I -B verify.py`. Coordinates $t,n,e$ in the program are
the top, north and east face labels. Opposite faces have opposite signs.
East replaces these labels by $(-e,n,t)$, west by $(e,n,-t)$,
north by $(-n,t,e)$ and south by $(n,-t,e)$. A missing orientation
has count zero. The program checks the packet count and small values.
The counting and limit arguments above are mathematical proofs in prose.

[Source snapshot](https://github.com/oeis/oeisdata/blob/faa633fea89877e0ae9f325dad0f9609bc33431e/seq/A403/A403386.seq).
OEIS data © OEIS Foundation, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
