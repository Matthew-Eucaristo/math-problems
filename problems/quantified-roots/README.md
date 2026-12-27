# Increasing roots at prime powers with a forbidden pattern

Take a permutation of $n$ entries. A **$k$-root** here means a partition of the entries into $k$ increasing subsequences, each of length $n/k$. Write $R_k$ for the number of such partitions with the classes unordered. For composite $n$, the universal question asks whether $R_d>0$ for **every** divisor $1<d<n$. The existential question asks whether this holds for **some** such divisor.

Two questions of [Bouvel, Fertin and Vialette](https://arxiv.org/abs/2612.05879v1) have a common reduction. These are proposed written answers.

- **Q180, [page 32](https://arxiv.org/pdf/2612.05879v1#page=32).** Universal recognition is W[1]-hard in the largest prime divisor of the length, even for prime powers and even within either of the classes avoiding 312 or 231. An FPT algorithm would imply FPT = W[1].
- **Q222, [page 35](https://arxiv.org/pdf/2612.05879v1#page=35).** Both universal and existential recognition are NP-complete in each of those two classes, already for lengths $p^2$ with $p$ prime. This counts the two quantifiers and the inverse symmetry as one classification question.

Why two choices of length? A prime square has only one eligible divisor, which is ideal for ordinary NP-hardness. But its largest prime factor determines the entire input length. For Q180 the exponent must be allowed to grow.

## Making more room without changing feasibility

In a direct sum $\alpha\oplus\beta$, write the first word followed by the second, shifting values so all entries in the first word are **smaller**. In a skew sum $\alpha\ominus\beta$ they are **larger**. Write $D_s$ for a decreasing block of size $s$, with $D_0$ empty. Write $D_s^{\oplus b}$ for $b$ copies in direct sum, empty when $b=0$.

Start from a permutation $\pi$ on $km$ entries with $k,m\ge1$. Choose **any** $P\ge k$ and $M\ge m$. Put $t=P-k$ and form

$$C=\pi\oplus D_k^{\oplus(M-m)},\qquad
T=(C\ominus D_t)\oplus D_t^{\oplus(M-1)}.$$

The core $C$ has $kM$ entries. The low block and the final blocks together add $tM$. We claim

$$R_P(T)=R_k(\pi)\,(k!)^{M-m}\,(t!)^{M-1}.$$

**Why the core is full.** In a partition counted by $R_P(T)$ each of the $t$ low entries needs a different class. None can share a class with any core entry because all core entries are earlier and larger. So at most $k$ classes cover $kM$ core entries. All $k$ must take exactly $M$ entries from the core and have no space left. Each added $D_k$ inside the core uses all $k$ of them once. Deleting those blocks leaves exactly $m$ entries per class in $\pi$.

**Why every old solution extends.** In each added $D_k$, assign its entries bijectively to the old classes. Successive blocks are increasing relative to each other. Start one new class at each low entry. Give each such class one entry of every final $D_t$ by an arbitrary bijection. All resulting classes are increasing and have length $M$. The forced structure just proved shows this describes every solution. Old classes are distinguished by their nonempty intersections with $\pi$, new ones by their low entries. Thus the independent bijections contribute exactly the factorials displayed above, even when the final classes have no names. The formula includes $t=0$.

**Why 312 stays absent.** A 312 occurrence uses positions $i<j<\ell$ with values $a>c>b$ in position order $a,b,c$. It cannot cross a direct-sum cut because the first chosen entry must be largest. In $C\ominus D_t$, a triple ending in the low block has its middle value larger than its last, whether the middle entry is in the core or the decreasing block. Hence every 312 occurrence would have to come from $\pi$. Taking the inverse interchanges avoidance of 312 and 231 and preserves all counts, since swapping position and value preserves increasing sets.

## A nine-entry example

For $\pi=2143$, take $k=m=2$ and $P=M=3$. The core is $214365$. Lowering the next entry below the core and then appending the last two entries gives

$$3\ 2\ 5\ 4\ 7\ 6\ \mid\ 1\ \mid\ 8\ 9.$$

One partition is $(3,5,7),(2,4,6),(1,8,9)$. The entry 1 cannot use any of the first six entries. There are two original partitions and two ways to place 7 and 6, giving four in total. Replacing $2143$ by $2341$ yields none. In the original word the final 1 cannot be in any increasing pair.

## The hardness input

We use [Theorem 3.8, page 22](https://arxiv.org/pdf/2612.05879v1#page=22), prescribed $k$-root recognition on 312-avoiding permutations. It is NP-complete for variable $k$ and W[1]-hard with parameter $k$. The hard instances already have $k\mid n$.

To see the relevant part of [the authors' reduction](https://arxiv.org/pdf/2612.05879v1#page=17), take exact-fill unary bin packing with $r$ items $a_i$ totaling $kB$. For each item use an increasing head of size $a_i+1$ followed in skew sum by $D_{k-1}$. Combine the gadgets in direct sum. In any solution, the decreasing tail uses $k-1$ distinct classes, so the entire head goes to the remaining one. Thus every class gets one entry per gadget plus the sizes of the items assigned to it. Reaching $B+r$ is exactly filling its bin. Conversely a packing determines these head choices and the remaining classes can take the tail entries in any order. These gadgets avoid 312 by the same cut argument. The original paper observes that its longer increasing block below the core can create 312. Our low block decreases, and the remaining length is supplied above the core.

## Q180. Keep the prime small

Pick a prime $p$ with $\max(2,k)\le p<2\max(2,k)$ by Bertrand's postulate and trial division. Let $M=p^e$ be the smallest **positive** power of $p$ at least $m$, and set $P=p$. Then $M\le pm$, including when $m=1$. The output length $p^{e+1}\le p^2m$ is polynomial in the explicit input length. Its largest prime divisor is at most $2\max(2,k)$, independent of $m$.

The eligible divisors are $p,p^2,\ldots,p^e$. A $p$-root gives each of the others by cutting each increasing class into equally long pieces, as in [Lemma 5.1](https://arxiv.org/pdf/2612.05879v1#page=31). The universal condition itself includes $p$. Thus universal recognition on $T$ is equivalent to prescribed recognition on $\pi$. This is a parameterized reduction. It gives the stated hardness for the restricted and unrestricted problems. The implication for FPT uses the usual complexity assumption.

## Q222. Keep only one divisor

Choose a prime $q$ between $h=\max(2,k,m)$ and $2h$ as above, and set $P=M=q$. Now $|T|=q^2<4h^2$. The only eligible divisor is $q$. By the count identity, both quantified questions have the answer of the original prescribed instance. This preserves avoidance, extending the [unrestricted prime-square hardness of Theorem 4.2](https://arxiv.org/pdf/2612.05879v1#page=28) to these classes. The inverse handles 231. For NP membership, a witness lists one partition for the chosen divisor or one for each eligible divisor. There are fewer than $n$ divisors to check, and all sizes, comparisons and avoidance conditions can be checked in polynomial time.

More generally each problem stays NP-complete at lengths $q^b$ for any **fixed** $b\ge2$. Use $(P,M)=(q,q^{b-1})$ for universal recognition. For existential recognition use $(q^{b-1},q)$, since every eligible divisor divides $q^{b-1}$ and refinement gives that many classes from any witness. For $b>2$ these are two different reductions.

## Checks and limits

Run in this directory with Lean 4.37.1 and Python 3.10 or later.

```sh
lean -DwarningAsError=true Padding.lean
python3 -I -B verify.py
python3 -I -B independent.py
```

Lean checks the capacity argument, recovery of the old lengths given the block contributions, the local triple exclusion given the tail order, and total size. The block structure, counting bijection, imported hardness and complexity reductions are written arguments. The first Python test uses exact covers on 312-avoiding inputs through length six, including inverse counts and divisor tests at small targets. The second uses the constructor alone and independently enumerates proper inversion-graph colorings up to renaming, including inputs containing 312. Finite checks give evidence for the construction. No claim of priority or external acceptance is made.
