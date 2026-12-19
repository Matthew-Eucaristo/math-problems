# Extremal 321 centres in the remaining avoidance class

Michael Waite asks in [Question 6.1](https://arxiv.org/pdf/2612.28050#page=13) what more can be said about $\mathrm{Av}_n(4321,4231)$. Here is an exact enumeration of an extremal part of that class. It leaves the D-finiteness of the whole generating function open.

Call an entry a **centre** if it can play the middle role in a decreasing triple. Count each such entry once. This is the interior-point statistic in the boundary approach after complementing the permutation. See [Bean, Tannock and Ulfarsson, Section 4](https://www.intlpress.com/site/pub/files/_fulltext/journals/joc/2020/0011/0004/JOC-2020-0011-0004-a007.pdf) for the independent-set description of the complementary class.

* At length $n\ge1$ the sharp maximum is $\lfloor(n-1)/2\rfloor$ centres.
* At length $2k+1$, $k\ge1$, exactly **$2^{k-1}$** permutations attain the maximum. Their centres are precisely the fixed points in even positions, numbering positions and values from one.
* At odd lengths the top-degree terms of the enumerators by centres therefore contribute $x+x^3y/(1-2x^2y)$, where $x$ marks length and $y$ counts centres. For example, the two winners at length five are 52143 and 32541.

## Proof

Use zero-based indices and values below. The two forbidden patterns occur exactly when an inversion has two distinct entries strictly inside its rectangle. Inversion of a permutation exchanges the axes, preserving avoidance and centres.

Two centres in positional order must be increasing. Otherwise a larger predecessor of the first and a smaller successor of the second complete a 4321. They cannot be consecutive, since then a larger predecessor of the second and a smaller successor of the first enclose both. Apply the same spacing argument to the inverse. With $k$ centres, at least $2k+1$ positions are needed, including the two ends. At equality, positions and values of centres must both be $1,3,\ldots,2k-1$ in that order.

For any shorter permutation $q$, form

$$
E(q)=(q_0+2,1,0,q_1+2,q_2+2,\ldots).
$$

The new zero cannot be interior. The new 1 is interior only between the first and third positions. No old interior point can use the inserted entries as outer witnesses. Thus avoidance is preserved in both directions and exactly one centre is added. Starting at the singleton gives sharpness at odd sizes. Appending a largest entry gives the even cases.

Now let $p$ be extremal of odd length at least five. The entries at positions 1 and 3 are fixed centres. Hence $p_0>1$. If $p_0\ne2$ it must exceed 3 and the zero must be in position 2, or the first entry and zero would enclose both centres. Conversely $p_0=2$ and $p_2=0$ cannot coexist since position 3 needs a larger predecessor. Thus exactly one of $p,p^{-1}$ has zero at position 2. Remove positions 1 and 2 from that permutation and lower the remaining values by two. This uniquely recovers a shorter extremizer. Starting with the sole possibility 321 in one-based notation, each further step has two disjoint choices, $E$ and its inverse-permutation variant.

## Verification

Lean represents a length-$n$ permutation by a permutation of the naturals fixing every index from $n$ onward. These extra fixed entries cannot enter a decreasing pair. **Centres.maximum** and **Centres.attained** give sharpness. **Centres.count** counts the subtype of all extremizers via an explicit bijection with a Boolean choice and the previous subtype.

~~~sh
(cd problems/f3-forest-edge-indifference && lake env lean -DwarningAsError=true ../waite-extremal-centres/Centres.lean)
python3 problems/waite-extremal-centres/verify.py
~~~

The independent check inserts a maximum in all possible positions, testing triples to its right, and enumerates every avoider through length ten. It compares the entire odd extremal sets against the recursion. It also checks all four-position patterns in each of the 1,024 recursive outputs at length 23.
