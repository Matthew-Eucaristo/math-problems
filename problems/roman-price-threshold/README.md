# Exact price thresholds for Roman reinforcement

[Leonard M. Paleta, arXiv:2612.33352v1, §7, Problems 1 and 3, p. 16](https://arxiv.org/pdf/2612.33352v1#page=16) asks when every inclusion-minimal reinforcement has the smallest size, and how much price variation still guarantees some cheapest reinforcement of that size. The latter question singles out trees and complete multipartite graphs.

## Exact threshold for every feasible pair

A Roman dominating function gives each vertex a label in $\{0,1,2\}$. Each zero needs a neighbor labeled two. The minimum sum is $\Gamma=\gamma_R(G)$. As in §7 assume $\Gamma>2$. Let $A$ be the permitted nonedges and let $\mathcal F$ consist of the subsets $F\subseteq A$ with $\gamma_R(G+F)<\Gamma$. Assume $\mathcal F$ is nonempty. Write $r=\min_{F\in\mathcal F}|F|$ and $\mathcal B=\{B\in\mathcal F:|B|=r\}$.

For a successful purchase $F$ put $d(F)=\min_{B\in\mathcal B}|B\setminus F|$. Then

$$
\boxed{\displaystyle
\kappa_R(G;A)=1+\min_{F\in\mathcal F,\ d(F)>0}
\frac{|F|-r}{d(F)}.}
$$

An empty minimum gives $+\infty$. Every finite endpoint is included. The price guarantee asks for **at least one** cheapest purchase of size $r$, so a tie is sufficient.

Scale the smallest price to one and let $K\ge1$ bound the largest. For any $B\in\mathcal B$ and $F\in\mathcal F$,

$$
c(B)-c(F)
\le K|B\setminus F|-|F\setminus B|
=(K-1)|B\setminus F|-(|F|-r).
$$

For fixed $F$, assigning one to its edges and $K$ elsewhere makes this an equality for **every** $B$. Thus if $(K-1)d(F)>|F|-r$, no size-$r$ purchase can be cheapest. Conversely, if the weak reverse inequality holds for all $F$, take a cheapest $F$ and a $B$ realizing $d(F)$. The displayed inequality proves that $B$ is cheapest too. This proves the formula.

* **Lower-bound equality.** The threshold is $1+1/r$ exactly when a successful $(r+1)$-set is disjoint from the union of all smallest reinforcements. Indeed $d(F)>0$ forces $|F|\ge r+1$, and $d(F)\le r$. Both inequalities must be tight.
* **Zero spread.** The threshold is infinite exactly when every successful set contains a smallest one. This is equivalent to every inclusion-minimal successful set having size $r$, by taking an inclusion-minimal subset. The next test expresses this condition directly using neighborhoods.

## A vertex-subset formula for trees and general graphs

The following finite test works with arbitrary permissions. It uses the original graph and subsets of its vertices and does not require a list of successful edge sets or an optimization over prices. Its worst-case running time can be exponential.

For nonempty $S\subseteq V(G)$ with $2|S|\le\Gamma-1$, define

$$
D(S)=V(G)\setminus N_G[S],\qquad k(S)=2|S|+|D(S)|-\Gamma+1.
$$

For a set of links $L\subseteq A$ write $H_L(S)=\{x\in D(S):xy\in L\text{ for some }y\in S\}$. Call $S$ eligible if $|H_A(S)|\ge k(S)$. Compute $r$ as the least eligible quota $k(S)$, and collect all eligible $T$ of quota $r$ in $\mathcal T$.

Indeed $1\le k(S)\le |D(S)|$ since labeling $S$ by two and $D(S)$ by one is valid. To improve on $\Gamma$ with twos exactly on $S$, at least $k(S)$ vertices of $D(S)$ must receive a new link to $S$. Conversely one link each to $k(S)$ distinct receivers suffices. Every improving labeling must use at least one two since $\Gamma\le |V(G)|$. This is the argument of [Theorem 8, p. 6](https://arxiv.org/pdf/2612.33352v1#page=6). In particular each smallest reinforcement uses exactly $r$ such links for some $T\in\mathcal T$.

For each $d=1,\dots,r$ perform the following test.

1. For each $T\in\mathcal T$ independently choose a set $U_T\subseteq H_A(T)$ of size $r-d$.
2. Begin with $L=A$. For every $T$ delete all links joining $T$ to $D(T)\setminus U_T$. Apply all deletions together.
3. Among all choices in step 1 and all eligible $S$ with $|H_L(S)|\ge k(S)$, let $m_d$ be the smallest $k(S)$, or $+\infty$ if none survives.

Then

$$
\kappa_R(G;A)=1+\min_{1\le d\le r}\frac{m_d-r}{d}.
$$

To prove this, fix $T\in\mathcal T$ and $F\subseteq A$. The largest overlap of $F$ with a smallest purchase centered at $T$ is $\min(r,|H_F(T)|)$. Take one edge of $F$ for each of that many distinct receivers and, if needed, complete to $r$ using eligibility. No larger overlap is possible. Consequently $d(F)\ge d$ is exactly the condition $|H_F(T)|\le r-d$ for all $T\in\mathcal T$. Equivalently $F\subseteq L$ for some choices in step 1, since each receiver set can be padded to size $r-d$. Thus $m_d$ is the smallest size of any successful purchase with $d(F)\ge d$. Each finite $m_d$ yields a purchase whose quotient in the first formula is at most $(m_d-r)/d$. Conversely any purchase of positive distance is considered at $d=d(F)$ and then $m_d\le |F|$. This proves the second formula.

**Problem 1.** For a connected graph with all nonedges permitted, the characterization is $m_1=+\infty$. In words, every choice of $r-1$ receivers per minimum-quota center set must leave every center set short of its quota after the deletions. This tests only vertex neighborhoods. At the opposite extreme the lower-bound equality in Problem 3 is $m_r=r+1$, with all the $U_T$ empty.

## Closed form for complete multipartite graphs

Suppose there are at least two parts and the least size is $p\ge2$. Put $b=1$ if $p=2$ and $b=2$ otherwise. For each part of size $s$ retain the number $s-b$ if some vertex in that part has at least $s-b$ incident permissions. Write the **distinct** retained numbers in increasing order $q_1<q_2<\cdots$. Feasibility guarantees $q_1$ exists. Then $r=q_1$ and

$$
\kappa_R(G;A)=
\begin{cases}
q_2/q_1 & \text{if }q_2\text{ exists},\\
+\infty & \text{otherwise}.
\end{cases}
$$

Here $\Gamma$ is three for $p=2$ and four otherwise, by [Theorem 21, p. 13](https://arxiv.org/pdf/2612.33352v1#page=13). Thus the only center sets are singletons and their quotas are $s-b$. Each successful set contains a star of one of the retained sizes. A purchase with positive distance must therefore have at least $q_2$ edges. Conversely a star of size $q_2$ lies in a different part from every smallest star and has distance $r$. This proves the claim.

## Why overlap matters on a tree

On the path $1,\ldots,6$ with all links permitted, $\Gamma=4$. Its maximum degree two rules out weight three and placing twos at vertices two and five suffices. The four interior centers need two links each and the endpoints need three. Each endpoint star of size three meets some smallest star in one edge, since at most one of its three leaves can be the other endpoint. No smallest star shares two of its edges. Hence its distance is one. Every successful set contains a two-edge or three-edge star, so the threshold is $2$, strictly above $1+1/r=3/2$.

## Verification scope

`RomanPrice.threshold` proves the equivalence for an arbitrary finite family of bundles over a listed universe, with prices in any linear order satisfying the stated additive laws. It requires no rounding of real costs. With bounds $1,K$ its test reads $K|B\setminus F|\le |F\setminus B|$. The displayed formula follows by rearranging. `RomanPrice.sharp` checks the disjointness characterization with integer prices at every rational ratio, enough to distinguish equality by the same finite formula. `RomanPrice.zero_spread` proves that tolerance of every such ratio is equivalent to all inclusion-minimal successful sets having size $r$. The neighborhood reduction and graph specializations are written arguments.

Run `lean -DwarningAsError=true Threshold.lean` with Lean 4.37.1 and `python3 verify.py` here. Python computes Roman domination directly from labelings, enumerates two-price assignments, and compares the vertex test, disjointness, and zero-spread criteria on 7,563 feasible instances. These include every labeled five-vertex tree with every feasible permission set, complete multipartite examples and three explicit cases with $r=2$.
