# The exponential growth rate of non-transitive dice cycles is two

[Vadim Genkin, *Long non-transitive cycles of dice*, Problem 11.1, PDF p. 18](https://arxiv.org/pdf/2612.35806v1#page=18) asks whether $\log_2 c(n)/n$ has a limit. **Yes, the limit is 2.** This proves the exponential conclusion of [Conjecture 11.3, p. 19](https://arxiv.org/pdf/2612.35806v1#page=19). The density questions and equality with the maximum packing remain unresolved here.

In fact for all sufficiently large $n$ we get every cycle length from 3 through an integer $D$ satisfying

$$
\log_2 D \ge 2n-O(n^{2/3}\log n).
$$

This advances Problem 11.4 on p. 19. Lengths above $D$ up to $c(n)$ may still have gaps.

## A construction with independently adjustable edges

Recall the [definitions on pp. 1–2](https://arxiv.org/pdf/2612.35806v1#page=1). A die is a multiset of $n$ ranks from $1,\ldots,n$. An arc $X\to Y$ requires exactly $W=\lfloor n^2/2\rfloor+1$ strictly winning face pairs. Write $w(X,Y)$ for that count before testing equality. For the neutral graph at even $n$ take $W=n^2/2$.

We can realize any simple oriented graph of fixed maximum total degree at most $\Delta\ge2$ with at most $D$ vertices as a subgraph, with $D$ below depending on $\Delta$. Opposite arcs on one pair are excluded from the input. Extra arcs are harmless. We use different parts of each die for its identity and for tuning its comparisons.

Take $q=\Delta^2+1$. Greedily color the vertices with $q$ colors so vertices within undirected distance two have distinct colors. Each vertex has at most $\Delta+\Delta(\Delta-1)$ others in this range. Thus its neighbors all have different colors.

Choose integers $b\ge1$ and even $s\ge q+2$ such that

$$
m=n-q(q-1)s>0,\qquad mb+2\le s^2.
$$

Use the first $m$ ranks for $m$ base faces. Above them, allocate a separate interval of $2s$ ranks and $2s$ faces to each unordered color pair. Whenever two dice are compared, wins between different intervals total exactly half the face pairs across intervals. Indeed each interval contributes the same number of faces on either side. Thus the deviations of wins from half the number of face pairs add over intervals.

Partition the first $m$ ranks into consecutive groups of size $b$, with the last possibly shorter. Each group of size $r$ has exactly $r$ faces chosen freely inside it. Give distinct bases to all vertices, feasible up to

$$
D=\prod_r \binom{2r-1}{r}
$$

where each group contributes one factor by stars and bars. Distinct bases keep the completed dice distinct. For any ordered pair of bases, its win count $w_0$ satisfies

$$
|2w_0-m^2|\le \sum_r r^2 \le mb
$$

since only comparisons within a group can affect the deviation. Ties here count as zero wins.

## How one color pair tunes an arc

In the interval for colors $i<j$ use the following local ranks, with $T=2q+4\le2s$. Each die has two halves of size $s$ in this interval. For any integer $0\le k\le s^2$, write $k=as+h$ with $0\le h<s$, and let $d$ be 1 if $a<s$ and 0 otherwise.

| Color | Lower half | Upper half |
|---|---|---|
| $i$ | $s-a-d$ copies of 1, $d$ of 3, $a$ of 5 | $s/2$ each of $T-2,T$ |
| $j$ | $h$ copies of 2, $s-h$ of 4 | $s$ copies of $T-1$ |
| Other, indexed by $u=0,\ldots,q-3$ | $s$ copies of $6+u$ | $s$ copies of $T-3-u$ |

For example, $s=8,k=23$ gives two 5s, one 3 and five 1s against seven 2s and one 4. The two 5s win 16 pairs and the 3 wins seven.

Between distinct colors, every comparison except $i$ against $j$ in either order gives exactly $2s^2$ wins. One side has half its faces strictly above and half strictly below all faces of the other, by nesting. For $i$ against $j$, the lower halves give $as+dh=k$ wins, including $a=s$ when $h=0$. The upper halves give $s^2/2$ and the cross comparisons give $s^2$. Hence the deviation is $k-s^2/2$. The reverse deviation is its negative because their supports are disjoint.

For each arc, compute in its direction the missing adjustment

$$
z=W-\frac{n^2-m^2}{2}-w_0.
$$

This is an integer since $n-m$ is even, and $2|z|\le 2+mb\le s^2$. In the interval for its endpoint colors take $k=s^2/2+z$ when the arc goes from $i$ to $j$ and $k=s^2/2-z$ otherwise. Assign the two rows to its endpoints. No vertex receives two prescriptions for the same interval since its neighbors have different colors. Unassigned rows can use $k=0$. On every arc just one interval contributes the required $z$ and all other helper intervals contribute zero deviation. Together the wins are exactly $W$.

## Counting and consequences

For fixed $\Delta$ let $b=\lceil n^{1/3}\rceil$, $s=2b^2$. For all sufficiently large $n$ the conditions hold since $m=n-O_\Delta(n^{2/3})$ and $nb+2\le b^4+2\le s^2$. The largest binomial coefficient in row $2r$ is at least the average, so

$$
\binom{2r-1}{r}=\tfrac12\binom{2r}{r}\ge\frac{4^r}{2(2r+1)}.
$$

There are $\lceil m/b\rceil$ groups, giving $\log_2 D\ge 2m-\lceil m/b\rceil\log_2(4b+2)$. Taking $\Delta=2$ and a directed cycle of any length from 3 through $D$ proves the claim. The upper bound $c(n)\le\binom{2n-1}{n}<4^n$ gives the stated limit by squeezing.

For even $n$ we may also take $\Delta=4$ and the neutral target, prescribing a directed cycle of any length $3\le L\le D-2$ plus a triangle meeting it in just one vertex. This is a flagged cycle in [Definition 3.2, p. 6](https://arxiv.org/pdf/2612.35806v1#page=6). By Bertrand's postulate one can choose prime $L$ between $\lfloor(D-2)/2\rfloor$ and $D-2$ for large $n$, as suggested after Conjecture 11.3.

## Verification scope

Run `python3 verify.py` to enumerate the helper counts at five sizes and compare complete dice for every length 3–81 in $G_{168}$, a length-1000 cycle in $G_{169}$ and a flagged length-13 cycle in $H_{5448}$. These use finite parameters satisfying the displayed inequalities.

Run `lean Correction.lean` with Lean 4.37.1. It checks the two lower-half win formulas for arbitrary admissible $k,s$, both signs of the adjustment, the stacking identity and the final arithmetic. The assignment, counting argument and asymptotic conclusion are written proofs. No priority claim is made.
