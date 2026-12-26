# Computing every ignition time without visiting every tick

[Approximating Wildfires with Graph Burning, §6, p.6](https://arxiv.org/pdf/2612.39958v1#page=6) asks for an exact deterministic algorithm with complexity analysis. A priority queue suffices on **all finite connected simple graphs**. It also implements the edge-dependent drying rates suggested in [Effects of Density Changes on a Novel Graph Burning Algorithm, §4, p.4](https://arxiv.org/pdf/2612.39905v1#page=4), taking each burning edge's contribution additively. The original model has every edge rate equal. No flow capacities are assumed.

## One vertex, two clocks

Fix the source at time zero. At tick $t+1$ an unburned vertex of degree $d$ with $b$ neighbors burning by time $t$ checks $b/d\ge1-f$. If this fails, dryness $f$ increases by the sum $r$ of rates on its edges to burning neighbors. A successful test makes the vertex burn permanently. All tests use the previous tick's state.

Store the time $t$ of this vertex's last update and its deficit $x=1-f$ then. **If no further neighbor burns**, the first possible ignition date is

$$
t+1+\begin{cases}
0 & dx\le b,\\
\lceil(dx-b)/(dr)\rceil & dx>b,\ r>0,\\
\infty & dx>b,\ r=0.
\end{cases}
$$

The ceiling counts failed tests before the first success. In particular the literal inequality permits a vertex at $f=1$ to catch on tick one even with no burning neighbor. A version requiring contact would suppress this event until $b>0$.

## Queue invariant

Initialize all nonsources with their neighbors at time zero. Put finite dates into a minimum heap with a vertex version number. Ignore obsolete versions on extraction.

1. Take the earliest live date $u$ and collect **all** live vertices due then.
2. Mark the whole batch burning. For each incident edge to a still-unburned vertex, bring its deficit current by $x\gets x-(u-t)r$, put $t\gets u$, then increment $b$ and add the new edge's rate to $r$. Replace its forecast by increasing its version and inserting a new finite date if any.
3. Stop on completion. If the queue is exhausted with vertices outstanding, they never burn. This can occur with zero rates.

Until the first forecast, all unburned vertices have unchanged burning neighbors, so every intervening test fails. At the forecast tick exactly the listed batch succeeds. The rest still fail that tick, using the **old** rates, which explains the factor $u-t$. On another incident edge from the same batch the time difference is zero. Unaffected vertices retain valid forecasts and can postpone updating their deficits. This proves the invariant inductively and proves the stopping criterion.

## Cost and choice of source

Initialization and edge scans are linear. Each vertex burns at most once, each edge can cause at most one forecast replacement, and each heap entry is extracted at most once. There are $O((n+m)\log(2+n))$ arithmetic, comparison and heap operations and $O(n+m)$ stored values. This count is independent of the number of simulation ticks. For rational data, use a common denominator $D$, for example the product of input denominators. Its bit length is at most linear in the input length. Each finite wait is at most $D+1$ since any positive rate is at least $1/D$ and $x\le1$. Thus dates are at most $n(D+1)$, and all products of scaled data used here have polynomial bit length. This gives polynomial bit complexity, without assuming exact unit-cost arithmetic on arbitrary real numbers.

The last date is completion for the given source. For $k$ eligible maximally dry sources, repeat $k$ times to get the exact distribution under uniform tie-breaking, or take the minimum if optimizing ties. A singleton takes zero ticks.

## Verification

Run `python3 -I verify.py`. The implementation returns every date, including infinite ones, and checks them against synchronous integer simulation on every labeled simple graph of orders one to five with a designated source and several data sets. It also checks a wait exceeding $10^{30}$ ticks directly. Run `lean Events.lean` for the exact ceiling criterion and the time-advance identities. The queue induction and resource bounds are proved above.
