# A semilinear automaton gives no extra power for impartial octal outcomes

Liang, [Problem 8.1, p.19](https://arxiv.org/pdf/2612.33204v1#page=19) and [Problem 8.2, p.20](https://arxiv.org/pdf/2612.33204v1#page=20), asks about the boundary between regular and semilinear automaton recognition. In the **impartial sector** there is an exact answer, including two six-pair blocks that look partizan. This does not decide periodicity for those blocks.

Use normal play and the paper's unary heaps with separators. Let $g(h)$ be the Sprague–Grundy value of one heap, with $g(0)=0$ representing an absent heap. Assume moves replace one heap by at most two smaller heaps. We prove equivalence of the following.

1. The P-position language is recognized by a semilinear automaton (SPA).
2. The sequence $g(1),g(2),\ldots$ is ultimately periodic.
3. A deterministic finite automaton recognizes the outcome.

The same conclusion follows if an SPA recognizes the complementary N language, since the fixed-arity semilinear relations used below are closed under complement. We do not assume that arbitrary SPA languages are closed under complement.

## Why the values must be bounded

For every fixed number $k$ of heaps, the set of size tuples with xor zero is semilinear if the P language has an SPA. To see this, tag each transition of an accepting path by the heap block being scanned, checking separators in finite control. Transition count vectors of these paths form a semilinear set by the Parikh theorem for regular languages. The accumulated integer weights and the block sizes are linear functions of the counts. Impose the semilinear weight test and project. Here and below we use the standard equivalence of semilinear sets with Presburger-definable sets. Absent heaps are allowed by a finite case split over the zero coordinates. If the input convention sorts heaps, impose that order and then take the finite union over all permutations of the coordinates.

Suppose $g$ is unbounded. **Every** nonnegative integer occurs as the xor of a pair of heap values. Indeed choose a heap of strictly larger value. By the least-excluded-value rule, a move attains the desired integer. Pad its result to two heaps with zeros.

For each xor value take its lexicographically first pair of indices. Equality of two pair values is the xor-zero relation for four heaps, so the set $R$ of these representatives is Presburger-definable. It is infinite and semilinear, hence contains a ray $r_i=r_0+i d$ with nonzero direction. Write $x_i$ for the xor represented by $r_i$. These values are all distinct.

Define $F(a,b,c)$ as the representative pair for $x_a\oplus x_b\oplus x_c$, where $\oplus$ means bitwise xor. The graph of $F$ is semilinear. Use the eight-heap xor-zero relation on $r_a,r_b,r_c$ and an output pair in $R$. No definability of the numerical sequence $x_i$ itself is needed.

### Three input coordinates cannot fit

Write this graph as a finite union of linear sets, each a base plus nonnegative integer combinations of its generators. Some piece has three generators whose **input** columns are linearly independent over the rationals. Otherwise the projections lie in finitely many affine planes and cannot cover all of $\mathbb N^3$. Each plane covers at most $(N+1)^2$ points of $[0,N]^3$ by solving for one coordinate.

Keep only those three generators. Let their input matrix be $A$ of size $3\times3$ and output matrix $B$ of size $2\times3$. With fixed base $(u,v)$,

$$
F(u+Aq)=v+Bq\qquad(q\in\mathbb N^3).
$$

Choose a nonzero integer vector $z$ in the kernel of $B$. Then $w=Az\ne0$. Relabel the input variables so $w_1\ne0$. After multiplying $z$ by $|\det A|$ and updating $w$, there is an integer vector $y$ with $Ay=(w_1,0,0)$, by the adjugate formula. Choose $q$ so large coordinatewise that $q,q+z,q+y,q+y+z$ are nonnegative.

Write $(a,b,c)=u+Aq$ and $(i,j,k)=w$. The output does not change when adding $z$ to either $q$ or $q+y$. Translating the two equalities into xor gives

$$
\begin{aligned}
x_a\oplus x_b\oplus x_c &= x_{a+i}\oplus x_{b+j}\oplus x_{c+k},\\
x_{a+i}\oplus x_b\oplus x_c &= x_{a+2i}\oplus x_{b+j}\oplus x_{c+k}.
\end{aligned}
$$

Cancel to get $x_a=x_{a+2i}$, impossible because $i\ne0$. Thus the sequence is bounded.

## From boundedness to finite control

For each attained value fix one witnessing heap. The two-heap xor-zero relation with that witness fixed describes exactly its fiber. A semilinear subset of the naturals is ultimately periodic. Finitely many such fibers give one eventual period by taking a common multiple. In the other direction, a finite automaton tracks heap length up to the periodic tail, then modulo the period, accumulating the finite xor at separators. A DFA is an SPA with zero weights.

## The two triangular blocks in Problem 8.1

* The six distinct pairs among 0.6, 0.61, 0.62 and 0.63 all reduce to impartial 0.6.
* The six distinct pairs among 0.64, 0.65, 0.66 and 0.67 all reduce to impartial 0.64.

A one-token heap is inert. The optional whole take of two can be replaced by removing one and leaving a singleton. An optional reduction $h\mapsto h-2$ for $h>2$ is already available by removing one and splitting into $1,h-2$. These moves have identical results after erasing inert heaps. This rules out a mixed budget in every pair, since an impartial heap cannot always win for just one named player. Alternative (ii) holds precisely for an ultimately periodic reduced sequence. Otherwise alternative (iii) holds and even SPA recognition fails.

The finite check through size 1024 finds respectively 31 and 94 distinct single-heap values. Neither interval of sizes 513 through 1024 has any period up to 256. This does not decide eventual periodicity.

## Verification

Run `python3 -I verify.py` for the reductions and finite period exclusions. Run `lean Collision.lean` for the xor cancellation and injectivity contradiction on the four points, plus the shift placing them in a nonnegative orthant. The semilinear representation, matrix and automaton arguments are in the proof above.
