# Counting pairs with distinct differences

[Left to Solve mo-390413](https://lefttosolve.com/p/mo-390413) asks
for a formula for the number $T(2m)$ of perfect matchings of
$\{1,\ldots,2m\}$ whose $m$ absolute differences are distinct.
This answers the formula request in [the original question](https://mathoverflow.net/questions/390413).
The local problem's displayed Lean target asks only for the known parity
claim. This note addresses the counting question in the text.

## Count by differences first

For a subset $S$ of the $2m$ points, write
$w_d(S)=|\{s\in S:s+d\in S\}|$. Then

$$
T(2m)=[z^m]\sum_{S\subseteq[2m]}(-1)^{|S|}
             \prod_{d=1}^{2m-1}(1+w_d(S)z).
$$

There is no factorial divisor. For each difference $d$, select no edge
or one of the $w_d(S)$ edges of that length. The degree-$m$ term counts
sets of $m$ edges of different lengths, even if they share endpoints.
For any such set let $B$ be the union of the endpoints. Its total weight
is the sum of $(-1)^{|S|}$ over $S\supseteq B$. If a vertex is missing,
toggling the least missing vertex cancels every term with its partner.
If no vertex is missing the only term has weight $+1$. Exactly $m$ edges
cover $2m$ vertices only if they form a perfect matching.

For $m=2$, the full set has weights $(3,2,1)$ and contributes
$3\cdot2+3\cdot1+2\cdot1=11$. The four three-vertex subsets
contribute $-2,-3,-3,-2$ in order of increasing missing vertex.
Smaller subsets give zero. Only the nested pairs $\{1,4\},\{2,3\}$
survive. More generally reflection fixes exactly the completely nested
matching, since different edges have different lengths, so the answer
is always odd.

## Check the formula

Run `python3 -I -B verify.py`. The first computation represents $S$ by
a bit mask. Counting set bits in its intersection with a shifted copy
gives $w_d$. A descending coefficient update multiplies by each linear
factor. This uses $O(4^m m^2)$ arithmetic operations plus the bit counts
and $O(m)$ coefficient storage. A second computation pairs the smallest
unused point recursively, rejecting repeated lengths. The script checks
agreement for $0\le m\le7$. The cancellation proof covers all $m$.
The problem is paraphrased from MathOverflow question 390413 and the
linked Left to Solve record. Credit to the question author and contributors
under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
