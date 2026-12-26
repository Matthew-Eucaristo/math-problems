# Distinguishing adjacent vertices in products of odd cliques

**Proposed answer to Q130.** For all odd $m,n\ge3$,

$$
\chi''_a(K_m\times K_n)=(m-1)(n-1)+2.
$$

The same construction gives $\chi''_a(K_m\times C_n)=2(m-1)+2$ for all such orders. The product here is direct. In the clique case, two cells of an $m$ by $n$ array are adjacent exactly when they differ in both coordinates. If one clique has order one, the graph is edgeless and one color suffices.

[Kamat and Kola, conclusion](https://arxiv.org/pdf/2612.35150v2#page=7) ask for the exact value for odd cliques. Their [Theorem 2.16](https://arxiv.org/pdf/2612.35150v2#page=5) uses Hamilton cycles for an upper bound of $\Delta+3$ for distinct odd primes at least five. We use the idea of marking edges before alternating colors. We arrange the marks into one matching that covers all but one row, including when the orders have a common factor.

## The missing color is the address

A proper total coloring gives different colors to adjacent vertices, to edges meeting at a vertex, and to an edge and either endpoint. Write $S(v)$ for the set of colors on $v$ and its incident edges. In a regular graph of degree $\Delta$ with an edge, a palette of $\Delta+1$ forces every $S(v)$ to be the entire palette. Distinguishing adjacent vertices therefore needs at least $\Delta+2$ colors.

With exactly that many, each vertex misses one color. Our goal is that **each missing color occurs as a miss in just one row**. Cells in a single row are independent, so this will suffice.

## Step 1. Pair up the rows along cycles

Write $m=2h+1$. Use the row labels $\infty$ and the residues modulo $2h$. Take the Walecki cycles, one for each $t=0,\ldots,h-1$, in the order

$$
\infty,\ t,\ t-1,\ t+1,\ t-2,\ t+2,\ \ldots,\ t-(h-1),\ t+(h-1),\ t-h,\ \infty .
$$

For $h=1$ the finite list is just $t,t-1$. The two edges at infinity cover all finite labels as $t$ varies. The finite edges alternate between sums $2t-1$ and $2t$ modulo $2h$. There are $h$ edges of the first sum and $h-1$ of the second, exhausting each sum among unordered pairs of distinct labels. This proves the decomposition.

Orient each cycle as listed. Its successive finite differences are $-1,2,-3,4,\ldots,-(2h-1)$. Choose the edge with difference $h$ modulo $2h$ as the **special transition**, and rotate the cycle to start with it. Over the $h$ cycles these are precisely the antipodal pairs, disjoint and covering all finite rows.

## Step 2. Reserve one matching between each two rows

For a transition $a\to b$, the product edges between these rows split into matchings by the nonzero column shift $d$,

$$
(a,j)\longrightarrow (b,j+d),\qquad j\in\mathbb Z_n.
$$

Every row pair appears in just one orientation. We will use all but one matching on each transition for long cycles. The unused matching may be different on different transitions.

Color the vertices by their row, now numbering $\infty$ as $m-1$ and using arithmetic modulo $m$. Color the reserved matching between rows $a,b$ by $(a+b)/2$ modulo $m$. Division by two is well-defined. At any cell in row $a$, as $b$ runs through the other rows these colors run through all row colors except $a$. Thus each cell already sees all $m$ row colors once, including its own.

## Step 3. Lift each row cycle without a coprimality condition

First assume $m\ge5$. For each $s\in\mathbb Z_n\setminus\{0,2\}$ assign the successive shifts

$$
8s,\quad -8s,\quad s,\quad s,\quad 4-2s,
\qquad\text{then }(s,-s)\text{ repeated }(m-5)/2\text{ times}.
$$

On each transition the shifts are distinct and nonzero as $s$ varies. Indeed their coefficients are units modulo odd $n$, and the potentially zero parameters 0 and 2 are excluded. Exactly one nonzero shift remains for Step 2.

A lap through the rows adds **four** to the column. Since four generates the additive group modulo odd $n$, the lift is a single Hamilton cycle of length $mn$. It traverses the entire matching specified at each transition. Different lifts share no edges.

## Step 4. Mark one or three edges per lift

Focus on the special transition. Use units of four for column numbers, writing the tail column as $4j$. The first shift $8s$ takes it to column $4(j+2s)$. Select marks as follows.

- For $s\ne1$ mark only the edge with $j=1-s$.
- For $s=1$ mark the three edges with $j=0,1,-1$.

There is exactly one mark per tail column. The marked heads, in the same units, are

$$
2+\pi(j),\qquad
\pi(j)=
\begin{cases}
j & j\in\{0,1,-1\},\\
-j & \text{otherwise}.
\end{cases}
$$

This map $\pi$ is an involution, so there is exactly one mark per head column too. Thus the marks cover both special rows exactly once. Across the entire product the marks form a matching missing just row $\infty$.

**Example with seven columns.** Entries below use units of four. A lap advances one place from left to right.

| Tail $j$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Lift $s$ | 1 | 1 | 6 | 5 | 4 | 3 | 1 |
| Head $j+2s$ | 2 | 3 | 0 | 6 | 5 | 4 | 1 |

On lift 1 the marks are one, five and one laps apart in cyclic order. All three gaps are odd. In general the gaps are $1,n-2,1$ laps on this lift and $n$ laps on every other lift. Each lap has odd length $m$. Between consecutive marked edges there are consequently an even number of unmarked edges.

## Step 5. Color and check the signatures

Give all marks one common new color $\star$. Give each lifted Hamilton cycle a private pair of new colors $A,B$. After each mark alternate $A,B$ along the unmarked edges, starting with $A$ and ending with $B$. At each unmarked vertex of the lift both colors occur. At the tail of each mark only $B$ occurs from that pair, and at the head only $A$ occurs. No vertex touches two marks.

This is a proper total coloring since the palettes for different lifts and for Step 2 are disjoint, and the marks form a matching. The only vertices missing $\star$ lie in row $\infty$. Those missing a specific $A$ all lie in its special tail row, and those missing its $B$ in the head row. The desired signature property follows. The palette size is

$$
m+1+2h(n-2)=(m-1)(n-1)+2 .
$$

## Cycle columns and the order-three case

For $K_m\times C_n$ with odd $m,n\ge3$, the available shifts are $1,-1$. On each row cycle take one lift with shifts $1$ followed by $(-1,1)$ repeated $h$ times. A lap adds one, so this is Hamiltonian. Reserve the other shift on every transition. Mark **every** edge of the special transition. These marks cover its two rows exactly once and are $m$ steps apart. The same coloring works with $m+1+2h=2(m-1)+2$ colors. Since $C_3=K_3$, swapping the factors gives the remaining clique case $m=3$, including the three-by-three product.

## Scope and reproduction

Run `python3 -I -B verify.py`. In [the program](verify.py), `construct` returns two dictionaries keyed by cells and unordered edges. A separate validator reconstructs adjacency from all cell pairs and compares the complete incident color sets. It checks both graph families through odd order 17 in each coordinate and six larger cases, a total of 134 products and 1,041,384 edges. A color conflict is deliberately introduced and must be rejected.

[Lean](Marks.lean) checks the involution, the single and triple mark identities, the displacement and the parity arithmetic. The decomposition and total coloring proof above are written. The result is a proposal for review. We have no priority claim or general solution for products of arbitrary class II graphs. The [bipartite-factor result of Banerjee, Geetha and Somasundaram](https://arxiv.org/pdf/2609.03411v1#page=8) has a different hypothesis. The [ordinary total coloring problem](https://arxiv.org/abs/2110.14453v1) does not impose the signature condition.
