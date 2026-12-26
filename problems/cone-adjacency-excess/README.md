# Exact excess at four and the linear slopes for joining a vertex

[Khan, Hayat and Haidar, *The k-metric dimension of joins and lexicographic products of graphs*, Remark 7.4, PDF p. 26](https://arxiv.org/pdf/2612.29991v1#page=26) asks three related questions. Write $s=\operatorname{adim}_k(H)$, assume the cone $K_1+H$ has a $k$-adjacency generator, and call the increase in dimension the excess. The answers below use nonempty finite simple graphs as in the paper.

* **The smallest order with excess above four at $k=4$ is twelve.** The exclusion of order eleven is by hand.
* **Both proposed slopes hold.** The dimension after the join is at most $1.5s+4$ at four and $4s/3+5$ at five.
* For an integer budget $b$ the largest excess over graphs with $s\le b$ at four is $E_4(b)=1+\lfloor b/2\rfloor$ for $b\ge8$, and $E_4(5),E_4(6),E_4(7)=1,2,3$ respectively. Smaller budgets are infeasible. Only the small-budget conclusion uses enumeration.

## Pack the traces, then repair them

An adjacency generator distinguishes each pair at least $k$ times using distances truncated to 2. Each endpoint distinguishes, and a third vertex distinguishes precisely when adjacent to just one endpoint. Let $S$ be a minimum generator of $H$. For each $x\in V(H)$ put

$$
B_x=V(H)\setminus N_H(x),\qquad A_x=S\cap B_x,
$$

so $x\in B_x$. Add the new universal vertex $z$ to $S$. The only new requirement is to hit every $B_x$ at least $k-1$ times since $z$ distinguishes itself from $x$. Feasibility ensures $|B_x|\ge k-1$. Call $x$ deficient when $|A_x|\le k-2$.

For two distinct deficient vertices $x,y$, set $i=|A_x\cap A_y|$ and $e=|\{x,y\}\cap A_x\cap A_y|$. Counting distinguishers of $x,y$ in $S$ gives

$$
k\le |A_x|+|A_y|-2i+e,\qquad e\le i.
$$

Indeed the symmetric difference counts the distinguishers except the endpoints lying in the intersection.

**Four.** If at least two vertices are deficient, their traces all have size two and are pairwise disjoint by the inequality. Each requires just one extra element. With a single deficient vertex, at most three extras suffice. Thus the excess is at most $1+\max(3,\lfloor s/2\rfloor)$. Excess at least five forces $s\ge8$ and the cone must have at least $s+5\ge13$ vertices. Equality in the order bound is achieved by the 12-vertex example in [Theorem 7.2, p. 23](https://arxiv.org/pdf/2612.29991v1#page=23). More generally that theorem with $r=\lfloor b/2\rfloor\ge4$ gives a graph of dimension at most $2r$ and excess at least $1+r$, establishing the formula above budget seven.

**Five.** A lone deficiency costs at most four extras. Otherwise at most one deficient trace has size below three. If present it has size two, is disjoint from all the others and costs two extras. Two intersecting deficient traces necessarily have size three and $i=e=1$. Their vertices are nonadjacent, one in $S$ and one outside. Indeed an endpoint in the intersection forces nonadjacency, and if both belonged to $S$ both would lie in the intersection.

First add every deficient vertex outside $S$ with trace size three. Each repairs itself and every intersecting deficient trace, by nonadjacency. Now repair each still deficient size-three trace by one arbitrary new element. The traces charged for these additions are pairwise disjoint. Traces of vertices outside $S$ cannot intersect one another, nor can traces of two vertices in $S$, and all cross intersections were repaired in the first step. Thus these additions cost at most $\lfloor s/3\rfloor$. Together with $z$ and the possible shorter trace this proves the stated bound. The slope is sharp by the same Theorem 7.2.

## Why a small enumeration suffices

At four, a feasible $H$ has at least two vertices, hence $s\ge4$. Enumerate possible generators $S$ of sizes four through seven, allowing nonminimal ones. For each size generate all graphs on $S$ in nondecreasing degree order and require all pairs there to have at least four distinguishers in $S$. An outside vertex is described by its binary adjacency word on $S$. Retain words distinguishable at least four times from each basis vertex, counting the basis vertex itself. Two outside words must have Hamming distance at least four. Enumerate every compatible subset and all graphs on its vertices.

For each surviving graph check cone feasibility and find the minimum cone generator by subset search. A distinguishing set of size exactly four is forced. Skip candidates whose total cone order already rules out an improvement. At size seven, once excess three is known, improvement requires a single empty trace by the packing proof. That vertex is outside $S$ and its word is all ones. These filters are also valid for nonminimal generators, using the generator size in place of $s$.

Maximizing cone dimension minus generator size over all sizes up to the budget gives exactly the desired answer. Every basis is considered, and using a larger generator only decreases the difference. The script reports no size-four candidate and maxima 1, 2 and 3 for sizes five through seven.

Run `python3 verify.py` for the finite enumeration and `lean Packing.lean` with Lean 4.37.1 for the local arithmetic and order obstruction. The packing and repair argument is a written proof. No priority claim is made.
