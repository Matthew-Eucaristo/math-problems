# Fixed alternating digits and a finite test for rational targets

**Partial result for Q219.** The [third question in Section 5, p. 20](https://arxiv.org/pdf/2612.39172v1#page=20) of Skarka and Turek asks about sums and products when one parity of digits is fixed at an integer $r>1$. We take infinite simple continued fractions with unrestricted integer parts. Write O when every odd partial quotient is $r$, and E when every positive even partial quotient is $r$.

**Rational targets.** For either operation and any choice of parities, we give a terminating decision procedure. Whenever a representation exists there is one by eventually periodic expansions in the same real quadratic field. The procedure returns a pair of such expansions. The graph size can grow quickly with the input integers.

**Real targets.** The following table gives counterexamples to universality, including the possibility of two negative factors. The mixed column uses the [earlier argument, Section 7](../mixed-continued-fractions/README.md).

| Target that cannot be represented | O and O | O and E | E and E |
|---|---|---|---|
| Sum | 0 | 0 | $r/(r+1)$ |
| Positive product | $1/(r+1)^2$ | $1/r$ | Some rational in $(0,1)$ for each $r\ge3$ |

For E times E at $r=2$, we can represent all positive reduced rationals whose numerator is **not divisible by eight**, a dense family. We have no universality result or counterexample for this last case. In particular the condition on the numerator is sufficient only. The full attainable sets for real targets remain open here.

### A change of one digit

Take $v=[0;11,2,11,2,\ldots]$. Since $1/v=11+1/(2+v)$,
$$
(2+v)v=2/11.
$$
Both factors have every even digit equal to 2. With that digit fixed at 3, the *same target* fails even with signed integer parts. To check both cases run the [solver](solve.py) with Python 3.10 or newer.

```sh
python3 -I -B solve.py 2 EE product 2/11
python3 -I -B solve.py 3 EE product 2/11
python3 -I -B solve.py 2 OE sum 0
python3 -I -B solve.py 2 EE product -- -1/2
```

## 1. A graph for signed rational targets

### Two streams of letters

For a positive number, $L(z)=z/(1+z)$ takes values below 1 and $R(z)=z+1$ takes values above 1. The code of a positive irrational is
$$
R^{a_0}L^{a_1}R^{a_2}L^{a_3}\cdots
$$
where $[a_0;a_1,a_2,\ldots]$ is its simple continued fraction. A prefix acts by composition with its first map outermost. Both letters must recur infinitely. This excludes the eventually constant words representing rational endpoints. See [Dong, Dupont, O'Dorney and Waitkus, equation (15)](https://arxiv.org/pdf/2409.15480v1#page=8). Their [Section 4.2](https://arxiv.org/pdf/2409.15480v1#page=9) discusses Raney's finite transducers for rational linear fractional transformations. Our argument works directly with a signed equation in two streams.

Let $L^+$ mean a nonempty run and $R^*$ a possibly empty one. Put
$$
U=(L^r R^+)^\infty,\qquad V=(L^+ R^r)^\infty.
$$
For a signed number we encode its *absolute value* and keep its sign separately.

| Type of the signed number | Positive | Negative |
|---|---|---|
| O | $R^*U$ | $R^*L R^{r-1} V$ |
| E | $R^*V$ | $R^*L R^* U$ |

To verify the last column, negate the integer part and complement the fractional part. A first digit $n\ge2$ changes to $1,n-1$ and a first pair $1,m$ changes to $m+1$. Thus for E a first digit 1 gives $L^{r+1}$ followed by a free R run, exactly the case of the empty middle $R^*$.

### Turn the target into four integers

For a reduced target $p/q$ with $q>0$ try the four sign pairs $i,j=\pm1$. Use positive variables $x,y$. The desired equation is
$$
a x y + b x + c y + d=0.
$$
For a sum use $(0,qi,qj,-p)$. For a product use $(qij,0,0,-p)$. Reject a zero product immediately. In every remaining case $\Delta=ad-bc\ne0$.

Arrange the coefficients in the matrix with rows $(a,b)$ and $(c,d)$. Keep only matrices having both a strictly positive and a strictly negative entry. This is necessary for positive $x,y$ and sufficient before imposing any digit constraints. Each of the four terms can dominate by independently making the variables sufficiently large or small. Continuity gives a zero between points of opposite signs.

To read an $x$ letter, substitute $x=L(t)$ or $x=R(t)$ and clear the positive denominator. For L replace the top row by the row sum. For R replace the bottom row. For a $y$ letter use the same rule on columns. Each step preserves $\Delta$.

### Why only finitely many matrices occur

Take $H$ to be the largest absolute value among the initial entries and $\Delta$. Select which stream to read as follows, always branching over *all* legal letters on that stream.

1. If $ac\le0$ and $bd\le0$, read $x$.
2. Otherwise if $ab\le0$ and $cd\le0$, read $y$.
3. Otherwise read $x$.

The first two cases add numbers of opposite weak signs and cannot increase the maximum absolute entry. In the third case some row and some column each have two entries of the same strict sign. They share an entry, so three entries have that sign. The fourth has the opposite sign. Up to swaps and a global sign the matrix has rows $(a,b),(c,-e)$ with $a,b,c,e\ge1$. The sum in the first column is $a+c\le ae+bc=|\Delta|$. The other column adds opposite signs. Thus the box $[-H,H]^4$ suffices.

The state is a matrix and a position in each of the two run descriptions. Fixed runs use counters up to $r$. Free runs permit repetition. The number of states is at most $(2H+1)^4$ times the two finite position counts. No digit cutoff is needed.

### Why the graph decides the question

In the reachable graph seek a strongly connected component with all four labels $xL,xR,yL,yR$ on internal edges. A strongly connected component is a set of states mutually reachable by directed paths, maximal with this property.

Given an actual solution, the selected letters keep giving mixed signs. Neither side can be ignored forever. If only $x$ were read from some point, both components of the column vector formed by applying the accumulated transpose to a column $(u,v)$ of that point's matrix would eventually have the sign of $ux+v$ for the remaining irrational $x$. Indeed the two prefix endpoints converge to $x$, and neither linear form can vanish there since the columns are nonzero and integral. For both columns the two entries would then have matching strict signs within the column. If the columns have equal signs the matrix is discarded. If they differ, the rule forces a $y$ move. The argument with rows forces an $x$ move if only $y$ were being read. Thus both streams advance forever. Their recurrent labels all occur in the component eventually occupied.

Conversely, take a path into such a component, then repeat a closed walk visiting one edge of each label. A walk exists by strong connectivity. Each variable sees an eventually periodic code with both letters recurring. For every finite prefix there is a positive solution of the current equation by mixed signs. Undoing the substitutions puts some solution of the original equation in the two prefix intervals. Both intervals shrink to their coded irrationals, so the limit satisfies the equation. This also explains why the test requires all four labels. A path that only repeats one letter could end at a rational point.

Each periodic tail is fixed by a nontrivial integer fractional linear map and hence is quadratic irrational. The equation expresses either variable as a rational fractional linear function of the other, with no pole at an irrational point. The fields therefore agree. The solver's `prefix` and `period` give the finite path and repeated walk projected onto each variable. Its state count concerns the sign cases visited before returning.

## 2. Gaps for sums

Write $C$ and $B$ for the O and E fractional parts. They satisfy
$$
C=\{1/(r+b):b\in B\},\qquad
B=\{1/(n+c):n\ge1,\ c\in C\}.
$$
We have $1/(r+1)<c<1/r$ and $b<(r+1)/(r+2)$. Thus two O fractional parts cannot add to an integer. Also any O number has absolute value greater than $1/(r+1)$, giving the O product gap.

Put $t=r/(r+1)$. Two E fractional parts cannot sum to $1+t$ since even $2(r+1)/(r+2)<1+t$. To sum to $t$, both first digits must be at least 2. A first digit 1 already gives more than $t$. Two 2s give more than $2/(2+1/r)>t$, and two digits at least 3 give less than $2/3$. This leaves a 2 paired with $m\ge3$.

- For $r\ge5$ the sum is less than $1/2+1/3\le t$. For $r=4$ it is below $5/11+5/16<4/5$.
- For $r=3$, $b<4/5$ gives $c>5/19$. The sum is below $19/43+19/62<3/4$.
- For $r=2$ and $m=3$ the sum exceeds $2/5+2/7>2/3$. For $m\ge4$ it is below $3/7+3/13<2/3$.

This excludes the entire translate class $t+\mathbb Z$.

## 3. Two E factors miss a positive rational for every $r\ge3$

We first give a sufficient criterion for $p/q$ to be missing. Assume $1<p<q$, $\gcd(p,q)=1$, $pq<r$ and $p$ does not divide $r$. Require that for $j=1,r+1$ the least **positive** residue of $-pj$ modulo $q$ divides neither $p$ nor $q$.

### Positive factors

At least one factor lies in $(0,1)$, so write the product as $(i+b)/(m+c)$ with $b\in B,c\in C$. Then
$$
q b=D+p c,\qquad D=pm-qi\in\mathbb Z.
$$
Since $p<r$, $D\ge0$. If $D=0$, write $b=1/(n+c')$ and $c=1/(r+b')$. Taking reciprocals gives $q b'=pn-qr+p c'$. This new integer $pn-qr$ is nonzero by coprimality and $p\nmid r$. It therefore suffices to exclude positive $D$.

Substitute $b=1/(n+c')$. Since $n<q$, we get the impossible integer gap
$$
0<q-Dn=\frac{q c'}{n+c'}+pn c
 <\frac{q/n+pn}{r}\le\frac{1+pq}{r}\le1.
$$
The penultimate inequality follows by convexity on $[1,q]$.

### Negative factors

One magnitude must be $1-b_0$ with $b_0\in B$. Its reciprocal is $j+b'$ for $b'\in B$ and $j=1$ or $r+1$. Indeed $1/(1-b_0)=1+1/(n-1+c)$ for $b_0=1/(n+c)$, and $n=1$ gives the second choice. Consequently $(i-b)(1-b_0)=p/q$ would imply
$$
q b+p b'=T=qi-pj>0.
$$
By the residue condition $T$ divides neither $p$ nor $q$, also when it exceeds $q$. Write $b=1/(n+c)$ and $b'=1/(m+c')$. Then $Tn>q-1$ since $q c/(n+c)<1$, and similarly $Tm>p-1$. Divisibility excludes equality with $q,p$ respectively, so $Tn\ge q+1$ and $Tm\ge p+1$. It follows that $pn/m>1$ and $qm/n>1$. Thus $1/q<m/n<p$ and
$$
0<qm+pn-Tnm<\frac{qm/n+pn/m}{r}\le\frac{1+pq}{r}\le1.
$$
Again convexity gives the bound. This completes the criterion.

### Finding a pair

For $r>65536$ take $n=\lfloor\sqrt{r-1}\rfloor\ge256$. We can find odd primes $p<q\le n$ both avoiding $r(r+1)(r+2)$ and with $q\nmid p(r+1)+1$. Here avoiding an integer means not dividing it.

To see this, the product of primes at most $n$ exceeds $n^{12}$. Indeed each binomial coefficient in row $n$ divides $\mathrm{lcm}(1,\ldots,n)$, since each prime power contributes at most one to its prime's exponent in the factorial quotient. The largest coefficient is at least $2^n/(n+1)$. The extra prime powers in the least common multiple contribute at most $n^{\sqrt n}$, using only primes at most $\sqrt n$. Hence the prime product is at least $2^{n/2}/(n+1)>n^{12}$, since $\log_2 n\le\sqrt n/2$ for $n\ge256$.

Take the smallest available odd prime $p$, which exists by the product bound. If no larger prime works for $q$, the entire prime product divides
$$
2p\,r(r+1)(r+2)(p(r+1)+1)<n^{12},
$$
using $p\le n$ and $r+2<2n^2$. This is impossible. Now $pq<r$ and $p\nmid r$. The residue $q-p$ is greater than 1 and cannot divide either prime. For $j=r+1$ the forbidden residues $1,p,q$ are excluded respectively by $q$ avoiding $p(r+1)+1$, $r+2$ and $r+1$. The criterion applies.

For $3\le r\le65536$ the finite part of the proof is reproducible in [verify.py](verify.py). Test the criterion for $2\le p<q\le16$, allowing composite $p,q$. Every $r$ passes except the following 17, for which the table gives separate missing products.

| $r$ | Target | $r$ | Target | $r$ | Target |
|---:|---:|---:|---:|---:|---:|
| 3 | 2/11 | 4 | 3/11 | 5 | 2/5 |
| 6 | 4/13 | 7 | 2/5 | 8 | 3/8 |
| 9 | 2/9 | 10 | 3/10 | 11 | 2/7 |
| 12 | 5/9 | 13 | 2/9 | 14 | 3/7 |
| 18 | 7/13 | 22 | 3/11 | 24 | 5/12 |
| 30 | 4/11 | 60 | 8/15 | | |

**Independent check of every exceptional target.** Each row still has $p<r$, $p\nmid r$ and coprime $p,q$. Thus the reduction of $D=0$ above still works. It suffices to rule out both
$$
qb=D+p/(r+z),\quad qb=T-pz,\qquad b,z\in B.
$$
In the first test take the nonzero integers $-p<D<q$. In the second take $0<T<p+q$ with either allowed congruence for $T$. Enclose a B tail whose next free digit is at least $N$ in the open interval $(0,1/(N+1/(r+1)))$. Split by skipping $N$ or fixing the pair $(N,r)$ and restarting at 1. The prefix acts by increasing maps $z\mapsto1/(N+1/(r+z))$.

Discard a node when the two resulting open intervals are disjoint. Otherwise split the wider side, choosing the left side on a tie. Across the table all branches close after 1,274 node tests in total, at most 145 per row. Equality of the open endpoints is safe. The separate signed graph solver agrees on every row.

## 4. A dense family when the even digit is 2

Here set $r=2$. We show how to build positive factors for any reduced $p/q>0$ with $8\nmid p$. It suffices to obtain $q b=p c+D$ with $b\in B,c\in C$ and integral $D$. Indeed solve $pm-qi=D$ and increase $m,i$ together by multiples of $q,p$ to make them positive. Then $(i+b)/(m+c)$ is the required product.

**Odd numerator or twice an odd numerator.** Write $p=sP$ with $s=1$ or $2$ and $P$ odd. Let $v$ repeat the pair $(2Pq/s,2)$ after a zero integer part. Thus $(Pq/s)v=1/(2+v)$. If $P=1$ use $b=v$ and $c=1/(2+v)$. Otherwise put $k=(P-1)/2$ and
$$
c=\frac1{2+1/(k+1/(2+v))},\qquad b=\frac{s(Pc-k)}q .
$$
Then $c\in C$ and
$$
1/b=(q/s)(2P+2)+(Pq/s)v
$$
has positive integer part and fractional part $1/(2+v)\in C$. So $b\in B$ and $D=-sk$ works.

**Four times an odd number.** Write $p=4m$ with $m$ odd, and $N=mq$ odd. First assume $N\ge3$. Take $v=[0;N,2,N,2,\ldots]$, $z=Nv=2/(2+v)$, so $z^2=2N(1-z)$. We claim $z-1/2\in C$. Put
$$
w=1/(z-1/2)-2,\qquad w'=4/(1+z)-2.
$$
Both are positive since $1/2<z<1$. Direct substitution gives
$$
1/w=(N-1)/2+1/(2+w'),\qquad
1/w'=2N+1+1/(2+w).
$$
These equations give periodic B expansions for $w,w'$. Hence $z-1/2=1/(2+w)\in C$.

Now choose
$$
b=1/(q+1/(2+v)),\qquad b'=1/(2N+m+z-1/2),\qquad c=1/(2+b').
$$
We have $b,b'\in B$ and $c\in C$. Since $1-qb=1/(1+q(2+v))=2m/(2/b'+1)$, we obtain $qb=pc+1-2m$ as desired.

The exceptional $N=1$ gives $p/q=4$. Put $v=[0;8,2,8,2,\ldots]$, $c=1/(2+v)=4v$, $u=1/(3+c)$ and $b=1/(9+4v)$. Both $u,b$ belong to B and $(3+b)(1+u)=4$ since $b=c/(4+c)$.

**What remains.** Odd numerators alone give a dense family by taking odd multiples of $1/2^k$. Density does not pass to arbitrary limits of pairs of infinite expansions. For example, a first digit can tend to infinity, leaving a rational endpoint. We have no argument extending the family to all positive targets. The solver tests an individual rational regardless of the numerator.

## Verification scope

- Run `python3 -I -B verify.py` with [solve.py](solve.py) and [examples.json](examples.json) alongside it. It regenerates all 360 reader cases and checks the explicit family in Section 4 on 588 coprime pairs up to 32. It checks the finite part of Section 3 with rational arithmetic. It also tests 276 signed inputs, replaying every returned witness by quadratic arithmetic and checking the digit constraints directly on runs. A separate experiment finds witnesses for all 143 positive reduced targets with numerator and denominator at most 15 for E times E at $r=2$.
- Run `lean -DwarningAsError=true Box.lean` with Lean 4.37.1. The [four declarations](Box.lean) check the coefficient inequalities and determinant identities. They do not formalize the graph search, the finite exclusion table or the full mathematical argument.
- These are proposed results for review. Finite transducers for fractional linear maps are classical. No priority or external acceptance is claimed.
