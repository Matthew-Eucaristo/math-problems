# A marked-partition bijection for both signs in Theorem 7

[William J. Keith, arXiv:2612.09320v1, §5, p. 19](https://arxiv.org/pdf/2612.09320v1#page=19) asks for a bijective or one-to-mex proof. Here is one for both identities in [Theorem 7 and Corollary 2](https://arxiv.org/pdf/2612.09320v1#page=5). The paper already proves the identities analytically. See also [Baruah, Bhoria, Eyyunni and Maji](https://arxiv.org/abs/2110.08108) on the parity refinement and [Ballantine and Merca](https://www.mat.univie.ac.at/~slc/wpapers/FPSAC2020/30-Ballantine.pdf) on the staircase construction for colored partitions.

## What the map preserves

For a partition $p$ of $n$ let $m$ be its least missing positive part. Give it a mark $j$ with $0\le j<m$. The map produces an ordered pair $(A,B)$ of partitions into distinct parts, of total size $n$, satisfying

$$
|A|-|B|=2j+1-m.
$$

Here the bars count parts. Thus odd mex gives even total length, and even mex gives odd total length. The signed difference retains the precise mark when the underlying partition is recovered. Each component may be empty.

## Construction

Fix $n$. Let $G_d$ be the ordered pairs of length difference $d\ge0$ and $L_d$ the partitions with $m>d$ and $m\equiv d+1\pmod 2$. Partitions with $m>d$ split into $L_d$ and $L_{d+1}$. Here is a different split of exactly the same objects into $G_d$ and $G_{d+1}$.

1. Delete one copy of each part from $1$ through $d$. Sort what remains in increasing order with repetitions, padding on the left with zeros to length $N=n+d+1$.
2. Add $0,1,\ldots,N-1$ to the entries in order. Call the resulting set $S$. Its size is $N$ and its sum is $n(n+1)/2+nd+n$.
3. Above position $n$, read occupied positions as $A=\{s-n:s\in S,\ s>n\}$. At and below $n$, read missing positions as $B'=\{n-s:0\le s\le n,\ s\notin S\}$. Then $|A|-|B'|=d$ and the sums of their parts add to $n$. Delete zero from $B'$ if present. The result lies in $G_{d+1}$ if zero was deleted and in $G_d$ otherwise.

In reverse, the length difference tells whether to reinsert zero. Fill the low positions except the indicated holes and mark the high positions specified by $A$. Subtract consecutive offsets from the sorted positions. The entries are nonnegative and weakly increasing because the positions were strictly increasing. Discard the padding and restore the staircase.

We now have $L_d\sqcup L_{d+1}\simeq G_d\sqcup G_{d+1}$. Descend from $d>n$, where both sides are empty. With $L_{d+1}\simeq G_{d+1}$ already in hand, cancel the matching summands. Explicitly, start in $L_d$ and use the three steps. If the output belongs to $G_{d+1}$, take it back to $L_{d+1}$ by the previously constructed inverse and repeat the steps at the **same** $d$. The chain cannot revisit a state because every step is injective and the initial state has no predecessor. Finiteness forces an exit in $G_d$. Reversing the chain supplies the inverse.

For a mark $j$ use $d=|2j+1-m|$, then exchange the two colors when $2j+1-m<0$. Conversely the signed length difference specifies the orientation and the absolute value specifies the lane $L_d$. After recovering $p$, the displayed equation gives the unique mark.

## From colors to Keith's signs

Orient unequal unordered pairs by putting the smallest part occurring just once in the first color. Let $V_0,V_1$ count these representatives according as the number of singly occurring sizes is even or odd. This parity equals total length parity because common parts contribute twice. Let $D$ count equal pairs.

The odd-mex marks split into $D+2V_0$ objects and the even-mex marks into $2V_1$. The two unordered counts are $D+V_0+V_1$ and $V_0+V_1$. Consequently the two differences are $V_0-V_1$ and $V_1-V_0$. For the first single size $k$, smaller sizes can occur in both colors or neither, $k$ contributes $-q^k$, and larger sizes can occur independently in each color with sign $-1$. This gives exactly the signed product in Theorem 7.

At $n=6$ the odd-mex count is 10 and there are 12 unordered pairs, giving $-2$.

## Verification

`Mex.lean` constructs `Marked.correspondence` on ordinary Mathlib partitions, with explicit finite cancellation by removing one common slot at a time. `Marked.preserve` proves the signed refinement. `Marked.oddMex` and `Marked.evenMex` implement the two bijections after moving the negative terms across the equality. `Marked.theorem7` proves both signed coefficient identities for every $n$. The passage to formal series is their coefficient interpretation.

```sh
(cd problems/f3-forest-edge-indifference && lake env lean -DwarningAsError=true ../mex-color-bijection/Mex.lean)
python3 problems/mex-color-bijection/verify.py
```

The Python implementation follows cancellation chains directly. For sizes 0 through 26 it matches all 30,634 marked partitions with independently enumerated ordered pairs, traverses 11,407 cancellation steps and checks both signed identities.
