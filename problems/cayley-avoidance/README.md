# Counting Cayley avoiders and pointing insertion gaps

[Sebastian Song, arXiv:2612.04388v1, §10](https://arxiv.org/pdf/2612.04388v1#page=20) asks five related questions. Below are a bounded pointing rule and a transfer representation. The latter is a coefficientwise solution with growing state space, with no claim that finite-state subsequence avoidance is new.

## Problem 10.5 — a uniform pointing rule

Yes. Let $m+\ell>0$. Delete all $k\ge1$ smallest letters and reduce the others by one. Fix a reduced avoider of length $r$. For each old position record how many new ones precede it. This gives a weakly increasing profile of length $r$ with entries in $[0,k]$. The profile uniquely recovers the insertion by taking successive differences, with endpoints 0 and $k$. A new occurrence of $1^m 2 1^\ell$ must use the new smallest letter for the repeated lower letter, so it exists exactly when some profile entry lies in $[m,k-\ell]$. The same criterion works if one of the exponents is zero.

Remove that forbidden interval from the chain and compress the remaining values to consecutive ranks starting at zero. There are $t+1$ ranks with $t=\min(k,m+\ell-1)$. Thus reconstruction amounts to a multiset of $t$ roots on the $r+1$ gaps. A profile entry is the cumulative multiplicity through the gap immediately before that position. Its inverse is successive differences with endpoints 0 and $t$. Splitting off terminal roots expresses this as the disjoint union of the paper's pointings of orders $0$ through $t$ on the old positions. All maps preserve position order, hence commute with order isomorphisms. Only pointings up to order $m+\ell-1$ are required.

In particular if $A_{n,j}$ counts avoiders of length $n$ on exactly $j$ letters, then $A_{0,0}=1$, the other empty cases vanish and for $n,j>0$,

$$
 A_{n,j}=\sum_{k=1}^n {n-k+\min(k,m+\ell-1)\choose n-k} A_{n-k,j-1}.
$$

This recovers the known equivalence across splits in Song’s Proposition 9.1 and Corollary 9.2. The pointing order is bounded independently of length.

There is also an explicit refined series for this family. Put $d=m+\ell-1$, $A_n=\sum_j A_{n,j}z^j$, $P_d(x)=\sum_{i=1}^d x^i/i!$ and $F=\sum_{n\ge0}A_n x^n/n!$. Subtract consecutive rows of the insertion recurrence. For a fixed reduced length $r$, the binomial weight in row $n$ is $\binom{\min(n,r+d)}{r}$. For $r=n$ the new term in row $n+1$ is $z A_n$ if $d=0$ and $z(n+1) A_n$ otherwise. In the latter case the extra $nz A_n$ belongs to the $i=1$ summand when $n>0$. For $r<n$ the terms with $n\ge r+d$ cancel and the others have weight difference $\binom{n}{r-1}$, taken as zero for $r=0$. Thus

$$
A_{n+1}-A_n=z\left(A_n+\sum_{i=1}^{\min(n,d)}\binom ni A_{n+1-i}\right)-[n=0].
$$

Consequently $(1-zP_d)F'=(1+z)F-1$ with $F(0)=1$. Solving this linear equation in formal series gives

$$
F(x,z)=\frac{1+z\exp\left((1+z)\int_0^x\frac{dt}{1-zP_d(t)}\right)}{1+z}.
$$

## Question 10.1 and Problems 10.2–10.4 — transfer equations

Use a fixed ordered alphabet of size $k$ (zero-based in the code). For each increasing embedding of the pattern's alphabet, retain the suffix of that concrete pattern still needed after greedy subsequence matching. Start with full patterns and with every letter marked missing. An edge labeled $a$ drops a leading $a$ from every matching suffix and clears its missing flag. Reject completed patterns. For primitive words remember the last letter and disallow repeating it, and require positive length. A state accepts if no letters are missing and no pattern is completed. Matching the earliest available letter loses no possible completion, as proved by `residual`.

For a state $s$ let $F_s$ be the ordered species of accepted continuations. It is the disjoint union of an empty object if accepting and, for each legal letter transition, a first position followed by $F_{s'}$. This determines all species by length induction. Let $T_{p,k}$ count the labeled edges between states, $u$ select the initial state and $v$ be the acceptance column. At fixed alphabet the state space is finite, bounded for an ordinary pattern of length four with maximum $h$ by $2^k5^{\binom{k}{h}}$. The explicit exponential series, with $z$ tracking maximum, is

$$
 C_p(x,z)=\sum_{k\ge0} z^k u\exp(xT_{p,k})v .
$$

Each coefficient of degree $n$ uses only $k\le n$, so $z=1$ is legitimate. For primitive words replace the matrix by the last-letter version and subtract the empty contribution. No computation of a preceding avoider list is needed.

* **10.1.** This computes the refinement. At each fixed $k$ comparison of two series terminates by Cayley–Hamilton on the block diagonal matrix. A uniform stopping bound over all $k$ is not supplied, so the unrestricted equivalence decision remains open here.
* **10.2.** For $i<j$ the initial suffixes are respectively $iijj$, $ijji$ and $ijij$. The first counts for lengths zero through six are $(1,1,3,13,74,520,4340)$, $(1,1,3,13,74,520,4338)$ and $(1,1,3,13,74,520,4337)$.
* **10.3.** Use the primitive transfer with $ijij$. Collapsing a run cannot destroy a 1212 occurrence since consecutive matched letters differ. Conversely every occurrence lifts under expansion. Thus for positive $n$ the ordinary count at maximum $k$ is the sum over primitive lengths $r$ of their counts times $\binom{n-1}{r-1}$, by choosing run boundaries. This is (25) coefficientwise. In Lean, `binomial n f` adds the entries of the nth Pascal row weighted by `f`, recursively adding the transforms of `f` and its one-step shift. After reading a letter, repeating it leaves every residual unchanged for a pattern without flat steps. Splitting off this one transition proves the transform by induction for all such patterns. This question overlaps 10.2.
* **10.4.** For maximum three take all ordered triples $i<j<h$ and substitute into the given pattern. For maximum four use all ordered quadruples. The matrix formula applies to every one of these patterns. It does not yield a closed elementary expression, a bounded-size system across all alphabets, or a structural proof of the eight-pattern equivalence.

## Verification scope

Run `lean -DwarningAsError=true Transfer.lean`, `lean -DwarningAsError=true Gaps.lean` and `python3 verify.py` (Python 3.10+). Lean 4.37.1 proves the transfer counts the direct filter on a duplicate-free enumeration of all words of the prescribed length and alphabet. The filter checks surjectivity, optionally forbids flat steps, and tests ordered subsequences by all pair comparisons. Completed patterns are absorbing failures in Lean. The theorem `runs1212` checks the run transform on those same coefficients for every alphabet and positive length. The second file proves `gap_rule`, a bijection between safe gap multiplicities and unrestricted root multisets of the reduced size. Identifying the gap condition with new occurrences in a word, the species interpretation and the series algebra are written arguments. The independent Python test checks all 75 patterns up to length six and the run transform in that range, plus the insertion and Pascal recurrences through length six for splits with one to five lower letters. No peer review is claimed.
