# A pendant transform for nonuniform attachments

[Baylar, arXiv:2612.40931v1, §7, p. 17](https://arxiv.org/pdf/2612.40931v1#page=17) asks how to adapt the strong independence polynomial transform to irregular patterns of pendant hyperedges. The identity below allows arbitrary attachment counts, arbitrary edge sizes and separate vertex weights. It gives a recurrence for partial hypercombs but does not assert that their coefficients are unimodal.

## Information the transform needs

A strong independent set meets each hyperedge in at most one vertex. Consider the three-vertex path. Attaching one leaf to its middle creates a three-leaf star with polynomial $1+4x+3x^2+x^3$. Attaching it to an endpoint gives a four-vertex path with polynomial $1+4x+3x^2$. Thus the old univariate polynomial and the unordered list of attachment counts cannot specify the new polynomial.

Instead give each old vertex $v$ a variable $z_v$. Write

$$I_H(\mathbf z)=\sum_{S\text{ strong independent}}\prod_{v\in S} z_v.$$

At $v$ add any number of pendant hyperedges $\{v\}\cup U_{vj}$, using mutually disjoint sets of new vertices, with variables $w_u$. Set

$$P_v=\prod_j\left(1+\sum_{u\in U_{vj}} w_u\right).$$

For the enlarged hypergraph $H'$,

$$\boxed{I_{H'}(\mathbf z,\mathbf w)=\left(\prod_v P_v\right)
I_H\big((z_v/P_v)_v\big).}$$

Indeed, fix the old part $S$ of an independent set. At $v\in S$ no new neighbor can be selected. Else each pendant edge contributes either nothing or one of its private vertices, independently. Thus the polynomial contribution is exactly

$$\prod_{v\in S}z_v\prod_{v\notin S}P_v.$$

Summing proves the formula after cancellation. This division-free expression remains valid even at specializations where some $P_v=0$. Setting all variables to $x$ gives $P_v=\prod_j(1+|U_{vj}|x)$. If the sizes and counts are constant this gives Theorem 3.2 of the paper.

## Evaluation on an incidence tree

Suppose the bipartite incidence graph of the old hypergraph is a tree. Root it at an old vertex. For each old vertex $v$, keep two subtree polynomials $A_v,B_v$ counting choices with $v$ absent and present respectively. At each child hyperedge $e$, combine the pairs $(A_u,B_u)$ over its child vertices $u$ by starting with $(Z,O)=(1,0)$ and applying

$$(Z,O)\longleftarrow(ZA_u,\ OA_u+ZB_u).$$

These entries count zero and exactly one selected child. Two or more would violate the edge condition. Save the output as $(Z_e,O_e)$. The vertex recurrence is

$$A_v=P_v\prod_{e}(Z_e+O_e),\qquad B_v=z_v\prod_e Z_e.$$

The subtrees interact only through the parent edge, proving the recurrence inductively. The answer is $A_{\mathrm{root}}+B_{\mathrm{root}}$. At fixed numerical activities this needs linear many additions and multiplications in the size of the incidence tree and its pendant data. For coefficient arrays, the cost of polynomial multiplication must also be included.

## Checks

[Transform.lean](Transform.lean) verifies the factorization for arbitrary lists of old selections with rational activities satisfying $P_vq_v=z_v$, and associativity of the two-entry recurrence. The combinatorial interpretation and polynomial proof are above. [verify.py](verify.py) compares direct subset enumeration, transformed activities and recursive evaluation in 195 weighted cases.

```sh
lean -DwarningAsError=true Transform.lean
python3 verify.py
```
