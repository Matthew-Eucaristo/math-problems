# Rotate the blocks, then remove the last two drops

Kang, Kim, Kim and Seo ask for bijective proofs of Theorem 4.1 and Corollary 4.3 in [Remark 4.4, p. 11](https://arxiv.org/pdf/2612.03228v1#page=11). Here is a proposed proof by indexed rotations and reversible cancellations. It explains both subtractions in their formulas. A separate calculation at the end reduces their two double sums to single finite power sums. Whether either count has a simpler sum-free form remains open here.

An inversion sequence has $0\le e_i<i$. Exclude any three entries in increasing index order with values $a,b,c$ satisfying $b<a<c$, and any three equal entries. Let $n$ be the length, $m$ the number of distinct entries, and $t$ the first descent position minus the maximum entry minus one. Use a final sentinel $-1$ when finding that descent.

## From a sequence to a positive word

Take $m\ge1$, $m\le n\le2m$, $0\le t\le n-m$. Write

$$
r=n-m,\quad M=m+1,\quad s=r+1,\quad q=t+1.
$$

Use the established [bijection in §§2.2–2.3, pp. 3–4](https://arxiv.org/pdf/2612.03228v1#page=4), including the prepended step $(1,1)$. It gives exactly the nonnegative paths in height $y-x$ with $m$ UD steps, $r$ vertical steps, no adjacent vertical steps, first step $(1,1)$ and final height $t$. A UD step $(1+a,1-b)$ has two independent drops $a,b\ge0$. Vertical steps add one or subtract a positive integer.

Insert a north step at the very start, and a dummy $(1,1)$ at the very end. Group each UD step with the vertical step immediately before it, if any. Each block $(v,a,b)$ has increment $v-a-b\le1$, where $v=0$ means no vertical step. There are $M$ blocks, $s$ vertical steps and total increment $q$.

The result has strictly positive block-prefix sums and both drops of the last block are zero. Conversely, a positive word must start with $(1,0,0)$. Within every block the height is at least the smaller of its two endpoint heights. Delete the initial north and the last UD to recover the original path, keeping any vertical step that preceded that dummy UD. These operations are inverse.

For example, the four increments $1,1,-1,1$ with all drops zero give a positive word. Removing the added steps recovers
$(1,1),(0,1),(1,1),(0,-1),(1,1),(0,1)$, with heights $0,1,1,0,0,1$. Here $n=6$, $m=3$ and $t=1$.

## Count rotations with their starting places

For a word of total $q>0$ with increments at most one, let $S_i$ be the height after $i$ blocks and $b$ the minimum, including $S_0=0$. Exactly $q$ indexed rotations have strictly positive partial sums. Cut after the last visit to each of

$$
b,\ b+1,\ \ldots,\ b+q-1.
$$

Each level occurs before the end because upward jumps are at most one. After the last visit all later heights are strictly higher. Wrapped heights have gained $q$, so they too are higher. Conversely, a good cut at $i$ has all later heights strictly higher, so a minimum is attained by time $i$ and $S_i<b+q$. This recovers its level uniquely. [Rotation.lean](Rotation.lean) checks these statements.

Thus an unrestricted word with one of $q$ marked levels corresponds bijectively to a positive word with one of $M$ marked cuts. Rotate at the indicated last visit and record where the old origin went. Rotating back recovers the cut and its level, including for periodic words.

## The two missing drops

Fix $j$ south steps. In an unrestricted word choose the $s$ occupied vertical slots and then the $j$ south slots. Each south step costs two relative to a north step, plus a nonnegative extra drop. Let

$$
d=r-t-2j,\qquad W=2M+j.
$$

The $2M$ UD drops and $j$ extra south drops form a weak composition of $d$ in $W$ slots. Write $C_k(u)=\binom{k+u-1}{u}$ for their count in $k$ slots, zero for $u<0$. Use the common slot factor $B=\binom{M}{s}\binom{s}{j}$ throughout.

To require both final UD drops to vanish, mark any subset of the positive final drops with sign $(-1)^{\#\text{marks}}$. Toggle the first positive final drop if one exists. Only the desired words survive. For a specified subset of size $i$, erase one unit from each marked drop. This gives a positive word ending at $q+i$ with $d-i$ units. The inverse puts those units back in the last block. It keeps the last height $q>0$ and leaves all earlier heights unchanged.

Carry the marked cut along and apply the rotation bijection. After factoring out $B$, the signed count for the $M$-fold marked objects is

$$
q C_W(d)-2(q+1)C_W(d-1)+(q+2)C_W(d-2).
$$

There is a direct cancellation on these unrestricted objects. Keep the two distinguished composition slots fixed as the last two UD slots in the unrestricted order. The erased subset labels travel separately through the rotation. Of the $q+i$ level labels, use $q$ ordinary labels and one extra label per erased slot.

* For ordinary labels, toggle the first distinguished slot that either has a unit or is marked erased. On marking, remove a unit. On unmarking, put it back. This leaves $q C_{W-2}(d)$.
* For an extra label, leave its own erased slot marked and toggle the other slot in exactly the same way. That other slot must be empty and unmarked to survive. Either choice of the labeled slot has negative sign, leaving $-2C_{W-1}(d-1)$.

The labels and rotations give a signed bijection. To obtain an ordinary bijection after moving the negative terms to the other side, follow alternating cancellation pairs between the two descriptions, using the reversible erasure and rotation maps between them. Each path from an unmatched endpoint ends at another endpoint since the matchings are finite and have degree at most two.

Set $L=n+m-t-j-1$. Restoring the slot choices and the marked cut gives exactly [Theorem 4.1, p. 10](https://arxiv.org/pdf/2612.03228v1#page=10).

$$
M\,|IS^{(m)}_{n,t}|=
\binom{M}{s}\sum_{j=0}^{\lfloor(r-t)/2\rfloor}\binom{s}{j}
\left[(t+1)\binom{L}{r-t-2j}-2\binom{L}{r-t-2j-1}\right].
$$

## Forget the rank

Fix $j$ and put $D=r-2j$. As $t$ varies, the surviving ordinary label has $t+1$ possibilities, so encode it by splitting $t$ into two nonnegative parts. These restore two slots and give $C_W(D)$. For each negative choice, store $t$ in one new slot to get $C_W(D-1)$. Pair one negative copy with the positive compositions having positive last part, removing one unit there. The difference is

$$
C_{W-1}(D)-C_W(D-1)
=\binom{n+m-j}{2m+j}-\binom{n+m-j}{2m+j+1}.
$$

Multiplying by $B$, summing over $0\le j\le\lfloor r/2\rfloor$ and unmarking the cut gives Corollary 4.3. For $n=m=0$, the single empty object has rank zero and is counted separately.

## A single finite sum for each length count

Take $n\ge3$, $N=n+2$. Use all $2N$ complex roots $y$ of $y^{2N}=1$. Let $R_N(y)=\alpha^N+\beta^N$, where $\alpha,\beta$ are the two roots, counted with multiplicity, of

$$
u^2-(1+y)u-(1+y+y^{-1})=0.
$$

For a specified rank $0\le t\le\lfloor n/2\rfloor$, or for all ranks together, respectively choose

$$
Q_t(y)= y^{t+1}(t+1-2y)(1+y)^{N-t-4},
\qquad Q_{\mathrm{all}}(y)=y(1-y)(1+y)^{N-3}.
$$

The count **summed over all numbers of distinct entries** is

$$
\frac{1}{2N^2}\sum_{y^{2N}=1} Q(y) R_N(y).
$$

For lengths 0, 1 and 2 the rank polynomials are $1,1,1+z$. The power sum has only $2n+4$ terms, each determined by a quadratic and integer powers. For exact arithmetic one can use Laurent coefficients as in [verify.py](verify.py).

### Derivation

Let $z$ mark drops. A vertical slot has generating function $J=1+z^2/(1-z)$. For fixed $s$, the unrestricted drop enumerator is $(1-z)^{-2M}J^s$. The signed count above contributes the multiplier $F_t=z^{t+1}((t+1)(1-z)^2-2z(1-z))$ when taking the constant term after multiplying by $z^{-s}$. Summing over $t\ge0$ gives $F_{\mathrm{all}}=z(1-2z)$.

Write $A=(1-z)^{-2}$ and $B'=AJ/z$. Since $M=N-s$, the other factor in the constant term is

$$
\sum_{s=0}^{\lfloor N/2\rfloor}
\frac{1}{N-s}\binom{N-s}{s} A^{N-2s}(B')^s .
$$

The extra $s=0$ term contributes zero. This expression is the sum of the $N$th powers of the roots of $u^2-Au-B'=0$, divided by $N$. Indeed it is the coefficient of $v^N$ in $-\log(1-Av-B'v^2)$, by expanding and by factoring.

Substitute $z=y/(1+y)$ in the constant-term residue. The differential $dz/z$ becomes $dy/(y(1+y))$. The two roots become $(1+y)\alpha,(1+y)\beta$, and $F(1+y)^{N-1}$ becomes the stated $Q$. The Laurent polynomial $R_N$ has degrees between $-\lfloor N/2\rfloor$ and $N$, by its quadratic recurrence. Both $Q$ are polynomials of degree at most $N-1$. Averaging over the $2N$ roots of unity now retains just the constant term, proving the formula.

## Verification

Run `python3 -I -B verify.py` for all inversion sequences through length 9, unrestricted decorated words and rotations through length 7, and exact power-sum comparisons against both published formulas through length 60. Run `lean -DwarningAsError=true Rotation.lean` with Lean 4.37.1 for the indexed cut theorem. The path correspondence is cited above. The cancellation and power-sum arguments are written proofs.
