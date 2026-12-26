# How fast do cycle-avoidance classes grow?

[Elizalde, Quail and Rombach, §7, p. 32](https://arxiv.org/pdf/2612.29990v1#page=32) propose studying the possible asymptotic behaviors of cycle-avoidance counts. To obtain an occurrence of a permutation $\sigma$, delete entries from disjoint cycles, drop empty cycles and relabel the surviving entries in increasing order. Let $a_n$ count permutations on $[n]$ avoiding a fixed nonempty $\sigma$ in this sense.

## Result

Write $k$ for the number of cycles of $\sigma$. Standardize each cycle separately, forming a set $\Gamma$ of single-cycle patterns. Let $b_j$ count the $j$-cycles on $[j]$ avoiding **all** members of $\Gamma$.

**When $k\ge2$ there is an asymptotic equivalent**

$$
a_n \sim \frac{\exp\left(\sum_{j\ge1} b_j/j!\right)}{(k-2)!}
\,(n-1)!\,(\log n)^{k-2}.
$$

In particular, interleaving the labels of the component cycles differently cannot change the leading asymptotics. The constant does depend on the individual standardized cycles.

| Pattern | Safe small cycles | Leading equivalent |
|---|---|---|
| $(1)(2)(3)$ | None | $(n-1)!\log n$ |
| $(1,2)(3,4)$ | Fixed points | $e(n-1)!$ |
| $(1,3)(2,4)$ | Fixed points | $e(n-1)!$ |

**When $k=1$**, a pattern of size one gives zero avoiders for $n\ge1$, and a pattern of size two gives only the identity. For size at least three, writing $B_n$ for the Bell number, we have

$$
 B_n\le a_n\le C_\sigma^n B_n,\qquad
 \log a_n=n\log n-n\log\log n+O_\sigma(n).
$$

This last estimate describes the growth scale. It leaves the exponential correction to $B_n$ open in general.

## 1. Single cycles

A single-cycle pattern must occur in one host cycle. At size at least three, choose the increasing or decreasing cyclic orientation different from the pattern. Every set partition gives an avoider by orienting all blocks this way, since restrictions preserve that orientation.

For the upper bound, write each cycle starting at its smallest letter. Avoiding $\sigma$ forces this linear word to avoid the corresponding linear representative as a classical pattern. By the Marcus–Tardos theorem, cited as [23] in the source, there are at most $C_\sigma^j$ such words on any fixed $j$ labels. Multiply over the blocks and sum over set partitions.

For the logarithmic estimate use $\sum B_n z^n/n!=\exp(e^z-1)$ at $z=\log n$ for the upper bound. For the lower bound take $s=\lfloor n/\log n\rfloor$. At least $s^n(1-se^{-n/s})$ maps onto $[s]$ are surjective by the union bound. Divide by $s!$ to count partitions. The two estimates give the stated logarithm.

## 2. Why only a bounded number of small labels matters in the limit

Now let $k\ge2$, $h=k-1$ and $m=|\sigma|$. Consider a uniform random permutation. Use natural logarithms. The probability scale of interest is

$$
D_n=\frac{(\log n)^{h-1}}{n}.
$$

Let $F_h(n,r)$ be the probability of at most $h$ cycles of length greater than $r$, for integer $r\ge1$. Conditioning on the cycle of label one, whose length is uniform on $1,\ldots,n$, gives

$$
n F_{h+1}(n,r)\le r+\sum_{i=0}^{n-1} F_h(i,r).
$$

The generating function of permutations having only cycles of lengths at most $r$, divided by factorials, gives

$$
\sum_{i\ge0}F_0(i,r)=\exp(H_r)\le e r,
\quad H_r=\sum_{j=1}^r1/j.
$$

It follows by induction that for $h\ge1$,

$$
n F_h(n,r)\le 5r(2+H_n)^{h-1}.
$$

Indeed the base case follows from the two preceding displays. For the induction step the term at zero is one. Bound each other term by $5r(2+H_n)^{h-1}/i$ and sum. This proves the estimate uniformly in $r$.

Let $J$ be the length of the $k$th-largest cycle, zero if absent. Conditional on all lengths, put random labels in the cycle slots by a uniform permutation. This generates the correct conditional distribution because each labelled permutation with these lengths has the same number of slot representations. If $J=j>0$, assign the $k$ components of $\sigma$ to the largest $k$ cycles in any fixed order. There are $\lfloor j/m\rfloor$ disjoint trials. In each trial take a fresh run of slots of the required size from each cycle. One specified total ordering of the $m$ labels realizes $\sigma$, and relative orders on disjoint slot sets are independent. Thus the conditional avoidance probability is at most

$$
q^{\lfloor j/m\rfloor},\qquad q=1-1/m!.
$$

Since $\Pr(J=j)\le F_h(n,j)$, the avoiders with $J>r$ have probability at most

$$
\frac{5(2+H_n)^{h-1}}n \sum_{j>r} j q^{\lfloor j/m\rfloor}.
$$

Dividing by $D_n$ gives a bound tending to zero as $r\to\infty$, uniformly for $n\ge2$. This is what permits the cut-off to be removed at the end.

## 3. The leading contribution at a fixed cut-off

Keep $r$ fixed and call cycles of length greater than $r$ long. Permutations with fewer than $h$ long cycles have probability $o(D_n)$. For $h\ge2$ this follows from the bound on $F_{h-1}$. For $h=1$, use $n F_0(n,r)=\sum_{j=1}^{\min(n,r)}F_0(n-j,r)\to0$ by summability.

Let $L_h(N,r)$ be the probability that a permutation on $N$ letters has exactly $h$ cycles and all are long. For fixed $h,r$,

$$
L_h(N,r)\sim \frac{(\log N)^{h-1}}{N(h-1)!}.
$$

To see this first omit the length restriction. Inserting the largest label either starts a cycle or puts it after one of the old labels. Thus the probability generating function of the cycle count is

$$
\frac{x}{N}\prod_{j=1}^{N-1}(1+x/j).
$$

The coefficient of $x^h$ is at most $H_{N-1}^{h-1}/(N(h-1)!)$ and asymptotic to it. In expanding the harmonic power, repeated indices contribute at most $\binom{h-1}2\sum_{j\ge1}j^{-2}H_{N-1}^{h-3}$ when $h\ge3$, and contribute nothing for smaller $h$. Excluding lengths up to $r$ changes the count by lower order. Indeed, marking a $j$-cycle costs factor $1/j$ times the unrestricted probability of exactly $h-1$ cycles on $N-j$ labels. Sum over $j\le r$. When $h=1$ the exclusion is vacuous for large $N$. The same argument for any larger fixed cut-off shows that **the shortest of these $h$ long cycles tends to infinity in probability**, conditional on this event.

Fix $s$ small-cycle labels and a standardized residual permutation $\rho$ on them with every cycle of length at most $r$. Allow the actual set of labels to vary. The probability of this residual permutation and exactly $h$ long cycles is

$$
\frac1{s!} L_h(n-s,r)
$$

by choosing the $s$ labels and counting the remainder.

* If every cycle of $\rho$ avoids $\Gamma$, the whole permutation avoids $\sigma$. There are only $k-1$ remaining cycles, and one host cycle cannot create two components.
* Otherwise choose an occurrence of one component in $\rho$. With probability tending to one the long cycles can supply **all** other components, including the required interleaving of labels.

For the second assertion, realize the labels by ranking independent uniform real marks in $(0,1)$, placing the sorted residual marks according to $\rho$. This gives a uniform residual label set independently of the prescribed permutation on its ranks. Given the selected component's marks, assign each remaining letter of $\sigma$ a disjoint open interval of positive length consistent with the required total order. There is room even between two consecutive selected marks. Assign each remaining component to a distinct long cycle. In that cycle, disjoint runs of the component's length are independent trials to hit the prescribed intervals in cyclic order, each of strictly positive probability conditional on the residual marks. All long lengths tend to infinity in probability. Hence the conditional failure probability tends to zero, and bounded convergence removes the conditioning.

## 4. Summing the residual permutations

For each fixed $s$ the surviving constant after division by $D_n$ is the number of safe residual permutations on $s$ letters divided by $s!(h-1)!$. To justify summing, for $N=n-s\ge1$ the coefficient upper bound gives

$$
\frac{L_h(n-s,r)}{D_n}\le C_h\frac{n}{n-s}\le C_h(s+1)\qquad(n\ge2).
$$

At $N=0$ this probability is zero. The number of all possible residual permutations divided by $s!$ is $F_0(s,r)$. The series $\sum_s(s+1)F_0(s,r)$ converges since its generating function before the factor $s+1$ is the exponential of a polynomial. This proves domination.

A safe residual permutation is a set of cycles of sizes $j\le r$ from the $b_j$ choices. The exponential formula therefore gives the leading constant at fixed cut-off as

$$
\frac{1}{(h-1)!}\exp\left(\sum_{j=1}^r b_j/j!\right).
$$

The series converges as $r\to\infty$. Avoiding even one component has an exponentially decreasing probability on a uniform $j$-cycle by disjoint relative-order trials as in Section 2. For a singleton component $b_j=0$ for all $j$. The uniform tail estimate now removes the cut-off. Multiplying by $n! D_n$ proves the formula.

## Reproduction and scope

[Tail.lean](Tail.lean) proves the uniform finite harmonic estimate from the displayed conditioning inequalities and the all-short sum bound. It uses rational arithmetic. The distributional and limiting arguments, including the leading constant, are written proofs.

[verify.py](verify.py) checks the cycle-count recurrence bounds exactly for cut-offs through eight and sizes through fifty. It checks the sufficient avoidance condition by direct deletion for every pattern of sizes two through four on every host through size seven. For two transpositions it also checks the lower-bound count of permutations with at most one nonsingleton cycle. Dividing that count by $(n-1)!$ gives 2.8698, 2.7460 and 2.7210 at $n=20,100,1000$. These finite checks illustrate the limit and do not establish it.

```sh
lean -DwarningAsError=true Tail.lean
python3 verify.py
```

Use Lean 4.37.1 and Python 3.10 or later.
