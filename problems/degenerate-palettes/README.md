# The maximum degree suffices for large sparse B-colorings

[Zhengxu Jiang, end of §4](https://arxiv.org/pdf/2609.12519v1#page=12), asks whether a $k$-degenerate $K_{2,t}$-free graph of sufficiently large maximum degree $\Delta$ always has a B-coloring with at most $\Delta+t-1$ colors for fixed $k,t\ge3$. A B-coloring gives distinct colors to edges meeting at a vertex and four different colors to every four-cycle.

**Answer.** Yes. Even separate lists of $\Delta$ allowed colors on the edges suffice. The following explicit condition is sufficient, with room in the constants. Put
$$n=\Delta\ge2,\qquad D=2k(t-1),\qquad n\ge1024D\log n.$$
Here $\log$ is natural. For instance $k=t=3$ and $n=200{,}000$ satisfy the condition. For each fixed $k\ge1,t\ge2$ it holds for all sufficiently large $n$. With one common palette the optimum is then exactly $\Delta$, forced by a largest star.

[Jiang's Theorem 4.1](https://arxiv.org/pdf/2609.12519v1#page=11) and [Hu, Kong and Wang, Theorem 1.1](https://arxiv.org/pdf/2609.02845v1#page=2) give the general bound $\Delta+(k-1)(t-1)$ in this setting. Jiang's Theorem A already gives equality with $\Delta$ for planar graphs at a much smaller threshold. We allow arbitrary finite simple graphs under the two sparsity conditions.

## Why keep a random shortlist?

Assign each edge to one endpoint. A vertex will color its assigned edges in a single matching between edges and colors. A row of this matching can lose very few colors to earlier decisions, yet **all** rows could lose the same color. That would be fatal at a full star.

Before starting, randomly thin every list. Keep a color for an edge only if it survives that thinning. This spreads the possible damage from earlier edges. The few earlier edges incident to the current vertex can still take entire columns. We set aside exactly enough columns to cover them.

## The two local counts

Take a vertex order in which every vertex has at most $k$ later neighbors, as supplied by degeneracy. Give each edge to its later endpoint. Process owners from last to first. At $x$ there are $d$ assigned edges, called rows, and $o$ incident edges owned by vertices later than $x$. Thus $d+o\le n$ and $o\le k$. Call an edge old if its owner has already acted. Two edges conflict if incident or opposite on a four-cycle.

**Per row.** Each row $xv$, with $v$ earlier than $x$, conflicts with at most $D$ old edges.

- At most $k$ old edges meet it at $x$ and at most $k-1$ at $v$.
- An old opposite edge $yz$ in $xvyzx$ has $y$ or $z$ later than $x$. There are at most $k-1$ such $y$ adjacent to $v$. For each, at most $t-2$ choices of $z$ remain among the common neighbors of $x,y$ after excluding $v$. There are at most $k$ such $z$ adjacent to $x$, each with at most $t-2$ choices of $y$.

This gives at most $(2k-1)(t-1)\le D$, using the fact that two vertices have at most $t-1$ common neighbors.

**Per old edge.** An old edge $yz$ not through $x$ conflicts with at most $2(t-1)\le D$ rows. If $y$ is adjacent to $x$, count rows with $v$ a common neighbor of $x,z$, including $v=y$ for incidence. Interchanging $y,z$ gives the other possibilities. Old edges through $x$ may conflict with every row.

## A probability estimate for one rectangle of missing choices

Trim each input list to size $n$. Keep each edge-color pair independently with probability $p=1/(8D)$. At $x$ take a set $S$ of $s$ rows and a set $C$ of colors. The cells to consider are all pairs $(e,c)$ with $e\in S$ and $c$ in its input list but outside $C$. Write $m$ for their number.

Use either of the following rules for blocking a cell.

1. For $s\le k$ count **all** old conflicts.
2. For $s>k$ count only old conflicts **not through** $x$.

A cell is blocked if a counted conflicting edge kept its color $c$ on its own shortlist. This allows every potential obstruction at once. Under either rule one old edge-color pair can block at most $D$ of these cells. In rule 1 it can reach at most $s$ rows.

The probability that no cell is both kept and unblocked is at most
$$2\exp(-m/(16D)). \tag{1}$$

Indeed, give each old edge-color pair a weight $w$ equal to the number of cells it can block. We have $0\le w\le D$ and $\sum w\le Dm$ by the two local counts. Let $Z$ be the sum of the weights of kept old pairs, an upper bound on the number of blocked cells. Independence and convexity on $[0,1]$ give
$$
\mathbb E e^{Z/D}=\prod_w(1+p(e^{w/D}-1))
\le\exp\left((e-1)p\sum_w w/D\right)
\le\exp(m/(4D)).
$$
Thus $\Pr(Z\ge m/2)\le\exp(-m/(4D))$. Otherwise more than half the cells are unblocked and their own independent coins miss them all with probability at most $\exp(-pm/2)$. This proves (1).

## Rule out all the ways a star might fail

Fix $x$ with $d>0$. Write $U$ for the union of its row lists, of size between $n$ and $n^2$. Declare $x$ bad if, for some nonempty $S$ and $C\subseteq U$, there is no kept unblocked cell outside $C$, where
$$
|C|=\begin{cases}
s-1 & s\le k,\\
s+o-1 & s>k.
\end{cases}
$$
This depends only on the random shortlists. It quantifies over all possible decisions of earlier owners.

**Small sets, $s\le n/2$.** We have $|C|\le2s$ and $n-|C|\ge n/3$, since $k\le n/6$. Hence $m\ge sn/3$. At fixed $s$ there are at most $n^s(n^2)^{2s}=n^{5s}$ choices. By (1) their total contribution is at most
$$2n^{5s}\exp(-sn/(48D))\le 2n^{-16s}.$$

**Large sets, $s>n/2$.** Here $s>k$. Set $h=n-s-o+1\ge1$, so $|C|=n-h$. Let $a$ be the smallest number of colors outside $C$ in any one row of $S$. Then $a\ge h$ and $m\ge sa$.

For fixed $s,a$ count the possibilities by starting at a row attaining this minimum.

- Choose the omitted $d-s\le h-1$ rows and the minimizing row in at most $n^{h-1}n$ ways.
- Delete $a$ colors from its list and add $a-h$ colors from $U$ to form $C$. This gives at most $n^a(n^2)^{a-h}$ choices.

The product is at most $n^{3a}$. This count allows the lists to be completely different. By (1) the contribution for those $s,a$ is at most
$$2n^{3a}\exp(-na/(32D))\le2n^{-29a}.$$
Summing the small-set geometric series and at most $n^2$ large-set terms gives probability below $n^{-10}$ at any vertex.

## From local estimates to one coloring

The bad event at $x$ reads only coins on edges with both endpoints within distance two of $x$. Thus it is independent of the collection of events at distance greater than four. There are at most $1+n+n^2+n^3+n^4\le2n^4$ vertices within distance four, including itself. The symmetric Lovász local lemma applies since $e\cdot 2n^4 n^{-10}<1$. Fix shortlists with no bad vertex.

Process the owners as specified, using only kept colors. At $x$ remove colors actually used on old conflicting edges from each row. Suppose Hall's matching condition fails on $S$. Its remaining union has at most $s-1$ colors.

- If $s\le k$, enlarge this union to a set $C$ of size $s-1$ in $U$. Every kept cell outside $C$ was blocked under rule 1.
- If $s>k$, include also the colors in $U$ actually used by the $o$ old edges through $x$. Enlarge to size $s+o-1$, possible since $s+o\le n$. Every kept cell outside $C$ was blocked under rule 2.

Either case makes $x$ bad. Hall's theorem now supplies distinct remaining colors for the rows. Every conflict within the star or with an old edge is respected. Repeating this step colors all edges and proves the claim.

## Checks and scope

Run `python3 -IB verify.py` and `python3 -IB independent.py`. The [first program](verify.py) checks the two counts using explicit four-cycles on all ordered simple graphs through six vertices, 33,867 graphs in all. The [second program](independent.py) compares the local condition to actual matching extension on small nonidentical lists over 417,792 local tests and checks the numerical estimates. In all 191,607 cases satisfying the sufficient condition, every tested prior choice extended. These finite checks target the proof's steps. The probabilistic argument establishes existence for arbitrary orders. The threshold is sufficient and no claim of optimality, priority or formal verification is made.
