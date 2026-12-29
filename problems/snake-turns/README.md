# How much can a lattice path turn?

Count one for a left turn, subtract one for a right turn and ignore straight steps. Zigzags can have many corners but little net turning. A square spiral builds up turns in just one direction.

**Answer to [Marikov, Section 8, Problem 5](https://arxiv.org/pdf/2612.24925v1#page=9).** Even for a self-avoiding unit grid walk of $n\ge1$ steps, allowing side contacts, the net turn $T$ in quarter turns satisfies
$$|T|\le 8\sqrt n.$$
For neighbor-avoiding walks the order $\sqrt n$ is sharp. No optimal constant is asserted.

## Watch the walk from both endpoints

Write $p_0,\ldots,p_n$ for the vertices and interpolate at unit speed to get $\gamma$. Distinct unit grid edges cannot cross in their interiors. Since the vertices are distinct, the interpolated arc is simple. For $n=1$ there is nothing to prove.

Use the secant idea in [Marikov's Lemma 6.1](https://arxiv.org/pdf/2612.24925v1#page=7) on a finite triangle. The argument of
$$\gamma(t)-\gamma(s),\qquad 0\le s,\quad s+1\le t\le n$$
has a continuous real lift, since the vector never vanishes and the domain is convex. Thus the total angle change from $(0,1)$ to $(n-1,n)$ is the same along either route.

* Along $t=s+1$ the vector interpolates linearly from one step direction to the next. There is no immediate reversal. The total change is exactly $(\pi/2)T$.
* On the other route first hold $s=0$ and increase $t$, then hold $t=n$ and increase $s$. We see the argument changes along the two lists
$$p_1-p_0,\ldots,p_n-p_0\qquad\text{and}\qquad p_n-p_0,\ldots,p_n-p_{n-1}.$$

This reduces all the corners to two observations from fixed points.

## Charge each turn to a distance

Consecutive vectors $u,v$ in either list differ by a unit vector. The dot product is positive, since it equals $(|u|^2+|v|^2-1)/2$ for nonzero integer vectors, using Euclidean length. For the unsigned angle $\alpha$ swept out along their segment,
$$\frac{2\alpha}{\pi}\le\sin\alpha
=\frac{|\det(u-v,v)|}{|u||v|}
\le\frac1{|u|}\le\frac1{\|u\|_\infty}.$$

Each list contains $n$ distinct nonzero lattice points. The square shell of radius $r$ in the maximum norm holds $8r$ points. Put $t=\lfloor\sqrt n/2\rfloor$. Charge every point $1/(t+1)$ first, then pay the possible excess for all the inner shells. The sum for either list is at most
$$\frac n{t+1}+\sum_{r=1}^t 8r\left(\frac1r-\frac1{t+1}\right)
=\frac n{t+1}+4t\le4\sqrt n.$$
For the last inequality put $x=\sqrt n$. It is equivalent to $(x-2(t+1))^2\le4(t+1)$, immediate from $2t\le x<2t+2$. Adding the two bounds proves the claim.

## Why a smaller order fails

Use successive runs
$$E^2,N^2,W^4,S^4,E^6,N^6,W^8,S^8,\ldots.$$
After $k$ pairs the bounding square has side length $2k$ and the tip is on the diagonal, at the northeast corner for odd $k$ and southwest for even $k$. Each horizontal run extends two units past the opposite vertical side. The next vertical run does the same past the opposite horizontal side. Each new run lies on a line two units beyond the range of all runs before its immediate predecessor. Along that predecessor only the joining endpoint touches the first new cell. Hence every prefix is a snake.

After $k$ pairs there are $2k(k+1)$ steps and $2k-1$ net turns. Between this length and the next such length the count never decreases, giving at least $\sqrt n/4$ for every $n\ge4$.

## A consequence for finite window graphs

Give each transition its signed turn from the previous move. If every simple directed cycle of a finite component has strictly positive turn, erasing cycles from a long walk leaves a bounded simple path. Each erased cycle adds at least one turn and uses at most the number of vertices in the component in steps. Thus the net turn grows at least linearly, contradicting the bound for any infinite self-avoiding tail there. Negating the signs gives the other direction. Zero-turn cycles must be treated separately.

Run `python3 -IB verify.py` for an [integer check of the angle identity](verify.py) on 47,491 self-avoiding walks starting east through length 11. It counts branch crossings on the negative real ray. Run `python3 -IB independent.py` for [131,584 spiral prefixes and a million shell bounds](independent.py). Neither finite calculation is needed for the theorem.
