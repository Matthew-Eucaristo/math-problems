# Why two independent cycles cannot beat a single cycle

**Partial answer to [Geneson, Lu and Worley, Conjecture 8.1](https://arxiv.org/pdf/2612.35538v1#page=29).** In a connected simple graph $G$ of order $n\ge4$, draw uniform vertices independently with replacement. A landmark reports its distance to each vertex and the smaller endpoint distance to each edge. Write $M(G)$ for the expected number of draws until all the vertex and edge codes are distinct.

We prove $M(G)>M(C_n)$ for every noncycle with $|E|-n+1\le2$. The proof covers the following larger classes as well.

* Any graph with a cut vertex.
* A union of any number $r\ge3$ of internally disjoint paths between two poles, with no other vertices or edges.
* A graph with three incident edges that admit very few ties for the first step of a shortest path, as quantified below.
* A graph containing two internally disjoint shortest paths of equal length between two vertices, with all internal vertices of those two paths of degree two, and a third path internally disjoint from both.

The general conjecture remains open here. All four assertions concern the same question. The argument with few ties uses an exact finite check.

## The benchmark

By [Theorem 4.7 and Remark 4.8](https://arxiv.org/pdf/2612.35538v1#page=13), with $k=\lfloor n/2\rfloor$,

$$
M(C_n)=1+\frac{n^2}{k(k+1)}+\mathbf{1}_{2\mid n}\frac{n}{(n-2)(n-1)} .
$$

For even $n$ this is less than 5. For odd $n$ it is $5+1/(k(k+1))$. In particular the maximum for $n\ge4$ is $31/6$, attained at five. We also use the [two-landmark theorem recalled on page 4](https://arxiv.org/pdf/2612.35538v1#page=4). Only paths can be mixed resolved by two vertices.

## A cut vertex makes two samples necessary on each side

Every leaf must be drawn, to separate its neighbor from the joining edge. On a path we must collect both ends, costing at least $3n/2$. For any other graph with a leaf the wait is at least the maximum of 3 and the first draw time of that leaf. Its mean is $n+3/n-1/n^2$, enough at four by direct comparison and above $31/6$ for $n\ge5$.

Now assume no leaves and take a cut vertex $v$. For a component $D$ of $G-v$, every landmark outside $D$ reports distances to objects of $G[D\cup\{v\}]$ just as $v$ does, up to a constant. The subgraph is isometric, and any excursion outside it must return through $v$. This subgraph cannot be a path, since some endpoint other than $v$ would be a leaf of $G$. Thus a resolving set needs at least **two distinct** vertices in $D$, even with $v$ supplied for free. Compare the use of cut vertices in [Ghalavand et al., Theorem 3.1](https://arxiv.org/pdf/2305.19620v1#page=7).

Choose two components. Ignore draws outside them, and allow duplicate visits to count. This only shortens the wait. In the retained binary sequence let $p,1-p$ be the two probabilities. The second arrival times have means $2/p,2/(1-p)$. Their minimum is two, plus one if the first two draws differ. Hence their maximum has mean

$$
2/p+2/(1-p)-2-2p(1-p)\ \ge\ 11/2 .
$$

## A local criterion with few ties

At a vertex $x$ choose three distinct neighbors. For a vertex $z$ let $W(z)$ be the subset of the three that are closer to $z$ than $x$ is. These are the possible first steps of a shortest route from $x$ to $z$ among the chosen edges. The reports on $x$ and the three edges, after subtracting the report at $x$ and changing sign, are zero and the three membership bits. Thus the four binary codes have to be distinct.

**Criterion.** The strict cycle inequality holds if
$$
\sum_z (|W(z)|-1)_+\le2 .
$$
It also holds for $n\ge25$ if at most $n/25$ vertices have $|W(z)|\ge2$. In particular a branching vertex from which all shortest routes have unique first steps suffices.

For the large-order test put $q=\Pr(|W|\le1)\ge24/25$. The graph is a nonpath, so the first three terms of the expected-time tail sum are one. After $t\ge3$ draws, condition on all draws being of the single-or-empty kind, an event of probability $q^t$. Even to distinguish $x$ from the three edges one must have collected all three singleton types. The success probability is maximized by three equally likely types. Indeed, distribute empty outcomes among them, then condition on how often two chosen types occur in total. Equalizing those two masses maximizes the probability of seeing both since $u^j+(1-u)^j$ is minimized at $1/2$ for $j\ge1$. Repeatedly averaging the largest and smallest masses tends to uniformity. Inclusion and exclusion and a geometric sum give

$$
M(G)\ge3+\frac{3(2q/3)^3}{1-2q/3}-\frac{3(q/3)^3}{1-q/3}
\ge\frac{160649}{31875}>5+\frac1{156}\ge M(C_n).
$$

The second inequality follows termwise before summing. This covers the first test for $n\ge50$.

For $4\le n<50$ in the first test, there is a blank at $x$ and at least one instance of each singleton at the neighbors. Keep one blank. Replacing any additional blanks by singleton outcomes can only shorten the time to distinguish the four objects, as blanks separate no pair. Write the three singleton counts as positive integers $a,b,c$. Label their bits 1, 2, 4. Up to permutation, the possible lists of remaining nonsingletons and the minima over all triples are as follows.

| Extra masks | Profiles checked | Smallest local mean minus cycle mean |
| --- | ---: | ---: |
| none | 17,296 | 1471/2400 |
| 3 | 16,215 | 402065/803068 |
| 7 | 16,215 | 181/1260 |
| 3, 3 | 15,180 | 727/2520 |
| 3, 5 | 15,180 | 197/2520 |

Here is the full finite calculation. For each of six pairs of objects form the set $H_i$ of vertices distinguishing that pair, by comparing the two bits. For each list and positive triple with $n=1+a+b+c+\text{list length}$ in range, evaluate

$$
\sum_{\emptyset\ne I\subseteq[6]}(-1)^{|I|+1}\frac{n}{|\bigcup_{i\in I}H_i|}.
$$

This is the expected time to hit all six tests, by summing the union probability of missed tests over time. Each denominator is positive. The verifier combines equal masks of tests and uses integer multiples of a common denominator. It also runs a different recursion on unresolved classes at all orders through 12 and each reported minimum.

## Two equal shortest arms

Let $x,y$ be the poles. Two shortest arms of length $a\ge2$ have degree-two interiors $A,B$ of size $a-1$ each. A third internally disjoint path exists. Call every vertex outside the two interiors external, including the poles. Put $s=(a-1)/n$.

To separate the two arm edges at $x$, some vertex of $A\cup B$ must be sampled. Indeed an external vertex sees the two arms symmetrically. If only $A$ has been hit, no vertex in $A$ can distinguish $x$ from its incident edge into $B$. An external vertex $z$ can do so exactly when $d(x,z)=a+d(y,z)$, since a shortest path starting along that edge has to traverse the whole arm. Denote this external set by $D$, and its counterpart at $y$ by $E$. They are disjoint. When just one short interior has been hit, we therefore need hits in **both** $D$ and $E$. When both short interiors have been hit, we still need an external hit to distinguish $x$ from the first edge of the third path. A shortest path from $x$ to a short interior must start along that short arm.

Write $u=|D|/n$, $v=|E|/n$. Along the third path the difference of distances to the poles goes from $-a$ to $a$ in steps of absolute size at most two. Between the last visit to $-a$ before the first visit to $a$ and that first visit to $a$ there are at least $a-1$ vertices strictly between the extremes. These external vertices are in neither set. Hence $u+v\le1-3s$.

Embed the draws in a rate-one Poisson process. The expected stopping time is unchanged since the interarrival times are independent of the labels and have mean one. Hits in disjoint classes now form independent processes. At time $t$ the following disjoint events force failure.

| Event | Probability |
| --- | --- |
| Neither short interior hit | $e^{-2st}$ |
| Exactly one hit and at least one of $D,E$ missed | $2e^{-st}(1-e^{-st})(e^{-ut}+e^{-vt}-e^{-(u+v)t})$ |
| Both hit and no external hit | $(1-e^{-st})^2e^{-(1-2s)t}$ |

For fixed $u+v$ the middle probability is minimized by equality, by convexity. Increasing both rates then only decreases it. Use $u=v=d=(1-3s)/2$ and integrate the three rows to obtain

$$
\begin{aligned}
M(G)&\ge\frac1{2s}
+2\left(\frac2{s+d}-\frac1{s+2d}-\frac2{2s+d}+\frac1{2s+2d}\right)
+\frac1{1-2s}-\frac2{1-s}+1\\
&=\frac{31}6+\frac{(5s-1)^2(3-7s-2s^2)}{6s(1-s^2)(1-2s)}
\ \ge\ \frac{31}6 .
\end{aligned}
$$

The last sign uses $0<s\le1/3$. Equality with the cycle would require $n=5$ and $s=1/5$.

At $n=5$ and $a=2$ the third path has at most one internal vertex and cannot be a single edge. It has length two and also has degree-two interior (the other two interiors have degree two). The graph is $K_{2,3}$. With three draws, one from $A$, one from $B$, and one from the third interior, neither pole has been drawn. Both poles have the same distances to all three draws. This positive-probability obstruction is absent from all three rows, giving strictness.

## Consequences

For a union of $r\ge3$ parallel paths the tied-shortest case is done. If the shortest arm is unique, choose its edge and the edges of any two other arms at $x$. On another arm of length $b$, at distance $j$ along it from $x$, the two routes have lengths $j$ and $a+b-j$, with $a$ the shortest length. There is at most one tie on each of the two selected other arms. The other vertices have at most one chosen first step. The local criterion applies.

A connected noncycle without a cut vertex has minimum degree at least two. For $|E|-n+1\le2$ its degree excess over two sums to at most two. The only possibilities are one degree-four vertex or two degree-three vertices. Following each edge through degree-two vertices, a return to the same branching vertex would create a cut vertex. This excludes the first possibility and leaves three paths between the two degree-three vertices in the second. These are the theta graphs. Compare [Sedlar and Škrekovski](https://arxiv.org/pdf/2012.08590v1#page=3) on the minimum cardinality of mixed resolving sets. The argument above compares the mean wait under sampling with replacement.

## Checks and limit of the result

Run `python3 -I -B verify.py`. The small local table is part of the proof. Additional checks use exact distance partitions for 60 small graphs with three or four arms. The graph with lengths 4, 4, 6 illustrates the need for the argument at both poles. The local four-object mean at one pole is 4927/990, below the cycle value 211/42. The full mean is 113/18. This example only rules out that one-pole test as a sufficient comparison in general.
