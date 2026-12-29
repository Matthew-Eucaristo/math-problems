# A limit and a linear excess for balanced double stars

**Q383 · partial answer to [Khamseh and Safareh, Problem 9.2, first two questions](https://arxiv.org/pdf/2612.18292v1#page=8).** Join two centers and give each $a$ private leaves. Write $R(a)$ for the least order of a complete graph in which every three-edge-coloring contains this tree using at most two colors. We propose

$$
 2a+2+2\lfloor a/7\rfloor \le R(a)
 \le \left\lceil(12a+6)/5\right\rceil,
 \qquad
 \frac{16}{7}\le\lambda=\lim_{a\to\infty} R(a)/a < \frac{12}{5}.
$$

The linear excess and existence questions have affirmative answers by the constructions below. **The numerical value of the limit remains undetermined.** Section 7 gives convergent, finite bounds. [Q384](../double-star-extensions/README.md) treats the other parameters in the same problem.

The key to the upper bound is a change in perspective. A center incident with too many edges of one color can escape a test in that color. Its remaining degree budget is then small. The other two colors have to reach many vertices through this small budget, which forces a large number of edges between particular classes. Counting those edges again through two-step paths gives incompatible inequalities.

## 1. A test for a bad coloring

Call a coloring **bad** if it contains no such copy. At order $n$ put $L=n-2a-1$. In color $i$ write $N_i(x)$ for the neighbors of $x$ and $d_i(x)$ for their number. Define

$$
 H_i=\{x:d_i(x)\ge n-a-1\},\qquad L_i=V\setminus H_i.
$$

Call these vertices heavy and light in $i$, respectively. For $n\ge2a+2$ the heavy sets are disjoint. By [Lemma 2.2 of the paper](https://arxiv.org/pdf/2612.18292v1#page=2) badness is equivalent to the following condition.

> If $x,y$ are light in $i$ and their edge has another color, then $|N_i(x)\cap N_i(y)|\ge L$.

Indeed the available leaves at each center number at least $a$. Their union has size $n-2-|N_i(x)\cap N_i(y)|$. A choice of disjoint leaf sets is possible exactly when that size is at least $2a$.

If some $d_i(x)<L$, then every vertex outside $N_i(x)\cup\{x\}$ is heavy in $i$. Thus $|H_i|\ge n-L=2a+1$. For $n\le 3a+1$ this can happen for at most one color.

## 2. Sixteen points give a linear excess

On the numbers $0,\ldots,15$ take addition to be bitwise exclusive-or, written $\oplus$. Color $xy$ by the row containing $x\oplus y$.

| Color | Differences |
|---|---|
| 1 | 1, 2, 4, 8, 15 |
| 2 | 3, 5, 7, 10, 11 |
| 3 | 6, 9, 12, 13, 14 |

In each row the ten sums of distinct entries are exactly the ten other nonzero numbers. Thus if $xy$ misses a color, write $x\oplus y=p\oplus q$ with $p,q$ in that row. The two common neighbors are $x\oplus p$ and $x\oplus q$. This is the familiar three-color decomposition into Clebsch graphs. Only the displayed sums are needed.

Put $s=\lfloor a/7\rfloor$. For $s\ge1$ replace each point by at least $s$ copies, with $2a+1+2s\ge16s$ vertices in total. Keep the colors between groups and color inside groups arbitrarily. A pair in different groups has at least $2s$ common neighbors in each missing color. A pair in one group has at least $5s$. This is enough since $L=2s$. For $s=0$ use the order of the tree itself as the lower bound.

For example at $a=14$, start with two copies of every point and add one more copy of zero. Any candidate pair of centers loses at least four potential leaves out of the 31 available vertices. It needs 28.

## 3. The limit exists

Let $M_a=R(a)-1$. We have $2a+1\le M_a\le3a+1$ by the order bound and [Corollary 3.2](https://arxiv.org/pdf/2612.18292v1#page=3). Take a bad coloring at $n=M_a$, with $n\ge2a+2$. Replace each point by $t$ copies, for a positive integer $t$. Inside all groups use the unique color with a degree below $L$ if there is one, and otherwise any one color. Set $b=t(a+1)-1$.

* The new heavy threshold is $tn-b-1=t(n-a-1)$. Every old heavy remains heavy in all its copies.
* The new common-neighbor requirement is $tn-2b-1=t(L-1)+1\le tL$. For distinct groups use copies of the old witnesses. Within a group every other color has at least $tL$ external neighbors.

Thus $M_b\ge tM_a$. When $M_a=2a+1$, the same inequality follows from the order bound. Badness persists when the specified number of leaves increases. Taking $t=\lfloor(b+1)/(a+1)\rfloor$ for general $b\ge a$ shows

$$
 \liminf_{b\to\infty} R(b)/b \ge M_a/(a+1).
$$

Taking the supremum over $a$ and using $M_b/(b+1)$ in that same supremum gives the reverse bound on the limsup. Hence $\lambda=\sup_{a\ge1} M_a/(a+1)$.

## 4. Two restrictions on heavy vertices

For the upper bound fix

$$
 L=\lceil(2a+1)/5\rceil,\qquad n=2a+1+L,\qquad u=n/12.
$$

Suppose there is a bad coloring. Here $L\ge2u$, $a\le5u$, $n-a-2\le7u$ and $L\le a$. If there are no heavy vertices, all pairs need witnesses in two colors. Each triangle supplies at most one witness, given by the middle of a two-edge path whose third edge has another color. This would give $2L\binom n2\le\binom n3$, contradicting $6L\ge n$.

**Every color degree is at least $L$.** Otherwise Section 1 gives a color $i$ with $h=|H_i|\ge n-L$. Fix $x\in H_i$ and write $j,k$ for the other colors. Each of their degrees at every vertex of $H_i$ is at least $L$, since no second color can have a smaller degree. They sum to at most $a$. For each color count paths from $x$ to the other vertices of $H_i$ which are non-neighbors in that color. Write $d=d_j(x)+d_k(x)$. There are at least $L(2(h-1)-d)$ required paths. An intermediate vertex inside $H_i$ supplies at most $a-L-1$ of them, and one outside supplies at most $h-1$. The two sets of intermediates are disjoint. Therefore

$$
 2L(h-1)\le d(a-1)+(n-h)(h-a+L)
 \le a(a-1)+(n-h)(h-a+L).
$$

The left side minus the last expression increases for $h\ge n-L$, as its derivative is $3L+2h-n-a>0$. At $h=n-L$ the difference is $L(3a-1-L)-a(a-1)>0$. Indeed $2a/5\le L\le a$ and the difference at $2a/5$ is $a^2/25+3a/5$. This proves the degree assertion.

**Each heavy vertex needs many edges of the third color.** For $x\in H_i$ put $A=N_j(x)$ and $B=N_k(x)$. For each $y\in B\setminus H_j$, at least $L$ edges go from $y$ to $A$ in color $j$. Each $z\in A\setminus H_k$ likewise needs $L$ edges into $B$ in color $k$. The two counts use disjoint edges. Thus, for $w(x)=|B\cap H_j|+|A\cap H_k|$,

$$
 w(x)\ge |A|+|B|-|A||B|/L\ge 15u/8.
$$

For the last step put $s=|A|+|B|\in[4u,5u]$ and use $s-s^2/(8u)\ge15u/8$. The edges counted by $w(x)$ join different heavy classes in the unique color distinct from both classes.

## 5. Count all the forced paths

Measure vertex counts in units of $u$ and edge or incidence counts in units of $u^2$. Sort the three heavy class sizes as $x\le y\le z$, and put $H=x+y+z$, $C=xy+yz+zx$. Denote the total of $w(v)$ over heavy vertices in edge units by $W$. Each third-color edge is counted twice and at most once at the largest class. Consequently

$$
 W\ge W_0=\tfrac{15}{8}\max(H,2z).
$$

Fix color $i$ with heavy class size $t$. Put $Y=H-t$, also using $Y$ for the other heavy vertices, and $U$ for all vertices heavy in no color. The light set $L_i$ has size $12-t$. Count color-$i$ incidences starting in $Y$. Let $l_i,v_i,s_i$ count those ending in $Y,U,H_i$, respectively. Let $J_i$ count incidences inside $H_i$ of colors other than $i$, twice per edge.

We claim

$$
 2Y(12-t)\le 5l_i+9v_i+(8-t)s_i+\min(4s_i,YJ_i). \tag{1}
$$

To see this, temporarily use raw counts. For $p\in Y$ write $d^L(p)=|N_i(p)\cap L_i|$, with the same notation for any other vertex. The test on pairs gives

$$
 2u(|L_i|-1-d^L(p))\le\sum_{q\in N_i(p)}(d^L(q)-1).
$$

Since $d_i(p)\ge2u$, the subtractions of one can be dropped on both sides. Move $2u d^L(p)$ to the right and sum over $p$. An intermediary in $Y$ has degree at most $a-L\le3u$ in $i$. One in $U$ has at most $7u$. Including the moved term, their contributions are bounded by $5u$ and $9u$ per incidence. For $q\in H_i$, let $j(q)$ count its non-$i$ edges inside its own class. Its degree is at most $n-1-2L\le8u-1$, so

$$
 d^L(q)\le (8-t)u+j(q),\qquad d^L(q)\le (12-t)u.
$$

Each $j(q)$ is used at most $Yu$ times. Divide by $u^3$ to get (1).

Now $\sum_i(l_i+v_i+s_i)\le5H$, $\sum_i l_i=W+\sum_i J_i$, and $\sum_i s_i=C-W/2$. The first inequality is the non-own degree budget of each heavy vertex. For the second identity an edge counted in the $l_i$ either lies inside a different heavy class or is a third-color edge. The last counts the remaining edges between heavy classes.

Summing (1) gives, after using these facts,

$$
 4C-3H\ge 4W+\sum_i \big((1+t)s_i+4J_i-\min(4s_i,YJ_i)\big).
$$

For $Y>0$ the last two terms involving $J_i$ together are at least $-\max(0,4-16/Y)s_i$, by splitting at $YJ_i=4s_i$. The tangent bound $16/Y\ge32/9-16Y/81$ follows by squaring $Y-9$. So the bracket is at least $b(t)s_i$, where

$$
 b(t)=t+5/9-16(H-t)/81.
$$

This also works when $Y=0$. Write $A=b(x), B=b(y), D=b(z)$, in increasing order. The smallest class can take at most $x(y+z)$ of the $s_i$. The largest takes at least $z\max(x+y-5,0)$ because its vertices have at most five units of non-own degree each. Start by assigning coefficient $B$ to every counted edge, then allow the maximum discount at the smallest class and the mandatory increase at the largest. Since $y\le6$ gives $4-B/2>0$, we obtain

$$
 0\ge F=3H-4C+(4-B/2)W_0+A x(y+z)+B yz+(D-B)z\max(x+y-5,0).
$$

## 6. The opposite inequality

We need only a fixed cubic inequality. Here is an exact certificate for $F>0$ when $0\le x\le y\le z$, $0<H\le12$. Put $s=x+y$. Use the intervals

$$
 \max(0,2s-12)\le x\le s/2,\qquad y=s-x,\qquad y\le z\le12-s.
$$

Split $s$ at 5 and 6. For $s\le6$ split $z$ at $s$. In each row of the table, subdivide the $s$ interval and the relative position of $x$ into the indicated numbers of equal pieces. Use three parameters in $[0,1]$ interpolating linearly in order, first $s$, then $x$, then $z$. Each coordinate has degree at most one in each parameter, so $F$ has degree at most three in each.

| Range of $s$ | Range of $z$ | Splits in $s,x$ | Zero coefficients | Least positive coefficient |
|---|---|---|---|---|
| 0 to 5 | $y$ to $s$ | 1, 2 | 32 | 16435/2592 |
| 0 to 5 | $s$ to $12-s$ | 1, 3 | 12 | 28117/34992 |
| 5 to 6 | $y$ to $s$ | 1, 2 | 0 | 34679/5832 |
| 5 to 6 | $s$ to $12-s$ | 1, 3 | 0 | 28117/34992 |
| 6 to 8 | $y$ to $12-s$ | 2, 2 | 0 | 2153/324 |

These are tensor Bernstein coefficients of degree three. For values $a,b,c,d$ at $0,1/3,2/3,1$ in one parameter the coefficients are

$$
 a,\quad(-5a+18b-9c+2d)/6,\quad(2a-9b+18c-5d)/6,\quad d.
$$

Apply this transform in each of the three directions. [verify.py](verify.py) checks all 896 rational coefficients. In the first row the zeros have first index zero. In the second they have first and third indices zero. All remaining coefficients are positive. The basis functions $\binom3i p^i(1-p)^{3-i}$ are nonnegative and sum to one. Thus the only possible zeros correspond to $s=0$ in the lower region or $s=z=0$ in the upper region. Both force $H=0$. This contradicts the existence of a heavy vertex and proves the finite upper bound.

**Strictness for the limit.** If $\lambda=12/5$, take bad colorings on $n=M_a$ as $a$ tends to infinity. In units $u=n/12$ we have $a/u\to5$ and $L/u\to2$. If there are no heavy vertices along a subsequence, at least a fraction $1/\binom{17}3$ of triangles are monochromatic. Indeed every 17 vertices contain one by looking at six neighbors of a vertex in one color, then using the two-color triangle bound on those six. Double count over all 17-sets. The triangle witness count in Section 4 would require a fraction tending to one of all triangles to supply a witness, impossible.

Otherwise take a subsequence with heavy vertices and convergent normalized counts from Section 5. The small-degree contradiction in Section 4 still holds eventually, since $L(3a-1-L)-a(a-1)$ divided by $u^2$ tends to 1. The bound on $w$ becomes $w/u\ge15/8-o(1)$, so $H$ has positive limit since even one heavy vertex requires that many other heavy vertices. All normalized degree bounds in (1) change by $o(1)$, and the limiting counts give $F\le0$ again. This proves strictness.

## 7. Effective bounds without knowing the limit

For $m\ge3$ let $a_m$ be the smallest positive $a$ admitting a bad coloring of order $m$. It can be found by finite enumeration. Put $s_m=\sqrt{m\log(6m^2)}$. Then

$$
 \frac{m}{a_m+1}\le\lambda\le\frac{m}{a_m-s_m-2}
$$

whenever the right denominator is positive. The first inequality is Section 3. For the second choose $b=\lceil m/\lambda+s_m+1\rceil$. Draw $m$ independent uniform vertices from a bad coloring on $N=M_a$ for arbitrarily large $a$. Condition on one chosen vertex heavy in some color. Its sampled degree has mean at least $(m-1)(1-(a+1)/N)$. For a fixed pair of distinct sampled vertices needing a common-neighbor test, conditioning on both gives mean at least $(m-2)(1-(2a+1)/N)$ for the common count. Both counts are binomial under the indicated conditioning.

Since $a/N\to1/\lambda$, the means exceed $m-b-1$ and $m-2b-1$ respectively by at least $s_m$ for large $N$. Hoeffding's inequality bounds failure of each applicable test by $(6m^2)^{-2}$. There are fewer than $6m^2$ tests, and the probability of a collision tends to zero for fixed $m$. Some distinct sample thus works for $b$. If $m<2b+2$ this already follows by order. Hence $a_m\le b\le m/\lambda+s_m+2$. Both bounds converge because $a_m$ grows linearly by the finite upper bound. This is a computability statement, with no claim that the enumeration is fast.

## Replay and scope

Run `python3 -IB verify.py` and `python3 -IB independent.py` here. The [second check](independent.py) expands the polynomial in ordinary powers and homogenizes each parameter to degree ten on the five unsplit regions. It checks 6,655 coefficients and directly counts possible leaves in four explicit colorings. The finite inequality certificate is part of the proof. The examples illustrate the general construction. No formal verification or priority claim is intended.
