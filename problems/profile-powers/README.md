# Increasing-root profiles outside two remaining families

**Q178, expanded partial answer.** [Bouvel, Fertin and Vialette, page 33](https://arxiv.org/pdf/2612.05879v1#page=33) ask when every upward-closed set of proper nontrivial divisors of $n$ can be realized. A **$j$-root** partitions a permutation into $j$ increasing subsequences of equal length. Its **profile** consists of the divisors $1<j<n$ for which such a partition exists. A length is **universal for profiles** if every set closed under eligible multiples is the profile of some permutation. Each set can use a different permutation.

## What the test decides

- At most two distinct prime factors always give universality. Four or more always prevent it. See the [earlier proof](../profile-cuts/README.md).
- With three distinct prime factors $p<q<r$, test for the additive obstructions below. Any obstruction prevents universality.
- **If there is no obstruction**, we prove universality for all lengths except possibly $p^3q^2r$ and $p^4q^2r$. A finite certificate also covers every remaining case through **750,168,042,778**. Thus within that range the arithmetic tests alone decide the question.
- At **750,168,042,779** a specific step of the proof fails. We give the exact failed test. Universality at that length remains undecided here.

For example, at $315=3^2\cdot5\cdot7$, neither 9, 5 nor 7 is a nonnegative sum of the other two underlying primes. All profiles occur by the theorem for one repeated prime below. At $138\,707\,503=11^3\cdot23^2\cdot197$ the pair tests also find nothing, but $2783=1331+2\cdot529+2\cdot197$ rules out universality.

## Addition and the two remaining shapes

Write $n=p^\alpha q^\beta r^\gamma$. The [matching proof](../profile-sums/README.md) shows that a sum of feasible counts is feasible whenever it is an eligible divisor. Repetitions are allowed. An **additive obstruction** is an eligible sum with no summand dividing it. The profile consisting of all eligible multiples of the summands would omit this forced count.

The [full-power reduction](../profile-cuts/README.md) tests each of $p^\alpha,q^\beta,r^\gamma$ against nonnegative combinations of the other two primes. To see why this suffices for two summands of distinct types, choose one prime for each summand whose exponent there exceeds its exponent in the sum $d$. If the set of chosen primes is $S$, multiply the equation by $D/d$ where $D=n/\prod_{v\in S}v$. This is integral and each term becomes divisible by its chosen full prime power. A single chosen prime is impossible. For two primes, say $p,q$, the equation becomes

$$p^{\alpha-1}q^{\beta-1}r^\gamma=xp^\alpha+yq^\beta.$$

Thus $q^{\beta-1}\mid x$ and $p^{\alpha-1}\mid y$, giving exactly the pair test on $r^\gamma$. The converse follows by scaling back. With all three chosen primes use the remaining test

$$p^{\alpha-1}q^{\beta-1}r^{\gamma-1}\in\langle p^\alpha,q^\beta,r^\gamma\rangle,$$

where the brackets denote nonnegative integer combinations. Such a representation itself gives an obstruction. This argument allows any number of terms in the initial sum.

Assume from now on that there is **no** additive obstruction. Every integer at least $ab$ is a nonnegative combination of coprime $a,b$ by choosing a coefficient of $b$ between 0 and $a-1$ in the required residue class. Thus $r^\gamma<pq$, $q^\beta<pr$ and $p^\alpha<qr$. We have $\gamma=1$ and $\beta\le2$ because $r^2>pq$ and $pr<p^2q<q^3$. Also $p$ is odd since $r=q+2t$ when $p=2$.

We will handle any length with at most one repeated prime, and also $p^2q^2r$. If $\beta=2$, then $q^2<pr<p^2q$, so $q<p^2$ and $p^\alpha<qr<pq^2<p^5$. This leaves only the two stated shapes.

## Build one permutation for the requested profile

Let $K$ be the minimal requested counts under divisibility. For an empty set take the decreasing word. Otherwise set $k=\min K$ and $L=n/k$. Use $k$ consecutive increasing blocks of length $L$. For each $j\in K$ write $h=n/j$. At a boundary $X=iL$ the request is

$$a_h=X\bmod h,\qquad b_h=(-X)\bmod h.$$

Whenever $a_h>0$, we want to join the first $a_h$ entries of the left block to the last $b_h$ of the right block. Picture a rectangle of allowed pairs of local ranks $(u,v)$, with $1\le u\le a_h$ and $L-b_h<v\le L$.

Start with block 1 in value order, smallest first. When adding the next block, insert its rank $v$ immediately after rank

$$f(v)=\max\bigl(\{a_h:v>L-b_h\}\cup\{0\}\bigr)$$

of the preceding block. Rank zero means before all old entries. Keep ties in increasing order of $v$. This gives exactly the **union** of the rectangles between neighboring blocks. Number the final list from 1 to $n$ to read the permutation. The function $f$ is nondecreasing and $f(1)=0$, so blocks increase and their first entries decrease.

For a fixed $j$, use its requested crossing class at each nonzero remainder. In any block with previous remainder $t$, the used suffix and prefix have lengths $(-t)\bmod h$ and $(t+L)\bmod h$. The remaining middle has length $h\lfloor L/h\rfloor$ for $t=0$ and $h(\lfloor(t+L)/h\rfloor-1)$ otherwise. Both are nonnegative multiples of $h$. Split this middle into classes. Hence all requested counts work, as do their eligible multiples by splitting.

## Why shorter classes can be ignored

Fix an unwanted count $d$. For $d<k$ the decreasing first entries already rule it out. Otherwise $d>k$ and write $H=n/d$. We only need the **active** requests $j<d$ in the exclusion argument.

Indeed an increasing chain that skips a block can be extended to visit it. If an entry of new rank $v$ exceeds a selected entry from a block before the preceding one, then $f(v)>0$. The pivot of rank $f(v)$ in the preceding block lies strictly between the selected values, by the insertion rule. Insert it and repeat until no intermediate block is skipped. Old comparisons are unchanged throughout construction.

Across a neighboring pair, any increasing step $u\to v$ uses some rectangle, with $u\le a_h$ and $L+1-v\le b_h$. Thus $v>u$ and local ranks strictly increase throughout the extended chain. The chain has at most $u$ members up to the step and at most $L+1-v$ afterwards, hence at most $h$ in total. A chain of length at least $H$ can therefore cross only in rectangles with $h\ge H$. Equality would require the unwanted $d$ in $K$. This proves the claim even for jumps over several blocks.

## A boundary certificate

At boundary $i$ let $A_i,B_i$ be the maxima of $a_h,b_h$ over active requests. Use zero at the outer boundaries. Let $s=iL\bmod H$ be positive. Require

$$A_i+B_{i-1}\le L.$$

Then an extended crossing chain of size at least $H$ cannot reach back into the previous block. That would require entering block $i$ in its last $B_{i-1}$ ranks and leaving in its first $A_i$ ranks.

1. **One side.** If $A_i<s$, each such chain uses at most the first $s-1$ positions of block $i$ on the left.
2. **Both sides.** Otherwise require $B_i+A_{i+1}\le L$, excluding the next boundary by the same argument. Also require that every active rectangle satisfies $a_h<s$ or $b_h<H-s$. A crossing chain has a last left and first right entry in one such rectangle. Thus all its left entries belong to the first $s-1$ positions of block $i$, or all its right entries belong to the last $H-s-1$ positions of block $i+1$.

For counting purposes set aside the indicated prefix and, in the second test, the indicated suffix. No class of size $H$ could meet both remaining sides. If $X=tH+s$, more than $tH$ entries remain on the left and more than $(d-t-1)H$ on the right. This requires at least $t+1$ and $d-t$ disjoint classes, a contradiction.

## Choosing the cut with one or two relevant powers

For each prime whose exponent in $d$ is below its exponent in $n$, take the first higher power. Keep only those **below** $d$. Every active $j$ must be divisible by a retained power since $j\nmid d$. There is at least one because $k$ is active.

With just one power $a$, take $i=k/a$. Then $X=n/a$ is on every active grid, and $s>0$ since $a\nmid d$. The one-sided test applies.

With two powers name them $a,b$ so that $a\mid k$. They are coprime and $d$ is not their nonnegative combination, so $k<d<ab$. Write $T=n/(ab)$. Choose $0<z<a$ with $zb\equiv1\pmod a$ and take $i=zk/a$. Thus $X=zn/a$. If $w=zd\bmod a$ then $wb\equiv d\pmod a$ and $wb>d$, since otherwise $d$ would be a combination. Therefore $s=Hw/a>T$.

- For $a\mid j$, the left request vanishes and the previous suffix has size $L\bmod h\le L/2$.
- For $b\mid j$, the left request is $T\bmod h\le T$ and the previous suffix is $(L-T)\bmod h\le L-T$ because $X\equiv T\pmod{n/b}$.

Consequently the cut works if $2k\le ab$, since then $T\le L/2$. For $2k>ab$ every active count lies in the narrow interval $(ab/2,d)$. Two sufficient alternatives cover our applications.

- If there are no $b$-multiples in the interval among the active counts, all left requests vanish.
- If $k$ is the only active $a$-multiple, its previous suffix is zero, and all remaining suffixes are at most $L-T$.

In particular it suffices that one side has no candidates, or each side has at most one. Here and below the two sides refer to the multiples of the respective powers.

## One prime with arbitrary exponent

Let $n=c^\alpha u v$ for three distinct primes in any order. The following cases exhaust the unwanted divisors.

- If $d$ contains both $u,v$, only a power of $c$ can be retained.
- If $d=c^e$, a higher power of $c$ is too large. With two retained powers $u,v$, we have $d<uv$. Each candidate is $u c^t$ or $v c^t$. In the narrow interval there is at most one of each, since the ratio of two distinct candidates of the same form is at least two.
- Otherwise write $d=c^e u$, exchanging $u,v$ if needed. If there are two retained powers, they are $c^{e+1}$ and $v$. An active multiple of $c^{e+1}$ cannot contain $u$ or $v$ since it would be at least $d$ or at least $c^{e+1}v>d$. Thus it is a pure power of $c$. An active multiple of $v$ is $v c^t$ or $v u c^t$ with $t\le e$. The first form is at most $v c^{e+1}/2$. Only the second form can lie in the narrow interval. Again each side contributes at most one candidate.

This proves universality whenever the additive tests find no obstruction.

## Two squared primes

Suppose $n=p^2q^2r$ with $p<q<r$. We have $q<p^2$. Three retained powers would require $d$ to be $p$, $q$ or $pq$, and in all three cases $q^2>d$ whenever $q^2$ is the next power of $q$. For $d=p$ the next power of $p$ is already too large. Thus at most two powers are retained.

When $p\nmid d$ and two powers remain, one is $p$ since $d\ge q$. The other power cannot have a multiple in the narrow interval, as its multiplier would lie strictly between $p/2$ and $p$ and divide $n$. No such divisor exists. For $p\mid d$, the table lists all cases with two retained powers. All candidate counts divide $n$.

| $d$ | Powers | Why the narrow interval works |
|---|---|---|
| $p^2$ | $q,r$ | Below $p^2$, a multiple of either must be that prime itself. |
| $pq$ | $p^2,r$ | Multiplying either power by any allowable extra factor takes it above $pq$. |
| $pr$ | $p^2,q$ | A $p^2$-multiple would need a multiplier in $(q/2,q)$ dividing $q^2r$. |
| $p^2q$ | $q^2,r$ | A $q^2$-multiple has multiplier below $p^2/q<p$, hence 1, outside $(r/2,r)$. |
| $pq^2$ | $p^2,r$ | For $p^2$ the multiplier is below $q^2/p<r$, so only $1,q$ are possible and 1 is too small. For $r$ it must be in $(p^2/2,p^2)$ and divide $p^2q^2$, so only $q$ is possible. |
| $pqr$ | $p^2,q^2$ | For $q^2$ the multiplier is below $pr/q<r$ and divides $p^2r$. Only $1,p$ are possible, both at most $p^2/2$. |

This completes the second family. All cuts are chosen **after** constructing the same permutation.

## Finite verification and its boundary

For $p^\alpha q^2r$, $\alpha=3,4$, enumerate only lengths passing the four additive tests. For a limit $M$, $p^6<(pq)^3<n\le M$, $q<p^2$, and $q^2/p<r<pq$. For each eligible $d$, try every eligible $k<d$ with $k\nmid d$. Take as active counts $k$ together with **all** eligible $k<j<d$ with $j\nmid d$ and $k\nmid j$. This includes every possible set of active minima. Deleting counts can only decrease the maxima and remove requirements on individual rectangles. Hence a successful certificate covers all these profiles at once.

Through $M=750\,168\,042\,778$ the searches leave 4,875 lengths with exponent 3 and 25 with exponent 4. The generated certificate file has 589,875 cuts, of which 544,155 use the one-sided test and 45,720 use the two-sided test. These numbers count certificates for one mathematical question. They do not count the lengths excluded by addition or those already classified symbolically.

At $M+1=37^3\cdot131^2\cdot863$, consider minima $863,17161,50653$ and unwanted $d=179339=37^2\cdot131$. The additive tests give no obstruction. For either cut test to work, the open interval between consecutive multiples of $H$ containing $X$ must contain a multiple of **each** active class size $h$. Indeed $a_h<s$ means the last multiple at or before $X$ is inside, and $b_h<H-s$ means the next multiple at or after $X$ is inside. Both programs verify that no such interval exists. This rules out those certificates alone.

## Replay

Use Python 3.10+, a C++17 compiler and Lean 4.37.1. For the direct search keep the adjacent [profile-sums](../profile-sums/README.md) directory.

```sh
python3 -I -B verify.py --emit > cuts.txt
g++ -std=c++17 -O2 -Wall -Wextra -Werror -pedantic replay.cpp -o replay
./replay < cuts.txt
python3 -I -B words.py
lean -DwarningAsError=true Windows.lean
```

[verify.py](verify.py) uses a sieve, modular inverses and remainders. It aborts if any required cut is missing. Each row contains $n,p,q,r,\alpha$, then one boundary index per $(d,k)$ in increasing lexicographic order. The LF-terminated stream has SHA-256 `26cf6e03f75ce88fdb1bb811cc84b2847b059a02a9ef4292c4883a12d796291a`. [replay.cpp](replay.cpp) regenerates the candidate list by trial division and coefficient searches. It checks the supplied indices by rounding the ends of adjacent blocks to grid points, including the harmless multiples of $k$. All coordinates are integers at most $n$ before rounding. The largest rounded numerator is below $2n$.

[words.py](words.py) builds 749 sample permutations. It checks actual longest paths through both surviving sets in 218 tests omitting short classes. A separate inversion-graph search recovers 158 profiles on small instances. [Windows.lean](Windows.lean) checks five arithmetic implications about ranks, isolation, counting and residues. The construction, case split, and finite certificate replay are outside Lean. These are proposed results with no claim of priority.
