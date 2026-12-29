# Three sums for an even cycle of hubs

An edge labelling uses each integer from one through the edge count once. The weight of a vertex is the sum on its incident edges. A local antimagic labelling requires adjacent vertices to have different weights. How few different weights are possible?

**Answer to [Xu, Lau and Zhang, Problem 6.1](https://arxiv.org/pdf/2610.14486v1#page=13).** For every even $m\ge2$ and even $n\ge4$, the answer for $G(m^{[n]})$ is **three**, for every allowed order of the added cycle. The paper proves the odd $m$ case in [Theorem 3.1](https://arxiv.org/pdf/2610.14486v1#page=4).

## Two circular orders

Write $n=2h$. In the base order $u_1,\ldots,u_n$, join each $u_i$ to $u_{i+1}$ by $m$ paths of length two, with fresh middle vertices. This is bundle $i$, with subscripts read cyclically. Also add a cycle through the hubs in any order alternating odd and even indices, as in [the definition on page 2](https://arxiv.org/pdf/2610.14486v1#page=2).

Two colors on the vertices would put all hubs in the same class, impossible on the added cycle. To use three weights we want a single weight at all middle vertices and two alternating weights at the hubs.

## Let the paths correct the cycle

Starting at $u_1$, label the added cycle in sequence
$$1,n,2,n-1,\ldots,h,h+1.$$
The two cycle labels touching a hub sum to $n+1$ at every even hub and $n+2$ at every odd hub except $u_1$, where they sum to $h+2$.

For each two-edge path use labels $x,T-x$ from left to right in the base order, with
$$T=(2m+2)n+1,\qquad n+1\le x\le (m+1)n.$$
Using each allowed $x$ once gives all remaining labels exactly once, with middle weight $T$. If $X_i$ is the sum of the $m$ left labels of bundle $i$, the paths contribute $mT+X_i-X_{i-1}$ at $u_i$.

We want $X_i=K+d_i$ for a common $K$, with
$$d_{2j-1}=h-j,\qquad d_{2j}=1-j,\qquad 1\le j\le h.$$
At even hubs the difference is $1-h$. At the ordinary odd hubs it is $h-2$, and at $u_1$ it is $2h-2$. Adding the cycle contributions leaves exactly
$$mT+n+1\ \pm\ (h-1).$$
These two numbers differ since $h\ge2$, and both exceed $T$.

## Three reversals produce the required sums

Subtract $n$ temporarily from the left labels, giving $1,\ldots,mn$. Use the first $2n$ in pairs
$$j,\quad 2n+1-\pi(j),\qquad 1\le j\le n.$$
Let $\pi$ reverse each of three consecutive blocks of lengths $h,h-1,1$. A block of length $b$ gives the displacements $j-\pi(j)$
$$1-b,3-b,\ldots,b-1.$$
Together the three blocks give every integer from $1-h$ to $h-1$ once and zero one extra time. This is exactly the multiset of the $d_i$. Assign the pairs accordingly.

In the remaining consecutive groups of $2n$ use the first number with the last, the second with the penultimate, and so on. Each bundle gets one pair of the same sum from each group. Adding back $n$ to each label changes only $K$. This completes the construction.

## Example and checks

For $n=4,m=2$ the added cycle in base order gets $1,4,2,3$. Use the following pairs of left labels, with the corresponding right labels obtained by subtracting from 25.

| Bundle | Left | Right | Left sum |
|---:|---|---|---:|
| 1 | 6, 12 | 19, 13 | 18 |
| 2 | 8, 9 | 17, 16 | 17 |
| 3 | 7, 10 | 18, 15 | 17 |
| 4 | 5, 11 | 20, 14 | 16 |

The hub sums are $56,54,56,54$, and all eight other sums are 25.

Run `python3 -IB verify.py` for [explicit labelled graphs](verify.py). It tests all permitted traversal orders starting at the first hub for $n=4,6,8,10$ at three multiplicities, then additional examples up to $n=100$. The 9,249 tests count traversals, including reverse directions. Run `python3 -IB independent.py` for the [reverse calculation](independent.py) recovering the needed displacements from the target weights for all even $n$ through 2,000. The general proof is the construction above.
