# A triangle at the end of a path can delay ignition the longest

Nantel and Meger, [Approximating Wildfires with Graph Burning, §6, PDF p.6](https://arxiv.org/pdf/2612.39958v1#page=6), ask for exact bounds in planar and other minor-closed graph classes. Here is the **sharp worst completion time at fixed order**. The model and choice of source are on [p.2](https://arxiv.org/pdf/2612.39958v1#page=2).

Take a connected simple graph on $n$ vertices and a single chosen source at time zero. At each tick an unburned vertex with dryness $f$ and $b$ previously burning neighbors out of $d$ catches if $b/d\ge1-f$, otherwise its dryness increases by $b\rho$. Burning is permanent. Assume $0<\rho\le1$. Set

$$
T(j)=1+\left\lceil\frac{1-1/j}{\rho}\right\rceil,\qquad B=T(2),\quad C=\max(1,T(3)-B).
$$

For $n\ge4$ the maximum is **$(n-2)B+C$** both over all such graphs and over planar graphs. The same holds for every class containing the two witnesses. The maxima at orders $1,2,3$ are $0,1,B+1$. These are worst cases over source and initial data. They hold with equal zero dryness and a designated starting vertex, or under the paper's maximum-dryness rule even when ties are optimized, by giving only the desired source positive initial dryness. Optimizing the source on a fixed uniformly dry graph asks a different question.

## Two competing witnesses

At $\rho=1/20$ the two five-vertex examples have the following ignition dates.

```text
0 —— 11 —— 22 —— 33 —— 34

                37
               / |
0 —— 11 —— 26    |
               \ |
                37
```

With all nonsources initially at zero dryness, a degree-$j$ vertex with one burning neighbor throughout its wait takes exactly $T(j)$ ticks. The final tick tests the threshold after the preceding drying ticks. The path from one end thus costs $(n-2)B+1$. Alternatively, add an edge from the third-last vertex to the last. The junction now waits $T(3)$, then the two tips wait $B$ simultaneously. This gives $(n-3)B+T(3)$. Both graphs are outerplanar.

## Why no graph can do worse

Group vertices by distance from the source, with positive layer sizes $k_1,\ldots,k_L$ and $k_{L+1}=0$. Once the preceding layers have burned, every vertex of layer $i$ has at least one burning neighbor. Its remaining neighbors outside the preceding layers number at most $k_i-1+k_{i+1}$ by the distance condition. Thus its burning fraction is at least $1/(k_i+k_{i+1})$ and it dries by at least $\rho$ on each unsuccessful tick. All of layer $i$ will burn within $T(k_i+k_{i+1})$ ticks. Add these bounds.

Put $H=B-1$, $A=\lceil H/3\rceil$ and $E=\sum_i(k_i-1)=n-1-L$. For $s\ge2$ integral,

$$
T(s)\le B+A(s-2).
$$

Indeed $1-1/s=1/2+(s-2)/(2s)$, and for $s\ge3$ the second term divided by $\rho$ is at most $(s-2)H/3$. The rounding facts we need are $2A\le B$, with strict inequality for $H\ge2$, and $C\ge A-1$. The last follows from $3(T(3)-1)\ge 2/\rho>4(H-1)$ and integrality.

* If $k_L=1$, the final layer costs one. The sum of excesses $k_i+k_{i+1}-2$ for $i<L$ is at most $2E$, since each extra vertex is counted at most twice. The total is at most $(L-1)B+2EA+1\le(n-2)B+1$.
* If $k_L\ge2$, the sum of excesses over **all** layers is $2E-k_1\le2E-1$. For $E\ge2$ the total is at most $LB+(2E-1)A\le(n-2)B+C$. Indeed $(E-1)(B-2A)\ge A-C$, including $H=1$ when $A=1$.
* When $k_L\ge2$ and $E=1$, the last layer has two vertices and all previous layers are singletons. For $L\ge2$ the sum is exactly $(L-1)B+T(3)$, giving the claimed bound. For $L=1$ it is $B$. The orders one and two follow directly.

This also pinpoints an issue with [Theorem 2, p.3](https://arxiv.org/pdf/2612.39958v1#page=3). On the four-vertex path with an endpoint source, other dryness zero and $\rho=1/2$, ignition dates are $0,2,4,5$. The stated upper bound gives $4$. A unique maximally dry endpoint makes the example independent of tie-breaking.

## Verification

Run `python3 -I verify.py` for an independent synchronous simulation on every connected labeled graph through order five and a range of rates. The script also checks the two witnesses at larger orders. Run `lean Layers.lean` to check the rounding inequalities and the aggregate bounds for arbitrary layer counts. The graph argument and witness construction are in the proof above.
