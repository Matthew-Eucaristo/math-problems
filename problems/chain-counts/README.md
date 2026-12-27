# Counting equal increasing classes by their free slots

**Partial answer to Q182.** [Bouvel, Fertin and Vialette, page 36](https://arxiv.org/pdf/2612.05879v1#page=36) ask when efficient recognition extends to counting realizations of an increasing root. On permutations avoiding 132 or avoiding 213 the exact number of unordered equal-length partitions can be computed in polynomial time even with the number of classes as input. This gives a uniqueness test as well. For arbitrary permutations we also give a polynomial bound for each fixed number of classes.

Here $n=km$, with $k,m\ge1$. A chain is an increasing subsequence. Count partitions of the entries into $k$ chains of size $m$, ignoring the order of chains. The count is zero if $k$ does not divide $n$. The [earlier two-class argument](../two-chain-root-obstruction/README.md) gives a separate formula for $k=2$.

## A weight that avoids tracking every length

Give each chain its own set of $m$ numbered slots. An entry can use any unoccupied slot in its chain. Slot order is unrelated to the positions of entries. A chain of length $d\le m$ therefore has

$$w(d)=m(m-1)\cdots(m-d+1)$$

slot assignments. For a subword $A$ of length $s$, let $W_A(j)$ count unordered partitions into $j$ nonempty chains of lengths at most $m$, with one such assignment per chain. Each underlying partition contributes the product of its chain weights. Start at $W_{\varnothing}(0)=1$ and use zero for absent indices. We keep only $0\le j\le k$.

Append an entry larger than all entries of $A$. It can join any chain with a free slot. There are exactly $jm-s$ free slots, regardless of how lengths are distributed. Alternatively it starts a singleton with $m$ slot choices. Consequently

$$W_{A\oplus 1}(j)=(jm-s)W_A(j)+mW_A(j-1).$$

When $jm<s$ the first term is zero because $W_A(j)=0$. Deleting the new entry and its slot recovers the previous decorated partition, including whether the chain was new. This proves the count without an ordering factor.

If all entries of $B$ come later and are smaller than all of $A$, no chain can meet both. Thus for the skew sum

$$W_{A\ominus B}(j)=\sum_{i=0}^j W_A(i)W_B(j-i).$$

There is no choice of which chain names go to the left. The entries themselves identify the sides. Neither update can decrease the number of classes retained from a child, so discarding indices above $k$ is safe.

## Why these operations suffice

A permutation avoiding 132 has no triple of positions with values $a,b,c$ satisfying $a<c<b$. Cut at its largest entry and write $A\,n\,B$. If an entry of $A$ were smaller than one of $B$, those two entries and $n$ would form a 132. Hence the permutation is $(A\oplus1)\ominus B$ after standardizing the parts, and both parts still avoid 132. Apply the recursion from the leaves upward. This uses the same structural restriction as [Theorem 3.10, pages 22–23](https://arxiv.org/pdf/2612.05879v1#page=22) on recognition. Reversing positions and complementing values maps 213 to 132 and preserves the family of increasing subsets bijectively.

At the root, $k$ chains of capacity $m$ must all be full because $n=km$. Thus each underlying partition contributes exactly $(m!)^k$, and the answer is

$$\frac{W_\pi(k)}{(m!)^k}.$$

In particular one must **not** divide again by $k!$.

## Try four entries

Take $3412$ with $k=m=2$. Each half is a rising pair with weights 2 for one chain and 4 for two singletons. Across the central drop no chain can continue. To obtain two chains, use one from each half. The weight is $2\cdot2=4$, giving $4/(2!)^2=1$ partition. On $1234$ the last extension gives weight 12 at two chains, hence three partitions. On $2341$ the isolated last entry has no possible partner, so the weight at two chains vanishes.

## Cost and a second algorithm

There are $n$ maximum entries processed. Direct scans for maxima and comparisons across the cuts take $O(n^2)$ operations in total. Each convolution takes $O(k^2)$ arithmetic operations, for $O(n^2+nk^2)$ overall. The number of partitions of a subword is at most $n^n$ by giving each entry the index of its class minimum, and there are at most $m^n$ slot assignments. Thus the weights and intermediate products use $O(n\log(n+1))$ bits. Integer arithmetic, including the final exact division, has polynomial bit cost. The implementation uses a postorder stack so that deep trees are safe.

For **arbitrary** permutations and fixed $k$, scan from left to right. Create classes only in order of first use. For each class store the last value and current length. Append the next value to any compatible nonfull class or start the next class if fewer than $k$ exist. Add the multiplicities of transitions arriving at identical tuples. Each unordered partition has exactly one creation order. All terminal states are full by capacity. The total number of states per layer is at most $\sum_{j=0}^k(nm)^j$, giving $n^{O(k)}$ time. This extends the idea behind [the scan for fixed $k$ in Proposition 3.1](https://arxiv.org/pdf/2612.05879v1#page=16) to counting. The exponent depends on $k$.

The wider classification stays open here. For instance, in the 123-avoiding class and $m=2$, one needs the number of perfect matchings of the graph of increasing pairs. The free-slot recurrence above does not resolve that case. Uniqueness here refers only to a partition for the increasing pattern. It does not decide which other shuffle-root patterns may occur.

## Reproduce

Run from this directory with Lean 4.37.1 and Python 3.10 or later.

```sh
lean -DwarningAsError=true Weights.lean
python3 -I -B verify.py
```

In [verify.py](verify.py), `weighted(w,k)` uses the two recurrences and `general(w,k)` uses ordered creation. A third procedure removes the entire increasing chain containing the smallest free entry and recurses on the remainder. All three agree for every eligible divisor on every permutation in the union of the two classes through length eight. The last two are compared on the remaining permutations through length six. The Lean lemmas check the number of vacancies, the weighted extension sum for a partition and final saturation. The combinatorial bijections and runtime bounds are written arguments. These results have no claim of priority.
