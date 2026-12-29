# A positive square with no intermediate partition

**Q388 · counterexample to the converse suggested in [Păun, Remark 1.22](https://arxiv.org/pdf/2611.41266v3#page=13).** Requiring a positive entry in each row of every factor does not make the partition conditions of Theorems 1.20 and 1.21 necessary. The failure already occurs with two identical symmetric doubly stochastic matrices. We characterize when one factor alone guarantees the converse, and give an exact replacement using overlapping sets.

## Three rows are enough

Use the same matrix twice.

$$
 A=B=\tfrac12\begin{pmatrix}0&1&1\\1&0&1\\1&1&0\end{pmatrix},
 \qquad
 AB=\tfrac14\begin{pmatrix}2&1&1\\1&2&1\\1&1&2\end{pmatrix}.
$$

A partition divides the three middle indices into nonempty disjoint blocks covering all three. With one initial row block and final singleton columns, [Definition 1.18](https://arxiv.org/pdf/2611.41266v3#page=12) imposes two conditions.

* Every middle block must meet the positive entries of **every row** of $A$.
* Every column of $B$ must be positive on **all indices** of at least one middle block.

The first condition forbids a singleton because of its diagonal zero. Only the one-block partition remains. The second condition forbids that partition because no column is positive everywhere. This also refutes the converse for generalized endpoints, since the stated endpoints are allowed there. Identity factors can be appended for any greater length. Indeed the partition just before a chain of identities ending in singletons must itself consist of singletons.

The same off-diagonal pattern at orders four and above **does** allow a partition. Split into two blocks of sizes at least two. Each meets every row and at least one omits the zero of any given column.

For a failure of every order $n\ge3$, use the adjacency matrix of a complete tripartite graph with parts of sizes $1,1,n-2$ for both factors. Its square is positive. Every acceptable block must meet at least two parts. A column at either singleton requires a block omitting that singleton, hence using the other singleton and a point in the large part. A column in the large part requires a block using both singletons and no point of the large part. These requirements are incompatible.

## The exact condition with overlaps

Suppose $A,B$ are nonnegative and have no zero rows. Let $E$ be their common middle index set. Write $R_i$ for the support of row $i$ in $A$, and $C_j$ for the support of column $j$ in $B$. A **transversal** here is any set meeting all the $R_i$. Then

$$
 AB>0 \quad\Longleftrightarrow\quad
 \text{every }C_j\text{ is a transversal}.
$$

This follows immediately by expanding each product entry. The supports $C_j$ cover $E$ because $B$ has no zero rows. They may overlap. Thus replacing a partition by a cover gives an exact condition. For the example take the three two-point sets.

For a longer product, start at each final singleton separately. Working backward, replace each current set by the rows of the preceding factor with positive sum into it. Each family covers the intermediate level since that factor has no zero rows. The initial sets are all the whole initial index set exactly when the product is positive. This is the per-column argument of [Theorem 1.6](https://arxiv.org/pdf/2611.41266v3#page=3). Conversely any families allowing the two conditions at successive levels give a path to each final column from every initial row by tracing one chain of witnessing sets.

## When is a partition always possible?

Assume all matrices under discussion have no zero rows. When fixing $B$, also assume it has no zero column, to avoid a vacuous converse.

**Fixed left factor.** A suitable partition exists for every compatible $B$ with $AB>0$ if and only if the inclusion-minimal transversals of the $R_i$ partition $E$.

If they partition $E$, every column support contains one of them and each block meets every row. Conversely take as column supports of $B$ all minimal transversals and $E$ itself. The product is positive. Each minimal transversal must contain a partition block, which by minimality is the entire transversal. No further block is possible since any transversal contains a minimal one.

**Fixed right factor.** The converse holds for every compatible $A$ exactly when the inclusion-minimal members among the distinct $C_j$ partition $E$.

Sufficiency follows directly. For necessity take as rows of $A$ all sets meeting every $C_j$. The product is positive. A block meeting every such row must contain a $C_j$, since otherwise its complement would be a row disjoint from it. As before, the minimal members must be precisely the partition blocks.

## How hard is the choice of blocks?

The partition count includes the following coloring problem exactly. Take a hypergraph on $X$ with no empty edge. Require every edge to see all $k$ named colors. Use $k$ new indices $a_1,\ldots,a_k$ and take

* row supports equal to the hyperedges and one more row consisting of all new indices,
* column supports $X\cup\{a_j\}$ for $1\le j\le k$.

The product is positive. Each block must contain a new index, and column $j$ requires a block with exactly $a_j$ among the new indices. Thus the blocks correspond one-to-one to the colors. Assign $x$ the name of its block. The row constraints say exactly that each edge sees all colors. This is a bijection of colorings with partitions, without a factorial correction.

## Checks

[verify.py](verify.py) counts partitions by choosing the block containing the first unused position. It remembers which columns still require a witness. It checks both one-factor criteria through three middle positions after deduplicating supports and tests the two-color correspondence on all 32,767 nonempty simple hypergraphs with nonempty edges on four labelled vertices.

[independent.py](independent.py) compares with actual matrix multiplication and all five partitions on each of 117,649 ordered pairs of binary three-by-three matrices having no zero row. Of 16,105 positive products counted with their factors, 8,334 have no intermediate partition.

Run `python3 -IB verify.py` and `python3 -IB independent.py` here. The explicit examples and general criteria have direct proofs. No claim of priority or formal verification is made.
