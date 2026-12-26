# Middle moves and the delay between two periodic tails

In normal play subtract one of $0<x<y<z$ from a nonnegative heap whenever legal. Its Grundy value $g(n)$ is the least nonnegative integer missing from the option labels. Write $H$ for the heaps with value 2 or 3, called high. The losing positions have value 0.

[Richard M. Low, `9](https://arxiv.org/pdf/2612.36820v1#page=13) asks whether high middle-move edges can occur indefinitely and asks for sharper preperiod bounds. We give partial results on both. Let $\mu$ and $\mu_G$ be the least starting indices of the periodic parts of the losing indicator and the full Grundy word. The two words have the same least eventual period $q$ by [Low, Theorem 1.1](https://arxiv.org/pdf/2612.36820v1#page=2).

- No purely periodic game has a high middle-move edge, even once. This also excludes all additive triples $z=x+y$, directly.
- Even with a transient, no such edge survives in the tail if $q$ divides $x+z$ or $y+z$, or if $\mu+q\le z$.
- If $q$ divides $x+y$ or $x+z$, then $\mu_G-\mu\le x+y$.
- Without that restriction, the coefficient of any uniform bound $\mu_G-\mu\le C z+O(1)$ must be at least $20501/8220>2.494$. The existence of a uniform linear bound is still open here.

## Q038. When can an edge first appear?

Suppose $m,m+y$ are both high. A high heap has a zero option and a one option, leaving at most one high option. By smallest-move pairing a value is 1 exactly when subtracting $x$ is legal and gives 0.

At $m+y$ the $x$-option must therefore be 1 and the $z$-option 0. The heap $m-x$ exists since $m$ is high. It cannot be 0 by pairing, and cannot be 1 since it is reachable from the 1 at $m+y-x$. Thus it is high. This is the forced step of [Low, Lemma 4.1](https://arxiv.org/pdf/2612.36820v1#page=6).

Now the $y,z$ options of $m$ are both legal and have labels 0 and 1 in some order. The heap $m-z$ is reachable by subtracting $y$ from the zero at $m+y-z$, so it is 1. We obtain

$$
g(m-z)=1,\qquad m\ge x+z,\qquad m+y\ge x+y+z .
$$

For $z=x+y$, the $z$-option of $m+y$ is $m-x$, already shown high, a contradiction. In general the bound is attained. For $(1,4,10)$ the labels through heap 15 are `0101201012323013`. Heaps 11 and 15 give a high edge.

**The tail test.** By pairing, high membership is determined by whether $n$ or $n-x$ is losing. It repeats with shift $q$ from $\mu+x$. If an edge persists arbitrarily late we may move its lower endpoint back to $[\mu+x,\mu+x+q-1]$. This contradicts the onset bound if $\mu+q\le z$.

There are also two obstructions independent of the size of $\mu$. Take a sufficiently late edge.

1. If $q\mid y+z$, then $m-z$ and $m+y$ have the same label, impossible.
2. If $q\mid x+z$, then $m+z$ is high since $m-x$ is high. Now $m$ has two high successors, $m+y$ and $m+z$. [Low, Corollary 6.2](https://arxiv.org/pdf/2612.36820v1#page=10) requires distinct successors of values 0 and 1, leaving room for at most one high successor.

**All purely periodic triples.** If $\mu_G=0$, one can reduce $m$ modulo $q$ all the way to $[0,q-1]$. Hence $q\le x+z$ alone excludes an edge. For nonadditive purely periodic games [Manabe, Tables 1 and 2](https://arxiv.org/pdf/2609.05358v3#page=4) give either $q\le x+z$ or $q=y+z$. In using the tables, first divide by the common gcd. Dilation repeats every label in blocks and scales both periods and preperiods by that gcd. In the [smallest-move-one table](https://arxiv.org/pdf/2609.05358v3#page=5) the row $c=b+1$ is additive and has already been handled. In a purely periodic game even one edge repeats forever, so the tail obstructions suffice.

We explain the dependency on pure periodicity because the classification does not give the general eventual period when there is a transient. For example the case $q=x+y$ with $\mu+q>z$ and positive Grundy preperiod is not excluded by these arguments.

## Q039. A shorter reconstruction under two period conditions

Assume $q\mid x+s$ for $s=y$ or $s=z$ and take $n\ge\mu+x+y$. The high indicators at $n,n-x,n-y$ are periodic in $n$ from here. Low labels are already determined by the losing indicator. For a high $n$ there are two cases.

- If $n-x$ is low, $g(n)=2+[n-y\in H]$. Indeed a high $y$-option forces 3 by [Theorem 6.3](https://arxiv.org/pdf/2612.36820v1#page=10), a high $z$-option forces 2 by [Corollary 5.2](https://arxiv.org/pdf/2612.36820v1#page=9), and no high option means 2.
- If $n-x$ is high, $n+s$ is high too, because it differs from $n-x$ by a multiple of $q$ and both positions lie in the periodic high indicator. Apply the same orientation rules **at the successor**. For $s=y$ the lower label $g(n)$ is 2. For $s=z$ it is 3.

This reconstructs $g(n)$ by a rule invariant under the period shift, giving $\mu_G\le\mu+x+y$. The argument leaves the case in which only $y+z$ is a multiple of $q$ untreated.

## A lower bound that scales

Here are exact certificates, with heaps indexed from zero. The first row is a maximizer of the ratio in the search through $z=250$. The others come from a separate parameter search.

| Moves | Least period | $\mu_G$ | $\mu$ | Difference |
| --- | --- | --- | --- | --- |
| 99, 204, 220 | 424 | 7640 | 7139 | 501 |
| 115, 236, 252 | 488 | 9893 | 9312 | 581 |
| 419, 844, 860 | 1704 | 107420 | 105319 | 2101 |
| 4099, 8204, 8220 | 16424 | 9534890 | 9514389 | 20501 |

To see why one row constrains a uniform bound, multiply all moves by any positive integer $d$. Each of the $d$ heaps $dt,\ldots,dt+d-1$ has the same options after division and rounding down, so its label is $g(t)$ by induction. A period shift for the original sequence scales by $d$, and the last mismatch with that shift moves from $j$ to $dj+d-1$. This scales each least preperiod exactly. In fact, for **any** eventual period $P$, the last mismatch with shift $P$ plus one gives the least preperiod, or zero if there is no mismatch. The word repeats from that index, and its eventual least period divides $P$, so all rotations by that least period already agree throughout the repeated block.

Apply the putative bound to dilations of the last row and let $d$ grow. This gives $C\ge20501/8220$ for unrestricted triples. Dilation alone gives no such asymptotic conclusion for primitive triples.

**Experimental direction.** For $x=16k+3,\ y=2x+6,\ z=2x+22$, the values tested at $k=7,8,12,16,26,32,64,128,256$ satisfy

$$
q=y+z,\qquad \mu=144k^2+301k+149,\qquad \mu_G-\mu=5x+6 .
$$

A general proof of those identities for all large $k$ would raise the lower bound to $5/2$. These are finite observations. In particular large individual preperiods alone say little about the growth of their difference. The [four-move families](https://arxiv.org/abs/2611.28065v2) involve another legal move.

## Independent checks

Run `python3 -I -B verify.py`. The [Python program](verify.py) enumerates full consecutive states in each of 9,880 games through $z=40$. For the larger certificates it computes four bit planes in blocks of width $x$. Each heap is assigned to the first absent option plane. It compares all positions through a full repeated state of length $z$, checks the last mismatch separately for both words, and tests every rotation of the claimed losing period.

For the wider search compile [scan.cpp](scan.cpp) with `g++ -O3 -std=c++17 scan.cpp -o scan` and run `./scan 250`. It evaluates one heap at a time. It samples states, always including every $z$th complete state, and compares all $z$ labels before accepting a repeat. The sampling determines only which period multiple is found. Checking an entire such block with its preceding $y$ values covers the circular boundary as well. The program stops with a nonzero exit if a state limit is exceeded.

Among 2,573,000 triples with $z\le250$, 1,060,815 have positive Grundy preperiod. No repeated block contained a high middle-move edge. [Low, `9](https://arxiv.org/pdf/2612.36820v1#page=13) reports a computation through 75 for the paper's assertions. The wider search here cannot settle either unrestricted question. These proofs are written and the finite checks executable. No full formalization or priority claim is made.
