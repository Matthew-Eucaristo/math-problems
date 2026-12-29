# Count parking lists with any prescribed distances

**Q365.** [Clifton, Harris and Khaqan, Question 5.3](https://arxiv.org/pdf/2611.29890v1#page=27) asks for counts or bounds for a prescribed multiset $Y$ of positive displacements. The following gives exact counting procedures for **both** rules. For a full street each is polynomial in the street length for fixed $d=|Y|$. We also settle the comparison just after the question for every pair of distances. For every fixed nonempty multiset B eventually wins. The sign for arbitrary growing multisets of size at least three remains open here.

There are $n$ cars and $m\ge n$ linearly ordered spots. Cars arrive in order. On collision M (Monopoly) sends the newcomer to the first free spot. B (backgammon) gives the newcomer its preference and sends the previous occupant to that first free spot. Each displacement is the absolute difference between a car's original preference and its eventual spot. Zeros are dropped.

For instance, at $n=m=8$ and $Y=\{1,2,3\}$ the counts are **308,234 for M** and **384,148 for B**. Run `python3 -IB verify.py 8 8 1 2 3`.

## Choose destinations, then count histories

Choose the set $S$ of $n$ occupied spots and let $h$ be the length of its consecutive prefix starting at 1. On a full street there is just one choice and $h=n$. All preferences lie in $S$, since occupied spots never become empty. Every car ending away from its preference must end at or before $h$, since the first permanent vacancy blocks all fallback moves past it.

Choose $d$ distinct destinations $1\le j_1<\cdots<j_d\le h$. Assign an origin $p_i\in S$ to each so that the multiset of $|j_i-p_i|$ is $Y$. An origin is the preference of the car ending at that destination. Equal distances carry no labels. All other occupied spots hold cars that wanted them. Sum the weights below over the choices. If $d\ge n$ both counts vanish, since at least one car gets its preference.

## M has a product weight

If some $j_i$ occurs among $p_1,\ldots,p_{i-1}$, use weight zero. Otherwise put
$$
 A_i=\{1,\ldots,j_i\}\cup\{p_1,\ldots,p_i\}.
$$
The weight is
$$
 \frac{n!}{\prod_{i=1}^d |A_i|}.
$$

Indeed, in M a car never moves after parking. Each permutation of $S$ specifies the order of arrivals at the final spots and thus a unique preference list for this assignment. To send a car from $p_i$ to $j_i$, every spot below $j_i$ and also $p_i$ must already be occupied. These constraints force the displaced destinations to fill in increasing order. This explains the zero case. Otherwise the conditions are equivalent to $j_i$ being last in $A_i$ for every $i$. The $A_i$ are nested, and $j_i$ is new at step $i$. In a uniform permutation the probability of each successive condition is $1/|A_i|$. To see this, impose the largest set's condition first. The relative order on the smaller sets remains uniform.

For $d=1$, $m=n$ and distance $x$, this gives
$$
 N_M(\{x\})=n!(H_n-H_x+H_{n-x+1}-1).
$$
The factor $n!$ is present at the [end of the authors' proof, p. 23](https://arxiv.org/pdf/2611.29890v1#page=23), though absent from the [displayed Theorem 1.14 on p. 22](https://arxiv.org/pdf/2611.29890v1#page=22). The two directions have weights $n!/(x+j)$ and $n!/(j+1)$ for $1\le j\le n-x$. For $n=2,x=1$ both lists $11$ and $22$ contribute.

## B needs only a few marked spots

Under B the last car to request a spot stays there. Thus the $j_i$ are exactly the occupied spots **never requested**. Use weight zero if any $p_i$ is among them. Every origin $p$ occurring $b$ times must be requested $1+b$ times, and every remaining spot of $S$ outside the destinations and these origins is requested once.

Mark the destinations and the repeated origins. There are at most $2d$ marks. All intervening gaps of $S$ contain only singly requested spots. We can work in the order on $S$, ignoring permanent vacancies. Indeed, the $d$ occupied but unrequested spots must be the earliest $d$ unrequested spots on the entire street. Once such a spot is filled it stays occupied, and an earlier such vacancy cannot be skipped. Exactly these $d$ are the chosen $j_i$ since $j_d\le h$ when $d>0$.

Track cars by their original preference. The state records

* the remaining demand of each repeated origin and the current occupant's label, or vacancy, at every mark,
* in each gap, the number of vacant spots and the ordered list of labels at occupied spots that have **yet** to receive their single request.

A singly requested spot already requested is final. It may be forgotten. In a gap any occupied spot awaiting a request precedes every vacancy. It was filled by a fallback at the first available spot. The following recursion gives the weight, starting with all spots empty.

1. A gap with $e$ vacancies offers $e$ choices of a direct singleton request, all with the same successor state. Decrease $e$ by one.
2. Each entry in a gap's waiting list offers one choice. Remove the entry and forward its label to the first vacancy. This spot has now received its unique request.
3. Each repeated origin with positive remaining demand offers **one** choice of next preference. Decrease that demand, install its own label there and forward the previous label if occupied.

To forward a label, scan gaps and marks from the start. In a gap, decrease the vacancy count and append the label to the waiting list. At a mark, fill the vacancy. If it is a never-requested destination, reject a label different from its prescribed origin. When no requests remain, a surviving history contributes one.

This counts every word once. In particular, the branch multiplicity for a repeated origin is one regardless of the remaining number of identical requests. The waiting labels arise from repeats and there are at most $d$ in transit. Apart from the at most $2d+1$ counters of vacant singletons, the state space for a fixed assignment is bounded by a function of $d$ alone. Memoization thus costs at most $O_d(n^{2d+1})$ integer operations per assignment. On a full street, at most $\binom nd$ choices of targets and $2^d d!$ assignments per choice suffice. These bounds allow dependence on $d$ and do not assert a polynomial bound when $d$ grows.

## Every fixed nonempty multiset eventually favors B

Keep $m=n$ and a fixed nonempty list of positive distances $x_1,\ldots,x_d$. Set $X=\max_i x_i$ and $J=\prod_x m_x!$, where $m_x$ is the multiplicity of distance $x$. As $n$ increases,
$$
 \frac{N_M(Y)}{n!}\sim\frac{(2\log n)^d}{J},
 \qquad
 \frac{N_B(Y)}{n!}=\Theta_Y(n^d).
$$
In particular the inequality in the paper for single distances extends to **every fixed multiset for sufficiently long streets**. The pair result below allows the distances to grow with the street.

For M temporarily label the distances. The singleton sums in the product weight give the upper bound
$$
 \frac{J N_M(Y)}{n!}\le
 \prod_i (H_n-H_{x_i}+H_{n-x_i+1}-1)
 =(2\log n)^d+O_Y((\log n)^{d-1}).
$$
For the other direction, choose labelled destinations in $[X+1,n-X]$ separated from each other by more than $2X$. Either sign works for each distance. The normalized weight is at least the product of $1/(j+1)$ over the destinations, since all earlier origins are below the current destination. Without the separation condition the sum of these products is $(\log n+O_Y(1))^d$. For $d\ge2$ the cost of discarding close pairs is $O_Y((\log n)^{d-2})$. Indeed the double sum of $1/((j+1)(i+1))$ for $|j-i|\le2X$ is bounded independently of $n$, by comparison with a constant times $\sum_j 1/j^2$. This proves the equivalent after accounting for the $2^d$ signs and dividing by $J$.

For B, every assignment above with the origins disjoint from the destinations really occurs. If it has $k$ distinct repeated origins, it contributes at least
$$
 n!\frac{k!}{(d+k)!}\ \ge\ n!\frac{d!}{(2d)!}
$$
lists. Choose the $d+k$ times reserved for these repeated origins and order the remaining singleton requests arbitrarily. Use the first $k$ reserved times for the first occurrences, in any order. All requests up to that point are direct. Each of the $d$ remaining reserved times creates a displaced car. Its subsequent path through any singleton spots and its ultimate destination are independent of its preference label. In fact all repeated origins are already occupied by cars preferring them. A repeat creates a fresh displacement from its own spot, and a singleton request can only forward an existing displacement or park directly. Track the $d$ displaced cars by creation time. They finish at the $d$ different destinations, so the required label at each destination specifies a unique choice at the corresponding repeat time. Multiplying $\binom n{d+k}(n-d-k)!k!$ gives the bound.

There are at most $(2n)^d/J$ assignments, each contributing at most $n!$ words since its preference multiplicities are fixed. For a matching lower order, take the same separated destinations and signs used for M. They give $\Theta_Y(n^d)$ assignments, all admissible for B. The per-assignment lower bound completes the proof.

## All pairs on a full street

For $1\le y\le x<n=m$ the only cases with $N_M(\{x,y\})>N_B(\{x,y\})$ are

| $n$ | $(x,y)$ | M | B |
|---:|---|---:|---:|
| 3 | (1,1) | 2 | 1 |
| 3 | (2,1) | 4 | 2 |
| 4 | (1,1) | 24 | 20 |
| 4 | (2,1) | 35 | 24 |
| 4 | (3,1) | 23 | 20 |
| 4 | (3,2) | 12 | 8 |
| 5 | (2,1) | 323 | 320 |
| 5 | (4,3) | 50 | 40 |
| 6 | (5,4) | 264 | 240 |

Both counts vanish when $x=y=n-1$. The only positive tie occurs at $n=7,(x,y)=(6,5)$ with 1,680 lists under each rule. In every other case B has strictly more.

### Proof of completeness

Write $a=n-x$, $b=n-y$, so $1\le a\le b<n$. Normalize the counts by $n!$ and call them $U,V$ for M and B. [Theorem 1.16 of the paper](https://arxiv.org/pdf/2611.29890v1#page=7), rearranged, gives
$$
 V=\begin{cases}
 (3ab-8a-4b+4\min(n,a+b))/6 & a<b,\\
 (3a^2-11a+4\min(n,2a))/12 & a=b.
 \end{cases}
$$
Put $S_n(a)=\sum_{i=0}^{a-1}(1/(n-i)+1/(i+2))$. The product weight gives
$$
 U\le\frac{S_n(a)S_n(b)-1/4}{1+\mathbf{1}_{a=b}}.
$$
Indeed, using only each individual constraint upper-bounds the joint weight, since the union defining $A_i$ can only enlarge its denominator. The two independent singleton sums include the impossible assignment of both destinations to spot 1, with weight $1/4$. Equal distances would count each admissible assignment twice.

For $b\ge12$, we have $S_n(a)\le a$ and
$$
 S_n(b)\le 2(H_{b+1}-1)<b/2-4/3 .
$$
The strict bound holds at 12 and the left side of that comparison increases by $2/(b+2)<1/2$. For $a<b$ this gives $U<a(3b-8)/6\le V$. For $a=b$ it gives $U<b^2/4-2b/3<(3b^2-7b)/12\le V$.

For $2\le b\le11$ and fixed $a,b$, the upper bound decreases with $n$ and $V$ never decreases. Checking the 65 pairs at $n=13$ with rational arithmetic gives strict inequality. For $b=1$ both distances are $n-1$ and the two opposite required moves are incompatible. This leaves just $2\le n\le12$. The product weight and the displayed $V$ give the table and ties by an exact finite check.

## Reproduce

Run `python3 -IB verify.py`. It verifies the comparison using rational numbers and compares both algorithms against direct forward simulation, including zero counts, for every size through six spots. The optional command `python3 -IB verify.py --pairs` checks the two-distance formula for B independently on all 286 cases through twelve. The code accepts `cars spots` followed by any list of positive distances.
