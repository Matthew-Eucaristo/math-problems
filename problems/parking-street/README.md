# What changes when there are extra parking spots?

**Q367.** [Clifton, Harris and Khaqan, Question 5.5, p. 28](https://arxiv.org/pdf/2611.29890v1#page=28) ask how two parking schemes change on a longer street. We answer the outcome-counting part for all $1\le n<m$. We also give the distributions of the numbers of displaced cars. [Q365](https://matthew-eucaristo.github.io/math-problems/explore/q365.html) and [Q366](https://matthew-eucaristo.github.io/math-problems/explore/q366.html) treat their distances and agreement.

Cars $1,\ldots,n$ arrive in order. Each prefers a spot in $[m]$. Every car takes its preference if vacant. In a collision under rule M (Monopoly), the newcomer takes the first vacant spot. Under rule B (backgammon), the newcomer gets its preference and the previous occupant moves to the first vacant spot. Both rules park all cars for all $m^n$ lists.

## An empty spot is a boundary

Read the car labels in increasing order of their occupied spots, getting a permutation $\pi$. Let $h$ be the number of occupied spots before the first vacancy, or $n$ for a full street. Put $P=(\pi_1,\dots,\pi_h)$.

No car can ever prefer a spot that ends empty. Occupied spots stay occupied. A car sent to the first vacancy must finish that move at or before $h$, since the permanent vacancy at $h+1$ is always available.

Equivalently, compress the occupied spots to $1,\ldots,n$ and prohibit fallback destinations beyond $h$. The count for either rule depends only on $n$ and $P$. For example, with three cars on five spots, the outcomes $2,1,-,3,-$ and $2,1,-,-,3$ both give $h=2$, $P=(2,1)$. Under M each has two preimages. Under B each has four.

## Count the preference lists for any given outcome

**Rule M.** Multiply $\pi_i$ over $1\le i\le h$ that are records from the left, including the first if present. An empty product is one. Indeed, a car can choose another preference only if its final spot is the first vacancy when it arrives. This is exactly the record condition in the initial segment. It can then choose its own spot or any of the $\pi_i-1$ occupied ones. This is the extra-space version of [Theorem 1.3](https://arxiv.org/pdf/2611.29890v1#page=4).

**Rule B.** Write $F(n,P)$ for the count and $F(n,())=1$. For $1\le j\le h$ let $P_j$ be the first $j-1$ entries of $P$, replacing $n$ by $P[j]$ if $n$ is in those entries. Then
$$
 F(n,P)=\sum_{j=1}^h F(n-1,P_j)
 +\mathbf{1}_{n\notin P} F(n-1,P).
$$
As usual the last term is omitted altogether if its indicator is zero.

To see why, car $n$ must prefer its final spot $i$. Exactly one occupied spot was vacant just before the last arrival. If that spot is $j\le h$, remove the last car and reopen $j$. When $j=i$ the arrival was direct. Otherwise the final occupant at $j$ must have been at $i$, and we move it back there. The new initial segment is exactly $P_j$. If the reopened spot is beyond $h$, it can only be $i$ itself for a direct arrival outside the segment. This gives the last term. Each predecessor extends uniquely, and the cases are disjoint. This proves the claimed independence of the later occupants by induction. The same recurrence applies on a full street.

For the example above $F(3,(2,1))=1+F(2,(2))+F(2,(2,1))=1+1+2=4$.

## Extremes for $m>n\ge2$

| Rule | Minimum | When attained | Maximum | When attained |
|---|---:|---|---:|---|
| M | 1 | $h=0$, or $h=1$ with $\pi_1=1$ | $n!$ | $h=n$ with $2,\ldots,n$ in increasing order, or $h=n-1$ with $\pi=2,\ldots,n,1$ |
| B | 1 | $h=0$, or $h=1$ with $\pi_1=n$ | $C_n$ | $h=n$ with a full-street maximizer, or $h=n-1$ with $\pi$ increasing |

Here $C_n=\binom{2n}n/(n+1)$. [Theorem 1.6](https://arxiv.org/pdf/2611.29890v1#page=5) gives the full-street B maximizers. They are the identity, and the permutations formed from it by moving $n$ one or two places to the left when possible.

For M the product must include $2,\ldots,n$ for equality at the top. Car 1 can occupy any of the $m$ spots. Put cars $2,\ldots,n$ into the earliest remaining spots in that order. For B the minimum follows from $F(n,(a))=n-a+1$ and the $h$ positive terms for $h\ge2$. For the maximum, compressing identifies a subset of full-street solutions. If $\pi_n\ne n$, there is a full-street history with a last bump to position $n$, by reopening it and taking all preceding arrivals direct. Thus every $h<n$ loses a history. If $\pi_n=n$, one can do the same with position $n-1$, excluding $h<n-1$. Conversely a fallback to position $n$ on a full street could only happen at the last arrival, which is impossible if the last car ends at $n$. Hence $h=n-1$ loses nothing in this last case.

For either rule the number of minimizing outcomes is
$$
 \binom{m-1}n n!+\binom{m-2}{n-1}(n-1)! .
$$
The number maximizing M is $m$, and for B it is $\min(n,3)+m-n$. At $n=1$ all $m$ outcomes have count one for both rules.

## Numbers of displaced cars

Let $q$ mark a car ending away from its preference. For M, the enumerator is
$$
 \prod_{t=0}^{n-1}\bigl(m-t+tq\bigr)
$$
by the $t$ already occupied choices after $t$ arrivals. For B, only the last car requesting each distinct spot ends there. Its enumerator is
$$
 \sum_{r=1}^n (m)_r S(n,r) q^{n-r},
$$
where $(m)_r$ is the falling factorial and $S(n,r)$ counts set partitions into $r$ nonempty classes. Partition the cars by preference and assign distinct spots to the classes. This extends the observations in [Section 4](https://arxiv.org/pdf/2611.29890v1#page=21).

## Replay

Run `python3 -IB verify.py`. It parks the cars forward, checks every outcome against the two inverse formulas, and verifies both extrema, their multiplicities and both displacement polynomials. All $1\le n\le m\le7$ with $n\le6$ are included, together with all full streets of length seven.
