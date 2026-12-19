# A bounded-shift criterion for few differences

[Joel Moreira and Akshat Mudgal, arXiv:2612.27646v1, Question 1.3, p. 3](https://arxiv.org/pdf/2612.27646v1#page=3) ask when $d^*(A-A)\le Kd^*(A)$ for an infinite set of integers and $K\ge1$. Here both densities are **upper** Banach densities, as in the question. The paper also studies lower density and popular differences.

## Answer in terms of intersections

The inequality holds **if and only if** the following condition holds for every finite set $H$ of offsets and every positive integer $m$.

Suppose the translates $A+h$ for $h\in H$ have room for one more translate with a new offset while keeping every point in at most $m$ members. Then there is a bound $R$ such that the following is possible for **every** finite list of test translates $A+f$ with nonnegative weights $w_f$.

Move the entire original family by a **single** integer $0\le t<R$. The total weight of intersecting pairs between the family and the tests can be made at most

$$
K m\sum_f w_f.
$$

An intersection with test $f$ counts $w_f$ once for each offset $h$ it meets, even when the intersection is infinite. Repeated tests can be combined by adding weights. The spare translate is used only in the depth condition. The shift bound must be chosen before seeing the tests or their weights.

This is a characterization by finite configurations of translates. It does not furnish a classification by progressions or Bohr sets, and testing intersection of two infinite translates can itself require infinite information. No positive-density hypothesis is needed.

## Proof

For $E\subseteq\mathbb Z$ put $p_E(N)=\max_x\sum_{i=0}^{N-1}1_E(x-i)$. Splitting an interval makes $p_E$ subadditive. Fekete's lemma gives the limit $d^*(E)$ of $p_E(N)/N$. Using both endpoints as in the paper replaces the numerator by $p_E(N+1)$ and gives the same limit.

For a fixed template $H$ define the weighted score with respect to $E$ by

$$
S_E(t)=\sum_{f}w_f\sum_{h\in H}1_E(f-t-h).
$$

Two estimates determine the exact threshold for moving the template.

* **Sufficient.** For $M>|H|d^*(E)$ choose $R$ with $|H|p_E(R)<RM$. Averaging over $0\le t<R$ gives mean score at most $|H|p_E(R)\sum w_f/R$. Some shift works.
* **Necessary.** Suppose some fixed $R$ always gives score at most $M\sum w_f$. Choose an interval of length $N$ attaining the peak. Use all points of that interval extended by $r=R+\max_{h\in H}|h|$ on each side as unit-weight tests, with the maximum taken as zero for the empty template. For each shift and each $h$, the translated interval still contains all peak hits. Hence $|H|p_E(N)\le M(N+2r)$. Letting $N$ grow gives $|H|d^*(E)\le M$.

Apply necessity with $E=A$ and shift zero to the enlarged template. This gives $(|H|+1)d^*(A)\le m$, hence $|H|d^*(A)<m$ even if the density is zero. The proposed density inequality now gives $|H|d^*(A-A)<Km$. Apply sufficiency to $E=A-A$. Its score counts exactly the intersections in the criterion.

Conversely, take $H=\{0,\ldots,N-1\}$, spare offset $N$, and $m=p_A(N)+1$. Necessity gives $N d^*(A-A)\le K(p_A(N)+1)$. Divide by $N$ and take the limit.

## Example

If $A$ consists of residues 0 and 1 modulo 5 then the difference set occupies three residues and the threshold is $K=3/2$. At $K=1$ take offsets 0 through 9, spare 10 and $m=5$. Test the five residues with unit weights. Every shift scores 30 against a budget of 25.

## Verification

`Shifts.question_1_3` proves both directions using the actual translate intersection relation. `Shifts.closed_limit` checks the paper's interval convention. The two score estimates are `Shifts.upper` and `Shifts.lower`.

```sh
(cd problems/f3-forest-edge-indifference && lake env lean -DwarningAsError=true ../bounded-shift-intersections/Shift.lean)
python3 problems/bounded-shift-intersections/verify.py
```

Python tests 247 periodic sets and 21,343 weighted templates through period seven using direct intersections. It finds strict failures below the sharp ratio in all 206 cases with ratio above one.
