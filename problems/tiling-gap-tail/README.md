# A uniform error bound by deleting one nonempty gap

In [§12, p. 32 of *Exact Tiling Probabilities for Arbitrary Cardinalities*](https://arxiv.org/pdf/2612.30438v1#page=32), Xu, Hu, Wang, Wang and Zhu ask whether truncation by the number of positive gaps can certify the next correction, uniformly in the number of prime divisors. **Yes.** For $m\ge2$ group the normalized positive sum (31) as
$$
 1+R_m=\sum_{j=0}^{J} C_j,\qquad C_0=1,\qquad C_1=L_m=L,
$$
where $J$ is the number of prime factors counted with multiplicity, and $C_j$ includes just the terms with exactly $j$ nonempty gaps. In this note $C_j$ is a number, distinct from the paper's counting polynomial. For $0\le r<J$ we obtain
$$
 C_{r+1}\le R_m-\sum_{j=1}^r C_j
 \le C_{r+1}\left(1+\frac{L}{r+2-L}\right).
$$
Thus the relative error of approximating the omitted mass by its first layer, measured against that layer, is at most $L/(r+2-L)\le1/(r+1)$. Relative to $R_m$ itself, the error from stopping at $r$ is at most
$$
 \frac{r+2}{r+2-L}\frac{L^r}{(r+1)!}.
$$
The estimate uses the CM sum. Its interpretation for all integer tiles uses the characterization cited by the paper.

## Deleting a gap

Let $m=\prod p^{a_p}$ and index possible gaps by $u=(p,i)$ with $1\le i\le a_p$. Put $d_u=m/p^{a_p-i+1}$ and $t_u=1/(p^{m-d_u}-1)$, so $L=\sum t_u$. Write $W(A)$ for the normalized mass of gap vectors with positive coordinates exactly on $A$.

Fix the other gap lengths. A gap of length $g$ has an alphabet of size $X=p^g$. Theorem 4.1 counts canonical sets as compatible gap functions on the selected-digit labels. Compatibility in (15) says that every pair of different labels has a prime where they agree on the gap words through their first differing selected digit. Replacing one gap function by the unique empty word can only add agreements. The resulting family is therefore still compatible.

Over a fixed reduced family there are at most $X^{d_u}$ choices for the deleted function by Proposition 4.2, since it is constant on each of $d_u$ forced fibers. There are at least $X$ choices since a constant word never destroys an agreement. The modulus grows by $X$, so the normalized weight acquires $X^{-m}$. Summing over $g\ge1$ gives, for $u\notin A$,
$$
 \frac{W(A)}{p^{m-1}-1}\le W(A\cup\{u\})\le t_u W(A).
$$
This compares neighboring supports using their **actual** weights. Even very small layers retain the same relative control.

## Summing the bounds

Count each support of size $j+1$ once for each way to delete a member. Then
$$
 (j+1)C_{j+1}\le\sum_{|A|=j}W(A)\sum_{u\notin A}t_u\le L C_j.
$$
In particular $C_j\le L^j/j!$. Also $m-d_u\ge\lceil m/2\rceil$ and $J\le m/2$ since $m\ge2^J\ge2J$. Hence
$$
 L\le\frac{m/2}{2^{\lceil m/2\rceil}-1}\le1.
$$
For the last inequality use $2^h\ge h+1$. Set $T=\sum_{j\ge r+2} C_j$. The recurrence gives $(r+2)T\le L(C_{r+1}+T)$ by summation. Rearrangement proves the first bound. Use $R_m\ge L$ for the second. The relative uncertainty tends to zero with $m$ even at fixed $r$.

## Example and checks

For $m=8$ the exact layers after the leading one are $3617/40005$, $41/24003$, and $1/120015$. Omitting the third after computing the second costs exactly $1/205$ of the second, below the certificate $L/(3-L)$.

Run `lean -DwarningAsError=true Tail.lean` with Lean 4.37.1. It checks the summation and uniform certificate for an arbitrary finite list satisfying the layer recurrence after clearing denominators. The deletion argument is written above. Run `python3 -I verify.py` for an independent enumeration at $m=2,4,6,8,9,10,12$. It enumerates compatible partitions of the fibers, sums each falling factorial over all positive lengths by geometric series, and checks both support inequalities and the tail certificates using exact fractions.
