# The Dyck exchange gap is n by the theorem of Chen and Peres

**Previously solved.** [Najmias and Tetali, Section 6(2), p. 16](https://arxiv.org/pdf/2612.13484v1#page=16) ask whether the unnormalized exchange Laplacian has gap $n$ for every $n\ge2$. **Yes.** This follows from [Yiming Chen and Yuval Peres, *Cutoff for random transpositions on Dyck paths*, Theorem 1.2, p. 2](https://arxiv.org/pdf/2612.20487v1#page=2). The later paper gives the lower bound in unnormalized form in [equation (75), p. 25](https://arxiv.org/pdf/2612.20487v1#page=25) and discusses equality in [Section 6.6](https://arxiv.org/pdf/2612.20487v1#page=30). This note translates conventions and provides finite checks.

## Two different proposal rules

A Dyck word has $n$ up and $n$ down steps and all prefix heights nonnegative. Distinct words $x,y$ are adjacent if a single exchange relates them. Write

$$
(L_n f)(x)=\sum_{y\sim x}(f(x)-f(y)).
$$

Every neighbor differs in exactly two positions, so the unordered pair producing it is unique.

1. [Najmias and Tetali, equation (1)](https://arxiv.org/pdf/2612.13484v1#page=2) choose a uniformly random unordered pair of distinct positions. Their chain satisfies $I-P_n=L_n/\binom{2n}{2}$.
2. [Chen and Peres, p. 1](https://arxiv.org/pdf/2612.20487v1#page=1) draw two positions independently with replacement. The two possible orders both give the same neighbor. Its probability is $2/(2n)^2$, so $I-K_n=L_n/(2n^2)$.

In both rules illegal exchanges and proposals leaving the word unchanged contribute zero to the Laplacian. Chen and Peres prove that the smallest positive eigenvalue of $I-K_n$ equals $1/(2n)$. Thus

$$
\operatorname{gap}(L_n)=2n^2\cdot\frac1{2n}=n,\qquad
\operatorname{gap}(I-P_n)=\frac1{2n-1}.
$$

The eigenspace is unchanged under the positive rescaling. Writing $\omega_i=1$ for an up-step and $-1$ for a down-step, the two spanning functions are $(\omega_2-\omega_3)/2$ and $(\omega_{2n-2}-\omega_{2n-1})/2$. The dimension is one at $n=2$ and two thereafter. For $n=2$, the words UUDD and UDUD form one edge, with unnormalized gap 2. The two normalized gaps are respectively $1/3$ and $1/4$.

## Independent finite verification

Run `python3 -I -B verify.py`. For $2\le n\le7$ this enumerates the paths using the positions of the up-steps, builds the Laplacian from Hamming distances, and independently executes both proposal rules using prefix heights. It verifies both matrix identities entry by entry and the two eigenvector equations with integers.

Through $n=6$ the script also checks the lower bound and multiplicity by fraction-free symmetric elimination. With $N$ paths and $J$ the all-ones matrix, test

$$
N(L_n-nI)+nJ.
$$

This matrix vanishes on constants and restricts to $N(L_n-nI)$ on the orthogonal complement. A positive pivot contributes one positive direction, leaving a positive multiple of the Schur complement. Each zero pivot must have a zero remaining row. The nullity is therefore one plus the gap multiplicity if the lower bound is attained. The exact checks give nullities 2, 3, 3, 3, 3 at orders 2 through 6. The general theorem is credited to Chen and Peres. No new spectral theorem or formal verification is claimed.
