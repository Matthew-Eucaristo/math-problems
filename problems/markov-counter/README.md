# Six matrices need 104 factors to get a positive column

**Q392 · counterexample to [Păun, Conjecture 2.13](https://arxiv.org/pdf/2611.41266v3#page=19).** For finite sets of nonnegative $n\times n$ matrices, the conjecture says that if a product has a strictly positive column then some product of length at most $(n-1)^2$ does. Repetition is allowed. We give an explicit example at $n=11$ with minimum length $104>100$.

**Scope and earlier work.** The conjecture allows zero rows. This is decisive. It leaves Conjecture 2.10 for row-allowable matrices and the classical Černý conjecture untouched. The obstruction is known from careful synchronization of partial automata. See [Gerencsér, Gusev and Jungers, pp. 3–6](https://arxiv.org/pdf/1602.07556v1#page=3) for the positive-column translation and the exponential lower bound attributed there to [P. V. Martyugin, 2010, reference 20](https://arxiv.org/pdf/1602.07556v1#page=14). That bound already implies a negative answer. We give a small direct witness, an exact formula for this family and two checks. No record or priority is claimed.

## How to read the six matrices

Use indices $0,\ldots,10$, with A for 10. In a string of eleven symbols the symbol at position $i$ gives the column of the unique 1 in row $i$. A dash means the entire row is zero. Every other entry is zero.

| Matrix | Rows in order |
|---|---|
| R | `0003336688A` |
| 1 | `12-3456789A` |
| 2 | `--045-6789A` |
| 3 | `--0--37-89A` |
| 4 | `--0--3-69-A` |
| T | `--0--1-3-68` |

Start with a token at every index. Reading a matrix moves each token to the indicated column. Merge tokens that arrive together. A dash under a token makes the whole word unusable, since at least one original row stays zero forever. By matrix multiplication a product has a positive column exactly when every token survives and they all end together.

## Why so many steps?

Split the indices into consecutive blocks of sizes $3,3,2,2,1$. A token in a block displays its position there, starting at zero. Matrix R moves every token to the first position in its block. It is the only possible first step. We now have one digit per block, all zero, with the first block the fastest digit.

A numbered matrix increases its digit by one. It requires all earlier digits to be maximal and resets them to zero. It leaves later digits fixed. For instance the first moves are 1, 1, 2. They change the first two digits from $(0,0)$ to $(1,0)$, then $(2,0)$, then $(0,1)$.

Only T can reduce the number of occupied blocks. It requires every displayed digit to be maximal. It sends the first two blocks to positions 0 and 1 in the first block. Each further occupied block moves to position zero of its predecessor. **Two tokens still occupy the first block.** They can merge only by R. While both are present, T and every higher numbered matrix are forbidden. Matrix 1, if possible, shifts them together without merging. R therefore costs an extra step even at the very end.

| Blocks still occupied before counting | Digit configurations | Increments to maximum | T then R | Stage length |
|---|---|---|---|---|
| 5 | 36 | 35 | 2 | 37 |
| 4 | 36 | 35 | 2 | 37 |
| 3 | 18 | 17 | 2 | 19 |
| 2 | 9 | 8 | 2 | 10 |

Including the initial R gives $1+37+37+19+10=104$.

## General formula and minimality

Take any list $b_1,\ldots,b_k$ of positive integers with $k\ge2$ and $b_1\ge2$. Use the same rules with those block sizes, omitting increment matrices for singleton blocks. The least length is

$$
 k+\sum_{r=2}^k\prod_{i=1}^r b_i .
$$

Indeed after R the occupied blocks are a prefix of length $r$. Between that R and the next T the quantity

$$
 d_1+b_1d_2+\cdots+(b_1\cdots b_{r-1})d_r
$$

must rise from zero to $b_1\cdots b_r-1$. Each legal increment of a present digit raises it by exactly one. An increment for an absent digit requires all present digits maximal and resets them. Another R can only reset it as well. Successive increments of the first nonmaximal digit attain the lower bound. T then R leaves exactly the prefix of length $r-1$ at zero, even if some increments of the first digit intervened. The preceding two-token argument makes R compulsory. Summing these stage costs proves the formula. Taking all blocks of size three already gives exponential growth.

## Relation to unrestricted matrices

Even when rows may have several positive entries, the shortest positive-column length equals the shortest careful synchronization length after expanding the alphabet. For each matrix take every partial map selecting one positive entry per nonzero row and undefined on zero rows. Given a successful product, work backward from its positive column. At each factor choose one edge from every feasible row to a feasible next state. Make arbitrary allowed choices elsewhere. All initial states now reach that column. Conversely selected paths are paths in the original supports. This is the selection argument in [the proof of Theorem 2, pp. 5–6](https://arxiv.org/pdf/1602.07556v1#page=5), applied just to a positive column. The alphabet size can change in this reduction.

## Reproduce

Run `python3 -IB verify.py`. [The forward search](verify.py) visits reachable sets in order of shortest distance. It also multiplies the 104 matrices over the integers and checks the formula on 2,036 ordered block-size lists through total size twelve.

Run `python3 -IB independent.py`. [The backward search](independent.py) reads the literal table above. It starts from the eleven individual columns of the identity, prepends factors by taking preimages of supports, and first sees the full set at distance 104. It reaches 446 nonempty supports through that layer. It compares the two input constructions only after computing the distance. Both programs use the Python standard library. The proof of minimality is independent of the searches.
