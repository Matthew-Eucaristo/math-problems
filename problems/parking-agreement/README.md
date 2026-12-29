# When the two parking rules agree

**Q366.** [Clifton, Harris and Khaqan, Question 5.4](https://arxiv.org/pdf/2611.29890v1#page=28) asks which preference lists give the same multiset of positive travel distances under two collision rules, and how many there are.

Cars arrive one at a time. If a preferred spot is taken, rule M sends the newcomer to the first vacancy. Rule B puts the newcomer in the requested spot and sends the old occupant to the first vacancy. A distance is measured from a car's original preference to its final spot. We allow $m\ge n$ spots for $n$ cars.

**Proposed answer.** The multisets agree precisely when **the first request for each spot finds it empty**. This can be checked in one pass. For four cars on four spots it holds for 200 of the 256 lists.

* On $1,3,3,1$, the only first requests are for spots 1 and 3. They find empty spots. Both rules give distances $1,3$, even though they move different cars.
* On $1,1,2$, the first request for 2 arrives after a car was sent there. M gives $1,1$ and B gives $2$. The total alone misses the difference.

## Why just counting cars is enough

Both rules have the same occupied set at every step. Under M the number of displaced cars equals the number of collisions. Under B it equals $n$ minus the number of distinct preferences, since precisely the last car requesting each spot finishes there. These observations appear in [Section 4 of the paper](https://arxiv.org/pdf/2611.29890v1#page=21).

Every repeat request collides. The excess of the M count over the B count is therefore exactly the number of **first** requests that collide. For equality there can be none. Conversely, if all first requests find their spots empty, every collision is a repeat at some $x$ whose B occupant prefers $x$. The same first vacancy $y$ is used in both schemes. The two moved cars both prefer $x$, and no car can request $y$ later, since that would be a first request at an occupied spot. Thus the two contributions $|x-y|$ are final and identical.

## Exact enumeration

Let $D_{t,r}$ count agreeing prefixes of length $t$ with $r$ distinct preferences, on the fixed $m$-spot street. Start at $D_{0,0}=1$. Take absent entries as zero. Then
$$
 D_{t+1,r}=(m-t)D_{t,r-1}+rD_{t,r}.
$$
Indeed, every one of the $m-t$ empty spots is new and safe. Every one of the $r$ repeat choices is safe. The other $t-r$ spots would break agreement permanently. Sum $D_{n,r}$ for the answer. The $r$th summand has exactly $n-r$ positive distances. This takes $O(n^2)$ integer operations and $O(n)$ stored counts.

| $m=n$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Agreeing lists | 1 | 4 | 24 | 200 | 2,130 | 27,636 | 422,926 | 7,458,256 |

One can track both counts even after a disagreement. In a state with $r$ distinct requests after $t$ arrivals, a fresh empty spot adds one distinct request and no displaced car. A repeat leaves $r$ unchanged and adds one displaced car under each rule. A first request at an occupied spot adds one distinct request and one M displacement only. The three multiplicities are $m-t,r,t-r$.

## How often does this happen on a long street?

For independent uniform choices with $m=n$, agreement is exponentially rare. Choose any $t\le n$ and let $C_t$ count collisions by then. Conditional on any agreeing prefix there are $C_t$ occupied but unrequested spots. Their number never decreases during an agreeing continuation. Thus the probability of agreement is at most
$$
 \mathbb E\left[(1-C_t/n)^{n-t}\right]
 \le \mathbb E\left[e^{-C_t(n-t)/n}\right].
$$
The collision indicators are independent, since the probability of a collision at step $i+1$ given **any** past is $i/n$. This gives the upper bound
$$
 \prod_{i=0}^{t-1}\left(1-\frac{i}{n}(1-e^{-(n-t)/n})\right)
 \le \exp\left(-\frac{t(t-1)}{2n}(1-e^{-(n-t)/n})\right).
$$
Taking $t=\lfloor2n/3\rfloor$ gives exponential decay. Conversely the $n!$ permutations of the spots always work, giving probability at least $n!/n^n$.

## Replay

Run `python3 -IB verify.py`. The checker compares the two actual multisets on every list through seven spots and verifies the criterion, the recurrence by displacement count and the joint distribution. Run `python3 -IB verify.py 10 12` to count agreeing lists for ten cars and twelve spots.
