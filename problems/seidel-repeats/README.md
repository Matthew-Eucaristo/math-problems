# A six-step ceiling for switching at repeated degrees

Start with the connected antiregular graph $A_n$ on $1,\ldots,n$ with $ij$ an edge exactly when $i\ne j$ and $i+j\ge n+1$. At each step, mark the vertices whose degree occurs at least twice. Toggle every edge or nonedge across the cut between marked and unmarked vertices.

**Answer to [Gervacio, Section 7, page 17](https://arxiv.org/pdf/2612.42550v1#page=17).** Under this rule $Q$, the only odd order with a nonconstant cycle is five. For even orders the possible periods are exactly 1, 2, 4 and 6. This concerns labelled graphs and the selector $Q$. The main selector $R$ in the paper switches at one prescribed degree and can have exponentially long periods.

## Find the preperiod and period

Write $m=\lfloor n/2\rfloor=k^2+r$ with $k=\lfloor\sqrt m\rfloor$, so $0\le r\le2k$. Let $\mu$ be the number of steps before the first state on the cycle, and $p$ its length. A period of one means the graph becomes fixed.

**Odd $n$.** For $k\ge4$, $p=1$ and
$$\mu=\begin{cases}
k & r=0\text{ or }2k,\\
k+2 & r=2k-1,\\
k+1 & \text{otherwise}.
\end{cases}$$
For $n=3,5,\ldots,31$, respectively, the preperiods are
$$1,1,1,2,3,6,4,2,3,4,4,4,4,6,3.$$
The periods are one except for $p=2$ at $n=5$. These small orders are a direct finite check by the cut rule in [verify.py](verify.py).

**Even $n$.** If $0\le r\le3$, then $\mu=k-1$ and $p=\max(1,2r)$. For $r\ge4$ put
$$u=\lfloor r/2\rfloor,\quad d=1+(r\bmod 2),\quad h=\lfloor(u-2)/2\rfloor.$$
Then $\mu=k+\lceil r/2\rceil+1+2h$. Replace $u$ by $u-2h$ and, if $h$ is odd, $d$ by $3-d$. Read off $p$.

| Final $u$ | $d=1$ | $d=2$ |
|---|---:|---:|
| 2 | 2 | 1 |
| 3 | 6 | 4 |

For example, $n=24$ gives $m=12=3^2+3$. After two steps the six-cycle begins. At $n=25$ it takes four steps to reach a fixed graph.

## Keep only the switches

Give vertex $x$ a sign $s_x$, initially positive, and flip the sign at each switch. Relative to [the paper's equation (1)](https://arxiv.org/pdf/2612.42550v1#page=3), adjacency has changed exactly between vertices of opposite signs. Thus two sign strings give the same labelled graph exactly when they agree up to global sign. We may flip all vertices of **unique** degree since that gives the same cut.

Let $P_j=\sum_{x=1}^j s_x$. Summing the signed adjacencies and removing the diagonal gives
$$2\deg(x)-n=s_x(P_n-2P_{n-x})-2[2x\ge n+1].$$
Use the pairs $L_i=m+1-i,\ R_i=m+i$ from the center outwards for $1\le i\le m$. In symmetric states both members of a pair have sign $a_i$. Write $S_i=\sum_{h=1}^i a_h$, $S_0=0$.

A recurrent shape below consists of alternating constant blocks from the center of lengths
$$1,3,5,\ldots,2j-1$$
followed by a constant tail of $m-j^2$ signs opposite to the last block. Each block $h$ ends at a partial sum of magnitude $h$, with the sign of the block. Its starting sums $S_{i-1}$ run through $-(h-1),\ldots,h-1$ once in one direction or the other.

## Odd order

Normalize the extra vertex $2m+1$ to have positive sign. For symmetric pairs the scores $(2\deg(x)-n+1)/2$ at left and right are
$$-a_i S_{i-1}-[a_i=-1],\qquad a_i S_{i-1}-[a_i=-1].$$
The extra score is $S_m$. In the block shape take the last block negative and the tail positive. Each block gives two copies of an integer interval, centered at $-1$ for negative blocks and zero otherwise. For $j\ge1$ their union is $[-j,j-2]$. All these scores repeat.

Put $R=m-j^2$. Tail pair $t=0,\ldots,R-1$ has scores $j-t,-j+t$. The extra score is $R-j$. If $R\ge2j+1$, exactly the pairs $t\ge2j+1$ and the extra vertex have unique scores. This also holds at $j=0$ starting with all signs positive. Flipping and normalizing yields the next block. Hence the first $k$ steps produce the $k$ blocks without stopping.

At $R=r$, the endpoints $r=0,2k$ give only repeated scores. Otherwise the only singleton is the left vertex at $t=0$, together with the left vertex at $t=1$ if $2\le r\le2k-2$.

Suppose we have flipped the first $d$ left tail vertices, $d=1$ or $2$. Substituting in the score formula shifts each old block interval by $d$ times its sign. The last two intervals overlap or touch since $k\ge4$. Together they cover $[-k-d,k-2+d]$ with multiplicity at least two. The remaining scores are

| Vertex | Score |
|---|---|
| Left with $t<d$ | $1-k+t-d$ |
| Left with $t\ge d$ | $k-t+d$ |
| Right | $-k+\lvert t-d\rvert$ |
| Extra | $r-k-d$ |

All lie in the covered interval except when $d=1$ and $r>1$, where the left vertex at $t=1$ has the unique score $k$. Flipping it gives $d=2$. This proves the odd formula, since every nonterminal cut changed the graph.

## Even order

Here the degrees in each symmetric pair are $m\pm a_i S_{i-1}$. Therefore the pairs stay symmetric. Read $a_i$ as a walk with unit steps. **Reverse each step leaving a positive absolute height that occurs just once among the starting heights.** Height zero is always protected since the two degrees coincide.

In the block shape, the positive absolute heights through $j-1$ have already occurred at least twice. The tail starts at height $j$ and heads inward. If $R\ge2j+1$, only the steps after the first $2j+1$ in the tail switch. Indeed the signed starting heights run from $j$ down through $-j$ before that point, up to overall sign. Starting at $j=0$, this proves the block rule up to $j=k$. At $r=0$ the last update changes nothing and the first fixed state is at $k-1$.

For $r>0$ the first $k^2$ signs now remain unchanged. Orient the walk to start its tail at $k$ and subtract $k$ from the heights there. No tail step can start at or below original height $-k$ because $r\le2k$. All translated negative starts are protected by the blocks. We are left with a word of $r$ minus signs. **Flip precisely the steps leaving unique nonnegative starting heights.**

For $r=1,2,3$ the entire reduced cycles are listed in order.

| $r$ | Successive words |
|---|---|
| 1 | `-`, `+` |
| 2 | `--`, `+-`, `-+`, `++` |
| 3 | `---`, `+--`, `++-`, `--+`, `+-+`, `+++` |

The last word in each row already occurred at step $k-1$ with the same blocks. If $k\ge2$, the state one step earlier differs on the fixed blocks, since its last two blocks would have the same sign. This proves minimality.

### Reducing a longer tail

Write $+^v$ or $-^v$ for a run of $v$ equal steps. For the first $\lceil r/2\rceil$ updates, only the peak switches. In $+^p-^{r-p}$ with $p<\lceil r/2\rceil$ the descent visits every lower nonnegative starting level of the ascent. At $p=\lceil r/2\rceil$ the peak and also the first $d$ steps switch. We now have
$$-^d\quad +^u -^{u-1}.$$

Treat the first run as a prefix. Relative to the start of the remaining suffix, the highest start in this prefix is $d$ and occurs once. Every lower eligible level has already occurred at least twice in the prefix. As long as the suffix visits $d$ among its starts, the prefix is fixed and only levels above $d$ can trigger a switch.

For $u\ge4$, the suffix first becomes $+^{u+1}-^{u-2}$ by flipping its peak. Now the ascending starts $d+1,\ldots,3$ and the peak $u+1$ are unique above $d$. Flipping them gives
$$\underbrace{+^{d+1}-^{3-d}}_{\text{add to prefix}}\quad +^{u-2}-^{u-3}.$$
The new part of the prefix visits the old top again and has a new highest start $d+1$ occurring once. This is $3-d$ above the new suffix start. Thus each pair of updates subtracts two from $u$ and exchanges the values of $d$.

At $u=2$ or $3$ the reduced cycles are as follows. Each listed suffix visits $d$, so the prefix stays fixed.

| $u$ | $d$ | Successive suffixes |
|---|---|---|
| 2 | 1 | `++-`, `+++` |
| 2 | 2 | `++-` |
| 3 | 1 | `+++--`, `++++-`, `++--+`, `+++-+`, `+++++`, `++---` |
| 3 | 2 | `+++--`, `++++-`, `+++-+`, `+++++` |

The state just before this cycle disagrees with its fixed prefix. If no reduction was needed, the initial $d$ signs were still positive. Otherwise the new negative run in the last prefix extension was still positive. This establishes the exact preperiod and period.

## Checks

Run `python3 -IB verify.py` for [literal adjacency updates](verify.py) at all orders 2 through 512. Run `python3 -IB independent.py` for [138 additional sign computations](independent.py) up to order 3,527, the terminal cycles and the first 300 tail lengths. The second program reads the predicted formula from the first file. The graph and sign evolutions are implemented separately.
