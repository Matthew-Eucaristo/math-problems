# Moving the starting point preserves Bohr returns

**Q385 · direct consequence of a theorem in the source.** [Goswami and Nagar, Problem 3.25](https://arxiv.org/pdf/2612.16640v1#page=18) ask whether every point on the orbit of a Bohr-zero recurrent point has the same property. **Yes.** The distinction between the orbit and its closure is essential.

## What is the return condition?

Use a homeomorphism $T$ of a compact Hausdorff space $X$, as in §2.1. A set of integer times is Bohr-zero if it contains all $n$ for which finitely many angles $n\theta_j$ are simultaneously close to zero modulo one, with some fixed positive tolerance. This is [Definition 2.3](https://arxiv.org/pdf/2612.16640v1#page=6). A point $x$ passes the return condition if

$$
 N(x,U)=\{n\in\mathbb Z:T^n x\in U\}
$$

is Bohr-zero for every open neighborhood $U$ of $x$.

This uses the neighborhoods in Definition 3.18 and the two-sided times in the proof of Proposition 3.19. The printed display in Definition 3.18 uses natural numbers and omits the point after $T^n$. Taken literally a one-sided set cannot contain a two-sided Bohr neighborhood. Also the introduction says every open set, which would include the empty set. The convention above is consistent with the paper's characterization.

## Proof and example

For $m\in\mathbb Z$ and a neighborhood $U$ of $T^m x$, the open set $T^{-m}U$ contains $x$. Commuting the two powers gives

$$
 N(T^m x,U)=N(x,T^{-m}U).
$$

The right side is Bohr-zero. This is also [Theorem 3.21](https://arxiv.org/pdf/2612.16640v1#page=17) applied to the automorphism $T^m$. The equality works just as well if the return condition only asks for the nonnegative part of a Bohr neighborhood.

On the cycle of length seven, start at 0 and move the starting point to 2. A visit from 2 to the set $\{2,5\}$ happens at times 0 and 3 modulo seven. Pull that set back by two steps to $\{0,3\}$. Starting at zero now gives exactly the same calendar.

The orbit in §2.1 is $\{T^m x:m\in\mathbb Z\}$. Limit points outside this set need not pass the return condition, as [Q386](../bohr-coding/README.md) shows.

## When can one tolerance work for the whole orbit?

Here is a useful distinction. A finite list of orbit positions and neighborhoods always admits common Bohr return times, by combining the finite lists of angles. To do this uniformly along the entire orbit, specify a neighborhood $E$ of the diagonal in the orbit closure $Y$ squared. It describes the desired accuracy for each position.

For a Bohr-zero recurrent $x$, the following stronger requirement is equivalent to equicontinuity of $T$ on $Y$. For every $E$ there is a Bohr-zero set $P$ with

$$
 (T^m x,T^{m+n}x)\in E \qquad (m\in\mathbb Z,\ n\in P).
$$

If the action is equicontinuous, use the return condition at $x$ at a sufficiently fine accuracy, then apply all powers. Conversely take a closed symmetric entourage $B$ such that three successive $B$-steps stay in $E$. Obtain $P$ at accuracy $B$. By density and closedness, $T^n$ moves **every** point of $Y$ by at most $B$ for $n\in P$.

There is a finite set $F$ with $F+P=\mathbb Z$. Indeed the closure of the integer orbit of the finite angle vector is compact and is covered by translates of the chosen open box around zero by orbit points. Take a finite subcover. Uniform continuity of the finitely many $T^f$, $f\in F$, gives a single input accuracy making their images $B$-close. For $k=f+n$ with $n\in P$, move back from $T^k y$ to $T^f y$, across to $T^f z$ and then to $T^k z$. These three $B$-steps prove equicontinuity.

## Check

Run `python3 -IB verify.py`. [The program](verify.py) compares direct visits with iterated inverse images on every permutation of one through six points. It checks every starting point, translate and target subset containing the translated point. Finite permutations illustrate the identity. The general argument is the pullback proof above. No novelty is claimed for the orbit answer.
