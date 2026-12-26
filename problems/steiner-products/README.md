# Twisting the Fano planes of a Steiner product

[Gionfriddo and Voloshin, Problems 4 and 5](https://arxiv.org/pdf/2612.30869v1#page=10) concern the set $\Omega$ of attainable numbers of colors when every triple must have exactly two colors. A Steiner triple system has exactly one triple through every pair. We give a construction that translates the whole set, an equality theorem for products, and a finite counting formula for arbitrary factors. The general criterion takes the two multiplication tables as input. Its running time can be exponential.

## Four triples over each old triple

Add one point $\infty$. Replace each old point $x$ by two points $x_0,x_1$ and put in the vertical triple $\{\infty,x_0,x_1\}$. Choose a bit $\delta$ **independently on each old triple** $xyz$. Add all four triples $x_i y_j z_k$ with $i+j+k=\delta$ modulo two.

| Bit | Subscripts on the four lifted triples |
|---|---|
| 0 | 000, 011, 101, 110 |
| 1 | 001, 010, 100, 111 |

A pair in distinct columns determines the missing column and its bit. The vertical triples take care of all remaining pairs. This gives a Steiner triple system.

**Translation theorem.** Every choice of the bits gives exactly $\Omega_{\mathrm{old}}+1$. In particular every gap-free input stays gap-free.

To prove this, take any admissible coloring and write $c$ for the color of $\infty$. In column $x$ there is exactly one color $g(x)$ different from $c$. It can occur once or twice. Above an old triple the six copies and $\infty$ form a seven-point subsystem. It has seven triples and therefore exactly seven same-color pairs, one in each triple. If the color sizes are $n_i$, this gives $\sum n_i=7$ and $\sum\binom{n_i}{2}=7$. The largest size is at most four and must exceed three, since even sizes $3,3,1$ give only six pairs. The sizes are consequently $4,2,1$.

So the seven points use exactly three colors. These are $c$ and precisely two distinct values of $g$ on the old triple. Hence $g$ is admissible on the entire old system and uses every color except $c$. Conversely repeat an old coloring on both copies and give $\infty$ a fresh color. This proves both inclusions.

### A lift outside ordinary doubling

Use the nine points of the affine plane over the field of three elements and its lines. Give the origin its own color, the other points on the coordinate axes a second color, and all others a third color. A line through the origin has opposite nonzero points. A line off the origin meets the axes in one or two points. This proves admissibility. Set the bit on just one horizontal line to one.

An ordinary doubling on 19 points contains a subsystem of order nine. If one existed here, the indicator of its complement would sum to zero modulo two on every triple. Indeed each of the nine internal points pairs the ten outside points into five pairs. These account for all $9\cdot5=\binom{10}2$ outside pairs.

In fact **no nonzero binary labeling** with these zero sums exists. Write $b$ for the value at infinity. The vertical triples force values $h_x+ib$ on $x_i$. Thus $h_x+h_y+h_z=b\delta$ on each old line. Summing over the three horizontal lines gives $b$, while the three vertical lines give zero for the same total. Hence $b=0$. If some $h_x=1$, adjoin a point of value zero and pair it with $x$. Pair the eight other old points by their lines through $x$. Every pair has opposite values. That leaves exactly four zeros among the nine old points. Every pair of zeros must complete to a zero, impossible since the other three zeros would have to pair up at each zero. This proves the claim.

## A structural equality for products

Adjoin an identity $0$ to a system to get its Steiner loop. Set $xx=0$, and let the product of two distinct nonidentity elements be the third on their triple. In a product multiply coordinatewise and omit the joint identity when coloring. Write $\Omega(A)$ for the feasible counts on the nonidentity points of $A$. A binary factor of order two gives the preceding lift with all bits zero. Iterating gives
$$\Omega(A\times\mathbb F_2^m)=\Omega(A)+m.$$

**If either feasible set contains no two consecutive integers**, then
$$\Omega(A\times B)=\Omega(A)+\Omega(B).$$

Suppose $A$ has that property. Take a product coloring, with $k$ colors on the axis $(x,0)$ for $x\ne0$. A row at fixed $y\ne0$ consists of all $(x,y)$ including $(0,y)$. The product of any two distinct points of this row is on the axis, so at most one color outside the axis palette occurs there. Call such colors fresh. The row with the axis is the system of $A\times\{0,y\}$. Its count is in $\Omega(A)+1$. Since $k-1\notin\Omega(A)$, exactly one fresh color occurs in each row.

For each triple $y,z,t$ of the second system the three rows with the axis form the system of $A\times\mathbb F_2^2$. They use at least $k+1$ and at most $k+3$ colors. Their count belongs to $\Omega(A)+2$, ruling out both endpoints since $k-1,k+1\notin\Omega(A)$. Thus their fresh colors give exactly two distinct values. The fresh label of each row is an admissible coloring of $B$, giving the required upper inclusion. For the reverse inclusion use disjoint palettes, coloring by the first coordinate whenever it is nonzero and by the second otherwise, as in Theorem 5 of the source.

In particular a factor with a single feasible count translates the other spectrum exactly, so preserves every gap and both endpoints up to translation. This applies, for example, to the nine-point affine plane by the enumeration below.

## An exact formula for arbitrary multiplication tables

The following gives the full counting polynomial $P(z)$ up to renaming colors. Its support answers the feasible-set question even when both factors admit consecutive counts. It uses row patterns and equality constraints, with no need to try names for the new colors.

1. For each admissible coloring $f$ on the first axis, taken once up to renaming, use its $k$ labels and one symbol $*$. List all patterns $r$ on $A$ such that $r(x),r(x'),f(xx')$ use exactly two labels whenever $x\ne x'$. Choose a listed pattern for each nonzero $y$ of $B$. Each row using $*$ gets one variable for its fresh color.
2. For every old triple $y,z,t$ of $B$ in one fixed order and every $x,x'\in A$, inspect $r_y(x),r_z(x'),r_t(xx')$. With zero or one star require exactly two labels, counting the star as a label. With two stars merge their variables. With three stars record the requirement of exactly two distinct values on those variables. Discard the choice if a required label test fails.
3. In each surviving choice expand the product of the following expressions over recorded triples of variables $i,j,l$, using brackets for indicators.
$$[i=j]+[i=l]+[j=l]-3[i=j=l].$$
For each expanded term let $w$ be its signed coefficient and $c$ the number of variable classes after imposing all its equalities and the forced merges of step 2. Include isolated variables. Add to $P(z)$ the contribution
$$w z^k\sum_{s=0}^c {c\brace s}z^s,$$
where the Stirling number of the second kind counts partitions into $s$ nonempty parts, including one empty partition at $c=s=0$.

**Justification.** Every triple is on the axis, uses one row with the axis, or uses three rows above a triple. These are exactly the tests. There can be at most one fresh color per row even without the extra hypothesis of the equality theorem. Two stars and one old label force the stars equal. The displayed indicator is one precisely when exactly two values occur, even after variable identifications. Satisfying just the equalities of an expanded term leaves an arbitrary partition of its classes, since different classes may still use the same color. Conversely each product coloring specifies its axis coloring, patterns and partition uniquely after normalizing labels. Thus the sum counts precisely the desired partitions.

The smallest and largest nonzero degrees give the two chromatic numbers. Equality with the sumset holds exactly when the sum of coefficients **outside** the factor sumset is zero, because the reverse inclusion always holds. Gap-freeness holds exactly when the number of nonzero coefficients equals the difference of the two extreme degrees plus one. This is an effective test on the factors. It leaves open whether strict inclusion can ever occur in the consecutive-count case.

## Replay

Run `python3 -I -B verify.py`. [The checker](verify.py) directly enumerates partitions in order of first appearance. It finds 27 three-color partitions on the plane and 81 four-color partitions on its twisted lift, whose binary incidence rank is 19. All 128 twists of the seven-point system use exactly four colors. Of these, 112 give 147 partitions each and 16 give 315 each. For the product of two three-point triples both the row formula and direct enumeration give $315z^4$. These computations check examples. The general proofs above are mathematical arguments.
