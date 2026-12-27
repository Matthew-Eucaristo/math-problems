# Which lengths realize every increasing-root profile?

**Partial classification for Q178.** [Bouvel, Fertin and Vialette, page 33](https://arxiv.org/pdf/2612.05879v1#page=33) ask which lengths realize every upward-closed set of increasing-root counts. Here are proposed answers for several infinite families and a finite classification through one million. The proofs use a construction that interleaves values from adjacent blocks and the [earlier addition theorem](../profile-sums/README.md).

A **$k$-root** of a permutation of length $n$ partitions its entries into $k$ increasing subsequences of size $n/k$. Call a count eligible if $k$ divides $n$ and $1<k<n$. The **profile** lists the eligible counts that work. It is upward closed under divisibility because a class can be cut into equally long pieces. Call a length **universal for profiles** if every such set occurs, allowing a different permutation for each set. This differs from testing every divisor on a single permutation.

## Results at a glance

- Every $n$ with **at most two distinct prime factors** is universal for profiles, with no restriction on the exponents. This includes $1$.
- No $n$ with **four or more distinct prime factors** is universal for profiles.
- For three primes $p<q<r$, exactly **18 of 18** upward-closed sets occur at $n=pqr$ if $r$ cannot be written $xp+yq$ for nonnegative integers $x,y$. Otherwise exactly **17 of 18** occur. The exception has minima $p,q$.
- More generally, at any length, the eligible divisors expressible as nonnegative combinations of **two** eligible counts form a realizable profile. These are exactly the counts forced by that pair.
- We characterize all obstructions from addition. The first one needing three distinct counts occurs at **138,707,503**. The general sufficiency of avoiding additive obstructions remains open here.
- Through $1\,000\,000$ there are **393,793** universal lengths and **606,207** obstructed lengths. Two programs agree on every length. This finite result uses the written theorems below.

For example, 30 fails because $5=2+3$, while 105 succeeds because 7 is a gap for 3 and 5. The [earlier matching note](../profile-sums/README.md) explains why sums matter. The remaining general case involves three odd primes with repeated factors.

## What can prevent a partition?

Suppose a cut after $X$ positions leaves at most $A$ entries on the left that have **at least one** larger entry on the right. For a partition into classes of length $H$, count the entries on the left. Whole classes contribute a multiple of $H$. Every other contribution comes from those at most $A$ entries. Consequently

$$X\bmod H>A\quad\Longrightarrow\quad\text{no partition into classes of length }H.$$

The aim is to control these exposed entries while keeping several desired partitions available.

## Construct the permutation

Let $K$ be the desired minimal counts, all eligible. The empty set uses the decreasing permutation. Otherwise let $k=\min K$ in numerical order and $L=n/k$. Use $k$ consecutive blocks of $L$ positions each. Every block will be increasing. For the boundary after block $i$, define

$$A_i=\max_{j\in K}\bigl(iL\bmod (n/j)\bigr),\qquad
B_i=\max_{j\in K}\bigl((-iL)\bmod (n/j)\bigr).$$

Use least nonnegative residues, so $A_0=B_0=A_k=B_k=0$. Both quantities are below $L$ and they vanish together.

Build the **value order**, smallest first, of the positions. Start with block 1 in position order. Insert block $i+1$ in two steps.

1. Put its first $L-B_i$ positions before every old position in value order.
2. If $B_i>0$, place its last $B_i$ positions immediately after the $A_i$-th position of block $i$ in value order. Within each new piece keep position order.

Number the final list from 1 to $n$ to obtain the values. No old comparison changes. The first positions of successive blocks strictly decrease in value, so fewer than $k$ increasing classes cannot cover them. The [constructor](verify.py) uses a linked list.

### Every requested count works

Fix $j\in K$ and $h=n/j\le L$. At boundary $i$ put $r=iL\bmod h$. For $r>0$ join the first $r$ entries of block $i$ to the last $h-r$ of block $i+1$. This is increasing by the insertion rule since $r\le A_i$ and $h-r\le B_i$. For $r=0$ take no crossing class.

In one block, let $s$ be the preceding boundary's remainder. The suffix already used has length $(-s)\bmod h$. The prefix to use has length $(s+L)\bmod h$. Their sum is at most $L$ and differs from $L$ by a multiple of $h$. Indeed, for $s>0$ write $s+L=ch+r$ with $c\ge1$. The unused length is $(c-1)h$. For $s=0$ it is $L-(L\bmod h)$. Split the unused middle into full classes. The portions for **different** choices of $j$ may overlap because each partition is made separately.

### A certificate for an unwanted count

For $d\ge k$ put $H=n/d$. Call the following pair of inequalities (1). It suffices to find $1\le i<k$ satisfying

$$A_i+B_{i-1}\le L,\qquad A_i<iL\bmod H.$$

To see why, block $i$ begins with $L-B_{i-1}$ entries below all earlier blocks. Its first $A_i$ positions are therefore the smallest $A_i$ values of the first $iL$ positions. The next block is inserted below all the other old entries. Every subsequent block stays below those same old entries, since each insertion goes at the bottom or immediately after a member of the previous block. Thus at most $A_i$ old entries can participate across this cut. The remainder obstruction applies. Only the chosen cut needs the first inequality. Requiring it at every boundary would discard valid constructions.

**Example.** At $n=72$ request counts 8 and 9. Then $L=9$, and at the first boundary the 9-root uses one entry of block 1 and seven of block 2. For a 12-root one would need classes of length 6. At least $9\bmod6=3$ entries of block 1 would have to cross, but only one can. This excludes a count larger than both requested counts.

## A useful choice of cut

Suppose each requested count is divisible by $a$ or $b$, where $a,b>1$ are coprime, $ab\mid n$ and $a\mid k$. Write $T=n/(ab)$. Assume $2T\le L$. Choose $1\le z<a$ with $zb\equiv1\pmod a$ and take $i=zk/a$. This gives $1\le i<k$ and $X=iL=zn/a$.

For each $j$ divisible by $a$, the class length $h=n/j$ divides $X$. The left request is zero and the preceding right request is $L\bmod h\le L/2$. The latter bound holds because $h\le L$, and either $h\le L/2$ or $L\bmod h=L-h$.

For each $j$ divisible by $b$, the length $h$ divides $n/b$ and $X\equiv T\pmod{n/b}$. The left request is $T\bmod h\le T$. The preceding right request is $(L-T)\bmod h\le L-T$. Thus $A_i\le T$ and $B_{i-1}\le L-T$. It remains only to prove $X\bmod H>T$.

## Every profile for two distinct prime factors

Let $n=p^\alpha q^\beta$. For an unwanted eligible $d=p^u q^v\ge k$, no member of $K$ divides $d$. Each must therefore be divisible by $p^{u+1}$ or by $q^{v+1}$. If one of these powers does not divide $n$, every requested count shares the other power $a$. At $i=k/a$, all requests vanish, while $iL=n/a$ is not divisible by $H=n/d$ because $a\nmid d$. This proves (1). The same shared-factor argument covers a prime power.

Otherwise, by interchanging the names of the primes as necessary, set $a=p^{u+1}\mid k$ and $b=q^{v+1}$. We have $T=n/(ab)=H/(pq)$ and $L\ge H$. At the cut just constructed,

$$X/H=zd/a=zq^v/p.$$

Since $z$ is coprime to $a$, this has nonzero fractional part at least $1/p$. Hence $X\bmod H\ge H/p=qT>T$. This excludes every unwanted count in the **same permutation**, since choosing the cut did not change the construction. Length 1 has an empty divisor set.

## Two generators at any length

The [addition theorem](../profile-sums/README.md) says that every eligible sum of feasible counts, with repetitions allowed, is feasible. It follows by matching entries to equally many slots in the supplied classes. In particular, two counts force all their eligible nonnegative combinations.

If one count divides the other, use equal rising blocks in descending value order at the smaller count. Otherwise write the counts as $ga<gb$ with $\gcd(a,b)=1$, $a>1$. First work at $N=n/g$ with requested counts $a,b$. Then $ab\mid N$, $L=N/a$ and $T=N/(ab)\le L/2$. We show the construction excludes every gap $D\mid N$ with $D\ge a$.

Choose $z$ as above. Set $s=zD\bmod a$. We have $sb\equiv D\pmod a$. If $sb\le D$ then $D=sb+xa$ for some $x\ge0$, impossible for a gap. Thus $sb>D$. The remainder of $X=zN/a$ modulo $H=N/D$ is $Hs/a>N/(ab)=T$, proving (1). Smaller counts fail by the decreasing first entries.

Now take $g$ copies of this word, each earlier copy entirely above each later copy. Every class stays inside a copy. Equal sizes require the total count to be divisible by $g$, with the same number of classes in each copy. Thus exactly the eligible combinations of $ga,gb$ occur.

## Three distinct primes and squarefree length

At $n=pqr$, $p<q<r$, the eligible counts are $p,q,r,pq,pr,qr$. Upward-closed sets are specified by their incomparable minima. The 18 choices comprise the empty choice, six singletons, nine pairs and two triples.

- The empty choice and singletons use decreasingly ordered rising blocks of the appropriate size.
- For two prime minima the only eligible count outside their upward closure is the remaining prime. By the two-generator result it can be forced only for the pair $p,q$, exactly when $r=xp+yq$.
- For a prime and the complementary product, the only omitted counts are the prime factors of that product. Both are smaller than the product and neither is divisible by the single prime. For two product minima, every sum is divisible by their shared prime and is at least their smaller minimum. So in either case the two-generator construction gives exactly the desired set.
- All three prime minima give the full profile, realized by the identity permutation.
- For all three product minima, $k=pq$ and $L=r$. The first entries rule out $p,q$, and also $r$ if $r<pq$. If $r>pq$, then $A_i,B_i\le q-1$. Choose $i$ with $ir\equiv q\pmod{pq}$, possible since $r$ is coprime to $pq$. At $d=r$ we have $H=pq$ and $A_i<q=ir\bmod H$, with $A_i+B_{i-1}\le 2q-2<r$.

This proves the 17-or-18 rule. With at least four distinct primes $p<q<r<s$ dividing $n$, the product $rs$ is eligible and larger than $pq$. Choose $0\le y<p$ with $yq\equiv rs\pmod p$. Then $rs-yq>0$ is divisible by $p$. Addition forces $rs$ from $p,q$, although their upward closure omits it.

## Finite classification and the remaining question

For three distinct prime factors, consider their full powers in $n$. If any one is a nonnegative combination of the other two **primes**, its absence from the upward closure of those primes proves failure.

For each remaining length, the program checks whether (1) can always be certified. For every eligible $d$ and possible minimum $k<d$ with $k\nmid d$, try the enlarged list

$$\{k\}\cup\{j : j\mid n,\ j>k,\ j\nmid d,\ k\nmid j\}$$

with $j$ restricted to eligible counts. This includes every possible set of minimal counts having smallest element $k$ and excluding $d$. Taking maxima over a larger list only makes (1) harder. A successful cut therefore certifies the same boundary for every such choice of minima. No search over permutations of length one million is needed.

| Lengths from 1 through 1,000,000 | Count | Result |
|---|---:|---|
| At most two distinct primes | 367,461 | Universal |
| Three primes, certified by cuts | 26,332 | Universal |
| Three primes, forced extra count | 353,388 | Obstructed |
| At least four distinct primes | 252,819 | Obstructed |

All 303,435 cut tests succeed. A failed test would leave that method inconclusive. The full-power test suffices in this finite range. The next section shows where it first misses a failure due to addition. To narrow the remaining cases, write $n=p^\alpha q^\beta r^\gamma$ with $p<q<r$. If no full power is forced then $r^\gamma<pq$ and $q^\beta<pr$ by the same residue argument as for four primes. Thus $\gamma=1$ and $\beta\le2$, since $r^2>pq$ and $q^3>p^2q>pr$. Also $p=2$ is already ruled out by $r=q+2t$. The unsettled family lies among odd lengths $p^\alpha q^\beta r$ with repeated factors passing those tests.

## Exactly when addition gives an obstruction

At length **138,707,503**, check the requests 1331, 529 and 197. Their upward closure omits 2783, yet

$$2783=1331+2\cdot529+2\cdot197.$$

It is the first length where addition detects a missing profile but no choice of just two distinct counts can do so. Repetitions are allowed in both tests. Here is how to check this without listing all the profiles.

### Lift the missing divisor

An **additive obstruction** is a sum of eligible counts equal to an eligible $d$, with no summand dividing $d$. The upward closure of the summands omits $d$, which the addition theorem forces. Conversely any failure of an upward-closed set to contain an eligible sum of its members has this form.

For a prime $p\mid n$ write $P_p$ for its full power in $n$. For a subset $S$ of at least two distinct prime factors, put

$$D_S=\frac{n}{\prod_{p\in S}p}.$$

**Test.** An additive obstruction exists exactly when some $D_S$ is a nonnegative integer combination of the $P_p$ for $p\in S$. An obstruction using at most $t$ distinct counts needs only subsets of size at most $t$.

Indeed, given an obstructing sum, for each distinct summand $j$ choose one prime $p$ whose exponent in $j$ exceeds its exponent in $d$. Collect the chosen primes in $S$. Then $d\mid D_S$, since for each chosen prime the exponent in $d$ falls short of the full exponent. Multiply the whole sum by $D_S/d$. Each scaled term is now a multiple of its chosen full power, since the exponent in $D_S$ is just one short of full. A single chosen prime is impossible since its full power does not divide $D_S$. Conversely, the proposed combination itself gives an obstruction. Its sum is automatically greater than 1 and less than $n$. No participating power divides the sum, and all are proper divisors of $n$.

### At most four tests for three primes

For $S=\{p,q\}$, write $n=p^a q^b m$ with $m$ coprime to $pq$. The test is

$$p^{a-1}q^{b-1}m=xp^a+yq^b.$$

Reduction modulo $q^{b-1}$ forces that power to divide $x$, and similarly $p^{a-1}\mid y$. Dividing out gives exactly the test $m\in\langle p,q\rangle$, where brackets denote nonnegative integer combinations. Conversely scale the two coefficients back.

For three distinct primes $p<q<r$ the three pair tests therefore check each full power against the other two primes. If all three fail to give an obstruction, we already proved that $n=p^\alpha q^\beta r$ with $\beta\le2$ and $p$ odd. Only one test remains:

$$p^{\alpha-1}q^{\beta-1}\in\langle p^\alpha,q^\beta,r\rangle.$$

All three coefficients must be positive in any representation, since using fewer would have given a pair obstruction. This requires $\beta=2$ and $\alpha\ge3$. Indeed if $\beta=1$ the target is below $p^\alpha$, and otherwise for $\alpha\le2$ it is below $q^2$. Thus the four tests exhaust the obstructions **from addition**. Whether passing them always gives universality is a separate question.

### The first obstruction needing three counts

For $n=11^3\cdot23^2\cdot197$ the three pair tests fail to produce an obstruction. The least possible nonnegative coefficients of the first generator come from reducing modulo the second.

| Target | Generators | Least first coefficient | First contribution alone |
|---:|---:|---:|---:|
| 1331 | 23, 197 | 75 | 1725 |
| 529 | 11, 197 | 66 | 726 |
| 197 | 11, 23 | 20 | 220 |

Each contribution is too large. The triple test succeeds by the displayed sum for 2783. Thus even testing **all pairs of eligible counts** would miss this failure.

For minimality, lengths with at most two distinct prime factors are universal, and four or more always have a pair obstruction. Set $M=138\,707\,503$. It remains to enumerate only $p^\alpha q^2 r\le M$ with $\alpha\ge3$ and $p<q<r$. In particular $p^6<(pq)^3<n$ and the pair tests require $r<pq$ to avoid an obstruction. [addition.py](addition.py) checks 6,170 tuples with those bounds by modular inverses. Its second search starts at odd primes, uses $r\le M/(3^3\cdot5^2)$ without the restriction $r<pq$, and tries coefficients directly on 84,287 tuples. Both find the same 13 lengths escaping the pair obstructions in this family. Only $M$ has a triple obstruction. This minimality is computer-assisted. The script also compares the lift with a direct sum test at every length through 2,500.

## Reproduce and inspect

Run from this directory with Python 3.10+, a C++17 compiler and Lean 4.37.1. Keep the adjacent [profile-sums](../profile-sums/README.md) folder for the direct search.

```sh
lean -DwarningAsError=true Cuts.lean
python3 -I -B verify.py --emit > python.bits
g++ -std=c++17 -O2 -Wall -Wextra -Werror -pedantic survey.cpp -o survey
./survey > cpp.bits
cmp python.bits cpp.bits
python3 -I -B independent.py
python3 -I -B addition.py
```

Bit $n$ (starting at 1) is 1 for a universal length and 0 for an obstruction. The output ends with a newline. Python uses a prime sieve, modular inverses and remainder tests. [survey.cpp](survey.cpp) uses trial division and direct searches for nonnegative coefficients. It compares the last grid points at or below $i/k$ and the first grid points at or above $(i-1)/k$ for each grid of spacing $1/j$. The smallest of the former must be at least the largest of the latter and strictly above $\lfloor id/k\rfloor/d$. These are exactly (1) after dividing lengths by $n$. Including multiples of $k$ is harmless as both endpoints are already on those grids.

[verify.py](verify.py) also checks explicit partitions, actual exposed entries and the two-generator formula on small inputs. [independent.py](independent.py) asks an inversion-graph solver to recover the profile from each of 276 permutations. [Cuts.lean](Cuts.lean) checks six arithmetic steps in the construction and the numerical example with three generators. The insertion argument, prime-factor cases and reduction to the finite tests are written proofs. The million-length computation and the separate search for the first triple obstruction are reproducible, outside Lean. These are proposed results with no priority claim.
