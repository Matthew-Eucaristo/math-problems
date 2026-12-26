# The cost of a path depends on where its branches sit

[Nantel, Utku and Meger, §4, p.4](https://arxiv.org/pdf/2612.39905v1#page=4) seek bounds that exploit graph structure. [Nantel and Meger, discussion of Table 6, p.6](https://arxiv.org/pdf/2612.39958v1#page=6) ask what density, clustering and eccentricity miss. On trees we give an exact statistic and a family in which even the full degree sequence misses a linearly growing gap. This is a deterministic explanation on a graph family. It does not attribute the residual errors in their simulations.

## Weighted eccentricity

The source $s$ burns at tick zero. A remaining vertex of degree $d$ with $b$ burning neighbors catches on a tick if $b/d\ge 1-f$, else its dryness rises by $b\rho$. All tests are simultaneous. Assume $0<\rho\le1$, and every initial nonsource dryness is strictly less than one. Otherwise the literal rule allows spontaneous ignition. For each vertex of positive degree define

$$
w(v)=1+\max\left(0,\left\lceil\frac{1-f(v)-1/\deg(v)}{\rho}\right\rceil\right).
$$

On a tree rooted at $s$ the ignition date of $x$ is the sum of $w$ along the path from $s$ to $x$, **omitting the source**. Before the parent burns there can be no burning child, because every new ignition requires a burning neighbor and the burned set stays connected. After the parent burns it remains the only burning neighbor until the vertex catches. The formula counts the failed tests and the final success. The maximum path sum therefore gives the completion time. On a general connected graph the maximum over targets of the minimum such path sum is still an upper bound, as earlier drying and additional neighbors only accelerate ignition. A singleton has completion time zero.

To compute all possible root answers in linear arithmetic time when all drynesses are below one, send on each directed tree edge the message

$$
M(v,u)=w(v)+\max(\{0\}\cup\{M(z,v):z\sim v,\ z\ne u\}).
$$

It measures the longest path cost entering $v$ from $u$. Calculate messages toward a temporary root in postorder, then away from it in preorder. Store the two largest incoming messages including repeats, padding with zero. Excluding any one edge then costs constant time. Each source's answer is its largest incoming message or zero.

## A sharp envelope on trees

Write $B=1+\lceil1/(2\rho)\rceil$. An internal path vertex of degree $d\ge2$ costs at most $B+(d-2)(B-1)$, since $1-1/d\le(d-1)/2$. For a farthest leaf at distance $L$, every excess neighbor of an internal vertex uses a different off-path vertex. The terminal leaf costs one, giving

$$
(L-1)B + (n-L-1)(B-1)+1\le(n-2)B+1.
$$

The maximum is attained by the path with all nonsources initially at zero and an endpoint source. This covers all trees with $n\ge2$.

## Same degree sequence, different dates

Fix $m\ge1$. Build two arms from the root, each with $2m$ internal vertices and one terminal leaf. Attach $2m$ extra leaves, at most one per internal vertex. In tree A put them all on the left arm. In B put $m$ on each. Only the root has positive initial dryness. Both graphs have $6m+3$ vertices, the same degree sequence, zero triangle clustering, density $2/(6m+3)$, and source eccentricity $2m+1$.

At $\rho=1/20$, degrees two and three cost 11 and 15. No added leaf burns later than its arm's tip. The completion dates are $30m+1$ and $26m+1$. This gap comes from the concentration of large delays on one branch.

## Verification

Run `python3 -I verify.py` to compare the two-pass method against exact synchronous updates for every root on all labeled trees through six vertices, and check the two-arm examples. Run `lean Trees.lean` for the arithmetic envelope and the gap. The path and message arguments are proved in prose.
