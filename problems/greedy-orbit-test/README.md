# A finite collision test for the infinite chains of A381464

[OEIS A381464](https://oeis.org/A381464) seeks the lexicographically first positive integer sequence with $a(a(n))=n a(n)$. The [Left to Solve question](https://lefttosolve.com/p/oeis-a381464) asks whether the short greedy rule works forever.

**Partial result.** We give a terminating algorithm for the lexicographically first solution. Its extra test decides disjointness of two *infinite* chains using finitely many small exponent vectors. The first 100,000 entries of the short rule pass this stronger test. This leaves open whether the extra test can always be omitted and whether every free step has gap at most two.

## Why test a whole chain?

Setting $a(u)=v$ forces the following chain, with each entry mapped to the next.

$$
u\longrightarrow v\longrightarrow uv\longrightarrow uv^2\longrightarrow u^2v^3\longrightarrow\cdots
$$

For example, $2,6,12,72,\ldots$ and $8,9,72,648,\ldots$ collide even though neither 8 nor 9 occurs on the first chain. This example demonstrates a risk for arbitrary seeds. The actual greedy sequence starts with $a(2)=3$.

Use seeds $2\le u<v$. A chain $x$ starts with $x_0=u,x_1=v$ and has $x_{i+2}=x_ix_{i+1}$. It is strictly increasing. The functional equation makes every solution injective, since $a(i)=a(j)=w$ gives $iw=jw$ with $w>0$. Two chains that meet after their initial entries must therefore have matching predecessors.

## An explicit cutoff

Given two seeds, let $L$ be the bit length of their largest entry. Take Fibonacci numbers $F_0=0,F_1=1$. **If the chains intersect, they intersect at indices $i,j$ satisfying**

$$
F_i, F_j\le 2L^3.
$$

First check all terms up to the largest seed entry by multiplication. Any meeting here is within the bound. Indeed $x_i\ge2^{F_{i+1}}$, by induction. Henceforth assume there is no such meeting. Then any common term must occur at indices $i,j\ge2$. From index two on, the set of prime divisors is exactly that of the product of the two seeds' entries in the respective chain. Distinct sets exclude a meeting immediately.

Suppose $x_{j+h}=y_j$ with $h\ge0$, interchanging the two chains if necessary. The growth bounds $2^{F_{k+1}}\le x_k,y_k\le2^{LF_{k+1}}$ imply

$$
F_{h+1} F_{j+1}\le F_{j+h+1}\le L F_{j+1}.
$$

The first inequality follows from the Fibonacci addition formula. Thus $F_{h+1}\le L$. The numbers $x_h,y_0$ differ by the initial check. Choose a prime whose exponents differ there. Write $d_k$ for its exponent in $x_{k+h}$ minus that in $y_k$. We have

$$
d_{k+2}=d_{k+1}+d_k,\qquad
0<|d_0|\le L F_{h+1}\le L^2,\qquad d_j=0.
$$

The determinant $F_{k+1}d_k-F_kd_{k+1}$ flips sign at each step. At $k=j$ it gives $F_j\le |d_0|$, since $d_{j+1}$ is a nonzero integer. Finally

$$
F_{j+h}=F_jF_{h+1}+F_{j-1}F_h\le2L^3.
$$

The test in [verify.py](verify.py) therefore compares only the exponent vectors up to this cutoff. Vector addition advances a chain. [Collision.lean](Collision.lean) proves the determinant identity, the bound for a vanishing coordinate, and injectivity of any positive solution.

## Constructing the lexicographic minimum

Set $a(1)=1$. Maintain pairwise disjoint infinite chains, and take $k$ to be the smallest unused positive integer. Choose the **least** $b>k$ whose entire chain from $(k,b)$ avoids every previous chain. Add that chain and repeat.

### A candidate always exists

Let $p_k$ be the $k$th prime. By induction each earlier seed chosen at $i<k$ has second entry at most $p_i$. No earlier chain has a term divisible by $p_k$, as all its prime divisors come from its two initial entries. Hence $b=p_k$ works. The procedure consumes at least the smallest unused integer each time and eventually covers every positive integer. On the disjoint chains the successor map satisfies the equation by construction.

We use $p_k<k(k+1)$ for $k\ge2$. For $2\le k\le15$ this follows from the primes $3,5,7,11,13,17,19,23,29,31,37,41,43,47$. For $k\ge16$, set $2m=k(k+1)$. Each prime power contribution to $\binom{2m}{m}$ is at most $2m$, since the floor differences in the factorial valuation are zero or one at each power. Consequently

$$
2^m\le\binom{2m}{m}\le(2m)^{\pi(2m)}.
$$

The lower bound follows by multiplying $(m+i)/i\ge2$ for $1\le i\le m$. Now $\log_2(2m)<2\log_2(k+1)<(k+1)/2$, since $\log_2 x<x/4$ for $x>16$ by differentiation. Thus $\pi(2m)>k$.

### No earlier alternative

A competing solution that first differs at a given index must differ at the start $k$ of a chain. The earlier starts force all successors on their chains, even those beyond $k$. If the competitor chose $a(k)=j<k$, then $a(j)=kj$. This is impossible. At $j=1$ the value is one. At any earlier start $j\ge2$ its chosen partner is below $j(j+1)\le kj$. At any other $j$ its predecessor $i<j$ forces $a(j)=ij<kj$. Choosing $a(k)=k$ would imply $k=k^2$.

A choice $b>k$ must start a chain disjoint from the old ones. Otherwise, step back from a first meeting using injectivity. One chain would start on the other. The older start is below $k$, and $k$ was unused. Both possibilities are excluded. Thus no smaller valid choice exists. This proves lexicographic minimality.

## A shortcut for squarefree endpoints

Suppose an old seed $a<b$ lies below a new seed $k<l$, so $b<k$. Suppose neither new endpoint is on the old chain and $\gcd(k,l)=1$. **If either new endpoint is squarefree, the chains are disjoint.**

At a meeting the new index $i\ge2$ would be smaller than the old index $j$ by strict coordinatewise growth. A prime dividing the squarefree endpoint has exponent $F_{i-1}$ or $F_i$ in the new term by coprimality. Its exponent in the old term would be at least $F_j>F_i$ if it divided $b$. It must therefore divide $a$. This holds for every prime of the squarefree endpoint, so that endpoint divides $a$, a contradiction.

## What the finite certificate establishes

The local rule chooses the first $b>k$ absent from the earlier outputs when $k$ is free, and otherwise uses its forced value. Run `python3 -I -B verify.py` with Python 3.10 or later. The first 100,000 positions give 49,911 free seeds, 89 with gap two and the rest with gap one.

The checker confirms no two seed chains ever meet. It first checks all terms through the largest seed endpoint, then applies the infinite-chain test within common prime-support groups, requiring 129 pairwise tests. At every free step each skipped candidate already appears among earlier outputs. Disjointness makes the chosen candidate feasible, so by induction these seeds agree exactly with the lexicographic algorithm. This certifies extendibility of the prefix even if a later short-rule choice fails.

The test also compares 7,140 pairs of small seeds against directly multiplied terms up to $10^{120}$, separately runs the slower exact algorithm through index 300 and checks all 65 values of the [pinned OEIS entry](https://github.com/oeis/oeisdata/blob/faa633fea89877e0ae9f325dad0f9609bc33431e/seq/A381/A381464.seq). Run `lean -DwarningAsError=true Collision.lean` with Lean 4.37.1 for the local lemmas. The construction, cutoff and comparison with the original rule use written arguments. No claim of formal resolution of the Left to Solve target is made.

Sequence and original conjecture credited to Thomas Scheuerle and the OEIS Foundation and contributors. This adaptation is available under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
