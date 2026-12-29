# One recurrent point does not force equicontinuity

**Q386 · counterexample to [Goswami and Nagar, Problem 3.26](https://arxiv.org/pdf/2612.16640v1#page=18).** Even a dense orbit of Bohr-zero recurrent points can coexist with two different points that become arbitrarily close under iteration. We give an explicit rotation coding and describe exactly which points pass the return test. The construction uses standard almost automorphic dynamics. See also [Huang, Shao and Ye, Theorem 8.2.1 at order one](https://arxiv.org/pdf/1407.1179v1#page=79).

## Read a bit from a rotating point

On the circle modulo one let $\alpha=\sqrt2-1$. Read 1 on $[0,1/2)$ and 0 on $[1/2,1)$. For a phase $t$ write

$$
 c(t)_j=\mathbf{1}_{[0,1/2)}(t+j\alpha\bmod 1),\qquad j\in\mathbb Z.
$$

Let $T$ be the left shift, so $Tc(t)=c(t+\alpha)$. Use the orbit closure $X$ of $x=c(1/4)$ in the space of two-sided binary sequences with the product topology. A neighborhood can be specified by agreement on a finite window. The shift on this compact metric space is a homeomorphism.

For a first look, take the window from $-3$ to 3.

| Starting word | Bits in the window |
|---|---|
| $x$ | `1101011` |
| $T^{70}x$ and $T^{-70}x$ | `1101011` |
| $T^2x$, phase just above zero | `0101101` |
| $T^9x$, phase just below zero modulo one | `0100101` |

The last two rows differ only in the middle. Larger windows require better approximations to zero.

## Regular phases return

Call a phase regular if its integer orbit misses both cuts $0,1/2$. The phase $1/4$ is regular by irrationality. For any finite window at a regular $t$, all its sample points have a positive minimum distance $\delta$ to the cuts. Every $n$ with $\|n\alpha\|_{\mathbb R/\mathbb Z}<\delta$ preserves that window. This one-frequency set is Bohr-zero, in the convention of [Q385](../bohr-translates/README.md). In particular $x$ passes the return test.

## The system is minimal

Every finite word seen in $x$ is read on a nonempty open arc of starting phases. Irrational rotation has dense orbits, so integer translates of this arc cover the circle. Compactness gives a finite set of shifts such that from every starting phase one of those shifts lands in the arc. Consequently from every shift of $x$, one of these finitely many further shifts displays the word in the required window. The same holds in the closure, since a finite union of closed cylinders is closed. Every cylinder meeting $X$ meets the orbit of $x$, so every point of $X$ has dense orbit.

## The two boundary readings

Take phases on the orbit of $1/4$ tending to zero from the right and from the left. The corresponding words converge coordinate by coordinate to $y^+,y^-\in X$. At position zero they read 1 and 0, respectively. At every other position $j$ the phase $j\alpha$ avoids both cuts, so those bits agree.

The two words $T^n y^+$ and $T^n y^-$ differ only at $-n$. Thus for any fixed window they eventually agree as $n\to+\infty$. Applying $T^{-n}$ separates them again at position zero. This violates equicontinuity of the family of all integer powers at the accuracy of one central bit.

Neither boundary word passes the Bohr return test. For every nonzero $n$, exactly one of $n\alpha$ and $-n\alpha$ lies in the first semicircle. Thus at most one of $n,-n$ returns to the central bit. Every Bohr-zero set contains a nonzero opposite pair, by shrinking the frequency box to a symmetric one and applying the pigeonhole principle to the multiples of the frequency vector.

The same argument applies at the other cut and at any translated cut. This accounts for all remaining points. Any convergent sequence of orbit words has a subsequence whose phases converge. A regular limit phase determines a unique word. A singular phase hits a cut at exactly one index by irrationality, and taking a further subsequence on one side gives one of the two readings there. Both readings occur by density. Thus the return property need not extend from the orbit to its closure.

## Exact examples

Run `python3 -IB verify.py` and `python3 -IB independent.py` here. [The first program](verify.py) bounds every phase by integer square roots, checks windows of radii 1 through 100, and compares 2,000 opposite pairs. [The second](independent.py) brackets $\alpha$ between consecutive continued-fraction convergents and checks all 676 distinct positions used in those windows. The infinite statements follow from the arguments above.
