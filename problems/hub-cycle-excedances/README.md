# Recovering cycle orders from matching counts

[Yaqubi and Mirzavaziri, arXiv:2612.39302v1, Question 8.4, p. 12](https://arxiv.org/pdf/2612.39302v1#page=12) ask which graphs achieve the upper bound on the number of order-dependent excedance polynomials. Their Theorem 6.3 handles distinct cycle lengths. This result permits **arbitrarily many repeated lengths** on a cactus whose cycles all meet at one vertex. The general classification is outside this result.

## Criterion

Assume the simple cycles $C_i$ meet only at a common hub. Trees may be attached anywhere. A supported permutation fixes each vertex or sends it to a neighbor. For a vertex order, sum $x^p y^q t^e$ over supported permutations, where $p$ counts permutation cycles including fixed points, $q$ counts fixed points, and $e$ counts vertices moved upward.

For each cycle delete **all** its vertices, including the hub, and let

$$M_i(z)=\sum_j m_{ij}z^j,$$

where $m_{ij}$ counts matchings of size $j$ in the remaining graph. For each length $m\ge4$ form the list of these polynomials for all cycles of length $m$.

**The upper bound is attained if and only if every such list has distinct subset sums.** Index subsets matter, so two identical entries cause a collision. This includes the empty subset. The test involves only matching counts in forests.

For two squares meeting just at the hub, both deletion polynomials equal $1+2z$. There are three order polynomials instead of the upper bound four. Attach one leaf at a neighbor of the hub in the first square. Its deletion leaves a three-vertex path and an isolate, while deleting the other square leaves a four-vertex path. The profiles become $1+2z$ and $1+3z+z^2$, and all four order polynomials now occur.

## Proof

Choose a direction around each length-$m$ cycle and let $a_i$ be the smaller of its rise and fall counts. It lies in $1,\ldots,\lfloor m/2\rfloor$. Every label assignment occurs. Orient the cycle edges with the desired number of rises and the rest falls, and orient tree edges arbitrarily. No simple cycle is directed, so a topological order works. These label vectors are exactly the paper's similarity classes because each cyclic block is a single cycle and reversal changes the sign of its circulation. Thus the source bound $N(G)$ is $\prod_i\lfloor |C_i|/2\rfloor$.

Permutations with only fixed points and transpositions contribute a common polynomial independent of the order. Every other supported permutation uses exactly one long cycle, because two such cycles would both need the hub. The remaining moved vertices form a matching. For $n$ vertices the contribution of cycle $i$ of length $m$ and matchings of size $j$ is

$$
m_{ij} x^{n-m+1-j} y^{n-m-2j} t^j(t^{a_i}+t^{m-a_i}).
$$

After removing the common polynomial, each pair of exponents $p,q$ of $x,y$ determines $j=p-q-1$ and $m=n-q-2j$. At these exponents the low powers $t^{j+a}$ for $1\le a\le\lfloor m/2\rfloor$ read off $\sum_{i:|C_i|=m,\ a_i=a}m_{ij}$, with a factor of two when $2a=m$. Thus the full polynomial encodes exactly the sum of the deletion profiles in each label class at each length.

If subset sums are distinct, every label class is recovered, and a triangle has only one possible label. Conversely, given two different subsets of a common length $m\ge4$ with the same sum, assign label one on either subset and label two to its complement in that length group. Both label sums agree since the total sum is fixed. Keep all other lengths unchanged. These are two realizable distinct classes giving the same polynomial, proving the criterion.

## Checks

[Profiles.lean](Profiles.lean) proves the exponent decoding and the equivalence between class recovery and distinct subset profiles for any aggregate with the complement property. The permutation decomposition and realization by orders are proved above. [verify.py](verify.py) enumerates supported permutations directly, comparing their polynomials with a separate matching enumeration. It runs through every order up to eight vertices in the examples and one explicit representative per label vector for larger examples.

```sh
lean -DwarningAsError=true Profiles.lean
python3 verify.py
```
