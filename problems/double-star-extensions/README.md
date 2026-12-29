# Double stars can beat even a strictly larger star bound

**Q384 · proposed answer to the last question of [Problem 9.2](https://arxiv.org/pdf/2612.18292v1#page=8) of Khamseh and Safareh.** For every fixed number $t\ge3$ of colors there are infinitely many counterexamples to [Question 1.2](https://arxiv.org/pdf/2612.18292v1#page=2) in each of two regimes. In one the double star is balanced. In the other the star bound strictly exceeds the order of the double star. This answers the existence questions, leaving a classification of all pairs $(a,b)$ open.

Write $R_t(G)$ for the least $n$ such that every coloring of the edges of $K_n$ with $t$ colors contains a copy of $G$ missing at least one color. Let $D(a,b)$ have centers joined by an edge with $a$ and $b$ leaves, $1\le a\le b$.

## A small picture to keep in mind

Use three colors and take $a=7$, $b=16$. The tree has 25 vertices. The threshold for its largest star $K_{1,17}$ is 26. Even on 26 vertices a coloring below blocks every proposed pair of centers. If the center edge misses a color, at least two other vertices see both centers in that very color. This leaves at most 22 possible leaves. The tree needs 23.

## Color by direction

Fix any prime $p\ge2t-1$. Split the $p+1$ directions of the affine plane over the field of $p$ elements into $t$ sets of at least two each. Color a pair of points by the set containing the direction of its line.

Suppose $xy$ misses color $i$. Choose two distinct directions $d,e$ in that color. The $d$-line at $x$ and the $e$-line at $y$ meet in a point $z$ distinct from the endpoints. Interchanging $d,e$ gives a second common neighbor. They differ since the two lines at $x$ meet only in $x$.

Replace each point by at least $s$ vertices, where $s\ge1$. Keep the colors between groups and assign arbitrary colors inside each group. Every pair has at least $2s$ common neighbors in each color it misses. For distinct groups use the two intersections. Within one group each direction already supplies $(p-1)s$ or more neighbors.

Choose

$$
 s=\left\lfloor\frac{a+b+1}{p^2-2}\right\rfloor,\qquad n=a+b+1+2s.
$$

When $s\ge1$ we have $n\ge p^2s$, so the replacement is possible. To avoid a color missing from the center edge, at most $n-2-2s=a+b-1$ leaves are available. Hence

$$
 R_t(D(a,b))\ \ge\ a+b+2+2\left\lfloor\frac{a+b+1}{p^2-2}\right\rfloor.
$$

For $s=0$ this follows directly by order.

## Two consequences

**Balanced.** With $a=b$, the bound for $K_{1,a+1}$ is at most $a+2+\lfloor a/(t-1)\rfloor\le2a+2$ by Lemma 2.1 of the paper. The displayed improvement over the tree order is already positive for $2a+1\ge p^2-2$, and grows linearly in $a$ for fixed $t$. For three colors the 16-point construction in [Q383](../double-star-growth/README.md) is stronger.

**Strict star dominance.** Take any even $q\ge2$ with $tq+2\ge p^2$, and put

$$
 a=q-1,\qquad b=(t-1)q.
$$

The tree has order $tq+1$. Lemma 2.1 gives $R_t(K_{1,b+1})\le b+2+\lfloor b/(t-1)\rfloor=tq+2$. For the reverse inequality label $tq+1$ vertices in a circle. Split the distances $1,\ldots,tq/2$ into $t$ blocks of $q/2$ distances each and color by block. Every color has degree $q$ at every vertex. Omitting any color leaves exactly $b$ incident edges. Thus the star threshold is $tq+2$.

Apply the plane coloring on exactly $tq+2$ vertices with at least one copy of each point. The common-neighbor guarantee of two suffices, since $a+b=tq-1$. This gives

$$
 R_t(D(q-1,(t-1)q)) \ \ge\ tq+3
 \ >\ R_t(K_{1,(t-1)q+1})=tq+2 \ >\ a+b+2.
$$

There are arbitrarily large even $q$ satisfying the size condition. For the opening example take $t=3$, $p=5$ and $q=8$.

## Verification

Run `python3 -IB verify.py` and `python3 -IB independent.py` in this directory. [The first program](verify.py) checks circular star witnesses and plane colorings with three through seven colors. [The second](independent.py) generates lines by repeated steps, assigns directions to colors differently and counts the union of available leaves for every eligible pair of centers in four balanced examples. The proofs use elementary affine geometry for all primes in the stated range. The checks are finite illustrations. No priority or formal verification is claimed.
