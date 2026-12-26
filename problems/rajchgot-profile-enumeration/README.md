# Counting both Rajchgot defects by a rank profile

[Dugan, Park and Selover, §3 after Definition 3.3, p. 5](https://arxiv.org/pdf/2612.29788v1#page=5) ask for enumeration with arbitrary defect parameters. The following recurrence computes the entire joint table in $2^n$ times a polynomial in $n$. For either **individual** defect up to a fixed bound $k$, a clipped recurrence takes polynomial time in $n$. These are exact enumerations by recurrence. They do not require the [joint denominator result](../rajchgot-denominator/README.md).

Let $I=\mathrm{raj}-\mathrm{inv}$ and $J=\mathrm{raj}-\mathrm{maj}$. Here $\mathrm{inv}$ counts inverted pairs, $\mathrm{maj}$ sums descent positions starting at one, and $\mathrm{raj}$ sums over positions the length of the suffix minus the length of a longest increasing subsequence starting at that position.

## The joint table

Write the current permutation on ranks $0,\ldots,m-1$. Keep its first rank $h$ (use $-1$ for the empty word), total number $A$ of adjacent ascents, both defects, and the profile

$$
f(t)=\text{maximum length of an increasing subsequence using ranks at least }t,
\qquad 0\le t\le m.
$$

Start with one empty permutation, $f=(0)$ and all three counts zero. From each occupied state try **every** $r=0,\ldots,m$. Prepend rank $r$, raising each old rank at least $r$ by one. Put $a=[r\le h]$. The new state has

$$
h'=r,\quad A'=A+a,\quad I'=I+m-r-f(r),\quad J'=J+A'-f(r),
$$

$$
f'(t)=
\begin{cases}
\max(f(t),1+f(r)) & t\le r,\\
f(t-1) & t>r.
\end{cases}
$$

Add the full multiplicity of the old state to the new state. After $n$ rounds sum multiplicities at each $(I,J)$, or over either coordinate to get the marginal counts.

**Why this counts exactly.** Deleting the new first rank and closing the gap recovers both the predecessor and the choice of $r$. Old comparisons are unchanged. In particular, writing the major index as the sum of descent counts in all suffixes shows that each old suffix contributes exactly what it did before. The new head contributes $m-f(r)$ to the Rajchgot index, $r$ inversions and $m-A'$ to the major index. This proves the cost formulas. Both costs are nonnegative. There are only $m-r$ eligible old letters, and each successive rise along a subsequence starting with the new head requires an ascent in a disjoint segment of the full permutation.

For $t\le r$, skip the head or use it and continue with old ranks at least $r$. For $t>r$ the head is ineligible and one undoes the rank shift. This proves the profile recurrence. Finally $f(m)=0$ and each successive drop of $f$ is either zero or one, since excluding one rank loses at most one term. Thus there are at most $2^m$ profiles and the other coordinates have polynomial range.

For example, prepending $r=1$ to $(2,0,1)$ gives $(1,3,0,2)$.

| Threshold | 0 | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|---:|
| Old profile | 2 | 1 | 1 | 0 | |
| New profile | 2 | 2 | 1 | 1 | 0 |

The two increments are $3-1-1=1$ and $2-1=1$. The profile includes eligible subsequences starting anywhere in the old word.

## Polynomial time for fixed marginal defects

Discard transitions that exceed the target budget $k$. Each of the following two computations can forget the other defect entirely.

**Counting by I.** Store $e(t)=m-t-f(t)$ capped at $k+1$, together with $I$. Start with $e=(0)$. The cost is $e(r)$. Before capping again, update by

$$
e'(t)=
\begin{cases}
\min(e(t)+1,r-t+e(r)) & t\le r,\\
e(t-1) & t>r.
\end{cases}
$$

This follows by subtraction in the profile recurrence. Every added quantity is nonnegative, so capping inputs commutes with capping the result. A clipped cost can only reject an already inadmissible step.

**Counting by J.** Store $d(t)=A+1-f(t)$ capped at $k+2$, the first rank and $J$. Start with $d=(1)$. Each increasing subsequence has length at most $A+1$, so $d$ is nonnegative. The cost is $c=d(r)+a-1$. For any retained transition the stored $d(r)$ is exact, since the cap gives cost at least $k+1$. Subtraction now gives

$$
d'(t)=
\begin{cases}
\min(d(t)+a,c) & t\le r,\\
d(t-1)+a & t>r.
\end{cases}
$$

Cap the output again. A clipped input outside rank $r$ only receives a nonnegative increment before any minimum, so this also gives the exact clipped profile.

The sequences $e$ and $d$ are respectively weakly decreasing and weakly increasing. A monotone sequence of length $m+1$ taking values from $0$ through $b$ is specified by at most $b$ cut locations, giving at most $(m+2)^b$ possibilities. Here $b=k+1$ or $k+2$. Each round thus uses polynomially many states and transitions at fixed $k$, even charging linear time to copy a profile. Multiplicities use at most $O(n\log(n+1))$ bits.

## Reproduce

From this directory, with Lean 4.37.1 and Python 3.10 or later, run

```sh
lean -DwarningAsError=true Profiles.lean
python3 verify.py
```

[Profiles.lean](Profiles.lean) proves the LIS bounds, the effect of rank insertion on the scores and profile, and equality of the two enumerations with multiplicities before grouping. It also proves the arithmetic identities for clipping. It uses the skip-or-take LIS recurrence and suffix cost definitions. The rank-code bijection, complexity analysis and identification of those costs with the indices are proved above.

[verify.py](verify.py) implements all three counts. It checks each against direct inversion, descent and subsequence computations on all 46,234 permutations of sizes zero through eight. Sample outputs for defect two follow.

| n | I = 2 | J = 2 |
|---:|---:|---:|
| 8 | 4,315 | 3,845 |
| 12 | 1,707,174 | 5,956,627 |
| 16 | 554,096,335 | 18,945,441,756 |
