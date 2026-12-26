# Fault-tolerant power domination of a join for every failure budget

[Digrazia, Lucci and Tolomei, arXiv:2612.39908v1, §6, p. 24](https://arxiv.org/pdf/2612.39908v1#page=24) give explicit formulas for zero or one failures and suggest extending them to larger budgets. The recurrence below works for every budget on arbitrary nonempty operands. It gives a polynomial-time algorithm on a supplied cograph decomposition.

## What one side needs from the other

In the join $A\oplus B$, every vertex of $A$ is adjacent to every vertex of $B$. Sensors occupy distinct vertices. After failures, the surviving sensors and their neighbors become observed, then an observed vertex with exactly one unobserved neighbor can observe that neighbor. Write $t=k+1$ for the required redundancy, and $\gamma_P^{t-1}$ for the minimum number of sensors withstanding up to $t-1$ failures. An infeasible minimum is $+\infty$.

For a graph $A$, let $i$ count its isolated vertices and $A^*$ be the graph left after removing **all** of them. Set $f_A(0)=0$. For $r\ge1$ put

$$
f_A(r)=\gamma_P^{r-1}(A^*)+
\begin{cases}
0 & i\le1,\\
i-1 & i\ge2,\ r=1,\\
i & i\ge2,\ r=2,\\
+\infty & i\ge2,\ r\ge3.
\end{cases}
$$

Use zero for the empty core at every level. Compute $f_B$ the same way.

For each $0\le r,s\le t$, calculate

$$x=\max(t-s,f_A(r)),\qquad y=\max(t-r,f_B(s)).$$

Discard the pair if $x>|A|$ or $y>|B|$. For $t\le |A|+|B|$ the answer is

$$\boxed{\gamma_P^{t-1}(A\oplus B)=\min_{\text{retained pairs}}\max(t,x+y).}$$

An empty minimum or $t>|A|+|B|$ means infeasible. There are only $(t+1)^2$ pairs once the operand profiles are known.

## Why it works

A **fort** is a nonempty set $F$ such that no vertex outside it has exactly one neighbor in it. A sensor set must hit the closed neighborhood $N[F]$ of each fort at least $t$ times. Otherwise all its hits can fail, and the fort stays unobserved. Conversely if the process stalls, the remaining unobserved set is a fort whose neighborhood has no surviving sensor. This is the criterion of Proposition 3.1 of the source.

Every fort meeting both sides has the entire join as its closed neighborhood. The full vertex set itself is such a fort, giving the constraint of at least $t$ sensors in total. A fort wholly in $A$ is precisely a fort of $A$ with at least two members, since every vertex in $B$ sees all its members. Its neighborhood in the join contains all of $B$. These are also the cases of Lemma 4.1 of the paper.

Within $A$, a fort meeting the core restricts to a fort of the core. Every core fort has at least two vertices because a singleton fort must be isolated. Its neighborhood already imposes the required constraint, and adding isolated vertices to that fort can only enlarge its neighborhood. The remaining constraints are those from isolated pairs, which themselves are forts. For one hit per pair, omit at most one isolate. For two hits, choose every isolate when there are at least two. Three hits on a pair are impossible. The core and isolate constraints are disjoint, proving the formula for $f_A(r)$.

Thus a placement of sizes $a,b$ exists exactly when these are within the side capacities and

$$
a+b\ge t,\quad a\ge f_A(\max(0,t-b)),\quad b\ge f_B(\max(0,t-a)).
$$

Choosing the two residual requirements as $r,s$ shows that the displayed minimum is at most $a+b$. In the other direction, a retained pair supplies $x,y$ sensors with at least $r,s$ local hits. Since $y\ge t-r$ and $x\ge t-s$, the opposite sensors fill each deficit. If the total is below $t$, add arbitrary unused vertices up to $t$. This is always possible under the capacity assumption and preserves every constraint.

## Example and algorithm

In $K_{3,3}$ both operands are three isolates. Each profile begins $0,2,3,\infty$. For $k=2$, taking $r=s=1$ gives two sensors on each side. Three sensors could leave just one survivor, unable to observe its two peers. Thus the answer is four.

At each node of a binary cograph decomposition store its order, its number of isolates, and its **core** costs through level $t$. A leaf has one isolate and zero core costs. At a disjoint union, add the numbers of isolates and add the core costs level by level, since each component must withstand the full failure budget on its own. A join has no isolates, and the formula supplies each level. At the root add the costs of any isolates separately, one each at level one and infinity at higher levels if any are present. This takes $O(nt^3)$ arithmetic operations and $O(nt)$ storage for an $n$-vertex cotree input. No efficiency claim is made here for computing arbitrary operand profiles or handling the paper's additional spider operation.

## Checks

[Join.lean](Join.lean) verifies the isolated-pair cases and the two-way equivalence between budget feasibility and the formula on abstract monotone operand profiles. The graph reduction and cotree analysis are given above. [verify.py](verify.py) uses actual observation steps and subset deletions for every unordered pair of labeled operands of orders one through four. All 21,660 budget comparisons agree, including infeasible cases.

```sh
lean -DwarningAsError=true Join.lean
python3 verify.py
```
