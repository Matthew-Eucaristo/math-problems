# The best wiring changes with the shock rate

**Q431 · proposed answer to a follow-up.** [Romero, §4, pp. 3–4](https://arxiv.org/pdf/2612.20479v1#page=3) classifies uniform winners through cycle rank two. We ask for an optimal design at **each** probability for the next two budgets. This is our extension of the paper. Its explicit degree conjecture is treated separately in [Q430](https://matthew-eucaristo.github.io/math-problems/explore/q430.html). The argument below is independent of that conjecture.

Take any connected simple graph on $n$ vertices with $m$ edges. Each unordered pair of adjacent edges is hit independently with probability $1-p$. If hit, it loses both edges. Maximize the probability of staying connected. Write $k=m-n+1$ for the cycle rank, $y=(1-p)/p$, and assume $0<p<1$. A subdivision replaces an edge by a path using all indicated extra vertices.

## Designs and a crossover

* **$m=n+2$.** Take the complete graph on four vertices and put all $n-4$ additional vertices along one edge. This wins for every $p$.
* **$m=n+3$ and $n=5$.** Use a wheel, a square with a hub adjacent to all four corners. At $n=6$ take $K_{3,3}$, with every vertex of one triple joined to every vertex of the other triple.
* **$m=n+3$ and $n\ge7$.** Compare A, the graph $K_{3,3}$ with one edge subdivided by $n-6$ vertices, and B, the five-vertex wheel with one **rim** edge subdivided by $n-5$ vertices. Choose A above $p_*\approx0.05190660$ and B below it. Both win at the threshold. These are optimal designs, with no uniqueness assertion.

The two reliability functions are
$$
 R_A=p^{n+12}(1+18y+86y^2+56y^3+5y^4),\qquad
 R_B=p^{n+13}(1+18y+102y^2+119y^3+44y^4+6y^5).
$$
Dividing $R_A-R_B$ by $p^{n+13}y$ gives $1+2y+23y^2+17y^3-y^4$. There is exactly one positive root since dividing by $y^4$ gives a strictly decreasing function from positive infinity to $-1$. The threshold is $1/(1+y)$ at this root. Once the upper envelope is proved, **no uniform winner can exist** here. A single polynomial agreeing with A throughout an open interval would equal A everywhere and lose below the threshold.

### Example and limitations

At seven vertices and ten edges, a shock silence probability of 0.95 gives connectivity probabilities about 0.82784 for A and 0.80574 for B. At 0.05 the wheel wins by about 0.48% relative, but **both probabilities are about $2\times10^{-19}$**. A relative advantage in that regime is little comfort. In particular $p$ is the probability that a specific pair shock stays silent. Link survival depends on both endpoint degrees. Changing this exposure model can change the design.

Run `python3 -IB design.py 7 10 0.95` for an optimal edge list, the exact probability in factored form and a decimal estimate. Use `1/20` in place of `0.95` to see the other design. The choice uses rational arithmetic.

## Reduction to finitely many graphs

Write $N=\sum_v\binom{d_v}2$. Following the paper, write reliability as $p^N A(y)$ where the coefficient of $y^j$ counts sets of $j$ shocks leaving a connected graph. At equal order, a design with data $(A,N)$ dominates one with $(B,N+z)$ if $z\ge0$ and $A(y)(1+y)^z$ dominates $B(y)$ coefficient by coefficient. This uses $1+y=1/p$.

**Trees outside the core.** Repeatedly remove leaves. The core is connected, retains cycle rank $k$, and has minimum degree two. If $a>0$ vertices were removed then all shocks involving a removed edge are fatal since that edge is a bridge. At least $a+1$ such shocks exist. Root the attached trees at the core. If $b$ edges leave the core, the removed vertices contribute at least $a-b$ shocks from their children. The $b$ edges at the core each make at least two pairs with core edges. Thus the polynomial $A$ stays unchanged and $N$ increases by at least $a+1$.

**Suppress the degree-two vertices.** The result is a connected multigraph, the kernel, with all degrees at least three. Mark every edge whose path had internal vertices. A loop needs at least two internal vertices. In a parallel class at most one edge can be direct. Since
$$
 \sum_{\mathrm{branches}}(d_v-2)=2k-2,
$$
the kernel has at most $2k-2$ vertices. At a given order $n$ the core has
$$
 N=n+4k-4+z,\qquad z=\sum_{\mathrm{branches}}\binom{d_v-2}2 .
$$
This follows by expanding the binomial at each vertex.

All shocks at degree-two vertices are fatal. Other shocks act on pairs of **incidences** at a branch. A marked path hit at both ends strands its interior, including for a loop. If hit only at one end its interior stays attached at the other end. Therefore a set of branch shocks succeeds exactly when no marked path is hit at both ends and the kernel with all touched edges removed stays connected. Path lengths beyond the marking requirements have no effect on $A$. Adding another vertex along a marked path simply multiplies reliability by $p$.

**Reduce the markings.** Replacing a marked non-loop by a direct edge when simplicity permits can only enlarge the family of successful branch shocks. An edge hit at both ends no longer leaves a stranded interior. Move the freed vertices to any remaining marked path. Hence, whenever there was at least one mark, keep only loops and all but one edge per parallel class marked. If the kernel is simple keep just one mark, trying each possible edge. Test the marked graphs with the shortest allowed lengths. Extending any of these marks respects the comparison since it adds one to $N$ per vertex. The same observation absorbs any pendant vertices by putting them on a marked path instead.

## The finite comparison

The following is a computer-assisted finite step. The script uses no graph database or third-party libraries. It generates all partitions of $2k-2$ into positive parts, adds two to each part for the degrees, then tries every possible loop count and distribution of the residual degree to later vertices. It suppresses isomorphic repetitions using permutations preserving degrees. It keeps each allowed single mark in simple kernels even when equivalent by symmetry.

| Cycle rank | Marked cases by number of branch vertices, starting at one | Total | Exceptions to the first design |
|---|---|---:|---:|
| 3 | 1, 4, 5, 10 | 20 | 0 |
| 4 | 1, 7, 20, 36, 37, 33 | 134 | 4 |

For rank three the proposed subdivided graph has $N=n+8$ and coefficients $(1,12,20,2)$. In every case the target times $(1+y)^z$ dominates the computed polynomial. For rank four take A as target. The only four exceptions all give the polynomial of B with $z=1$. They are the four rim choices of the wheel. For $n\ge7$ both designs are available.

**Unmarked kernels and small orders.** The unmarked connected simple kernels give the following complete list. A triangular prism is two triangles joined by three corresponding edges.

| Kernel | $N$ | Coefficients from constant upward |
|---|---:|---|
| Complete graph on four vertices | 12 | 1, 12, 24, 4 |
| Wheel on five vertices | 18 | 1, 18, 106, 136, 53, 8 |
| Complete bipartite $K_{3,3}$ | 18 | 1, 18, 90, 72, 9 |
| Triangular prism | 18 | 1, 18, 90, 50, 3 |

For each bare kernel on $v$ vertices with a nonempty pendant forest, compare the first subdivided design of its rank at the final order, whenever that design exists. The target polynomial times $(1+y)^{N-(v+4k-4)+1}$ dominates the bare polynomial in the table, covering even the smallest possible pendant penalty. For rank three at four vertices only the complete graph exists. For rank four at six vertices the bare $K_{3,3}$ dominates the prism and its own subdivided polynomial. It also dominates B after multiplying its polynomial by $1+y$ to account for the extra shock in B. At five vertices the two possibilities are obtained by omitting two edges of the complete graph. The disjoint omission gives the wheel. Adjacent omission gives $N=19$ and coefficients $(1,18,112,164,74,12)$, dominated by the wheel polynomial times $1+y$.

## Reproduce and cross-check

Keep `verify.py`, `small.py` and `design.py` together. Run `python3 -IB verify.py`.

1. A dynamic program processes shocks, keeping the polynomial of outcomes for each deleted edge set. A disconnected state can be discarded permanently. Successful states delete at most $k$ edges.
2. A separate calculation enumerates candidate deleted sets $D$ with connected remainder. It counts exact unions by inclusion–exclusion,
$$
 \sum_{S\subseteq D}(-1)^{|D|-|S|}(1+y)^{\sum_v\binom{d_S(v)}2}.
$$
It includes all shocks and uses component merging instead of the first checker's reachability test.
3. An independent catalog grows connected **simple** graphs by adding a vertex and a nonempty neighborhood. Every connected graph has a removable non-cut vertex, and removing it cannot increase cycle rank. The checker verifies orbit totals against a separate recurrence based on the component of vertex zero. Through seven vertices the two budgets cover 288 representatives of 600,907 labeled graphs. The polynomial comparison is repeated directly on them.

These computations give a reproducible finite certificate. They are not a proof-assistant formalization.
