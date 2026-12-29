# A positive counting model for a square root

**Q331.** Tejaswi Gowda, [§9, problem 5](https://arxiv.org/pdf/2612.32806v1#page=10), asks for a counting interpretation of A116986. Write $a_n$ for half the number of Boolean threshold functions on $n$ labelled inputs, allowing inessential variables. We give finite objects counted by $[x^n]\sqrt{\sum a_nx^n}$, with constant term 1. One step uses groups of four in lexicographic order. This is an explicit counting model. A natural local symmetry on those groups would be a further improvement.

## Cut a set of cube vertices into blocks

Take the ordered configuration $(1,v)$ for $v\in\{0,1\}^n$ in lexicographic order. A circuit is a minimally dependent set over the reals. A broken circuit deletes the smallest member of a circuit. Use sets containing no broken circuit (NBC sets), omitting the zero bit string.

There are $a_n$ such sets. Indeed the central arrangement with these normals has one region per threshold function, since strict sign patterns give convex regions and a small bias adjustment avoids ties on the finite cube. By the Whitney broken-circuit formula for the characteristic polynomial and Zaslavsky's region theorem the total number of NBC sets equals the number of regions. The least vertex is in no broken circuit, so toggling it pairs all sets. This includes dimension zero.

Cut after coordinate $j$ if no chosen string has a 1 on both sides. **An NBC set with this cut is exactly a pair of NBC sets on the two parts**, padded by zeros. The forward direction follows by restriction. For the converse consider a circuit whose broken circuit is contained in the padded union. If the smallest vertex is mixed, a member on the right side alone is needed in the dependence to account for the nonzero right coordinates. Such a member is lexicographically smaller, a contradiction. Otherwise all circuit members are on the two sides or the origin. A circuit inside one side is excluded. For a circuit using both sides, project the dependence onto the left coordinates. The left-only vertices are linearly dependent as bit vectors. Lifting back, they are affinely dependent with the possible addition of the origin. This yields a circuit in the left side with possible origin, whose broken circuit lies in the selected left set: every nonzero left-only member was selected since a right-only member is smaller. This too is impossible.

Cutting at every allowed gap now gives unique factorization into blocks with no interior cut. Let $C(x)$ count those blocks of positive length. Then $A(x)=\sum a_nx^n=1/(1-C(x))$. The first two block counts are $2,3$, since $a_1=2$ and $a_2=7$.

## Four at a time

For $n\ge1$, $a_n\equiv n+1\bmod4$. Constants and one-essential-variable functions give $1+n$ after halving. On each pair of essential variables the eight functions give four. For $k\ge3$ essential inputs, input flips act freely on a threshold function restricted to its essential inputs. Indeed each essential variable has a unique monotonicity direction, reversed by flipping it. Each orbit therefore contributes $2^{k-1}$ after halving. This also follows from Propositions 1–2 of the source.

Thus $A(x)\equiv(1-x)^{-2}\bmod4$. Inverting gives $C(x)\equiv 2x-x^2\bmod4$. For length two use a single token. For each length $n\ge3$, sort the indecomposable NBC blocks by their membership bit strings and take consecutive packets of four as tokens. There are no other tokens. Their generating function is $D=(C-2x+x^2)/4$.

## The objects

Choose an ordered list of $m\ge0$ tokens, a balanced string with $m$ up and $m$ down steps (no prefix restriction), and $2m+1$ nonnegative integers, one at each vertex of the walk. Size is the sum of token lengths and those integers. The walk is a decoration and adds no size. The generating function is

$$
\sum_{m\ge0}\binom{2m}{m}\frac{D(x)^m}{(1-x)^{2m+1}}
=\frac{1}{\sqrt{(1-x)^2-4D(x)}}=\sqrt{A(x)}.
$$

For example, size two has the empty list with a single label 2, or the length-two token with either UD or DU and all labels zero. Size three has $1+6+16=23$ objects. The block definition uses only cube dependencies and cuts and never takes a square root to produce the tokens.

## Checks

Run `python3 -IB verify.py`. [The checker](verify.py) enumerates NBC sets by exact elimination through dimension four, verifies every cut as a Cartesian product, and tests the object formula against integer convolution through dimension ten using Table 1. These are checks of the model. The large threshold function counts are taken from the source.
