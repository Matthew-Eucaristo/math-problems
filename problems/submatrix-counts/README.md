# Counting submatrices by the rows that qualify

**Q389 and Q390 · proposed answers to [Păun, Problems 1.23 and 1.24](https://arxiv.org/pdf/2611.41266v3#page=14).** Given a nonnegative $m$ by $n$ matrix, count the pairs of nonempty row and column sets $U,V$ such that every selected row has a positive sum on $V$. The second problem replaces positivity by a sum at least $a>0$. Equal rows or columns at different positions count separately. The two questions use one counting argument.

## One choice at a time

For a nonempty column set $V$ let $r(V)$ count **all** rows passing the required test on $V$. The count in either problem is

$$
 \boxed{\sum_{\varnothing\ne V\subseteq[n]}\left(2^{r(V)}-1\right).}
$$

Once $V$ is fixed, choose any subset of those $r(V)$ rows except the empty set. Each pair is counted just once. More generally

$$
 \sum_{V\ne\varnothing} y^{|V|}\big((1+x)^{r(V)}-1\big)
$$

has as its coefficient of $x^u y^v$ the number with $u$ rows and $v$ columns. Enumerating column sets in reflected Gray order changes only one column per step, so maintaining all sums takes $O(m2^n)$ arithmetic operations. This presumes exact addition, subtraction and comparison of the inputs. For rational entries one can use a common denominator.

### Example

$$
 P=\begin{pmatrix}2&0&1&0\\0&1&1&1\\1&1&0&0\end{pmatrix}.
$$

Choose columns 1 and 3. The sums are $3,1,1$, allowing seven row choices for positivity and just one at threshold two. Here are all fifteen nonempty column sets grouped by the number of rows that pass.

| Test | 0 rows | 1 row | 2 rows | 3 rows | Count of pairs |
|---|---|---|---|---|---|
| Positive | 0 | 1 | 5 | 9 | 79 |
| At least 2 | 3 | 7 | 2 | 3 | 34 |
| At least 3 | 10 | 4 | 1 | 0 | 7 |
| At least 4 | 15 | 0 | 0 | 0 | 0 |

## Many columns and few rows

**Q389.** Each column has a support, its set of positive rows. For $S\subseteq[m]$ let $c(S)$ count columns whose support is contained in $S$. Include zero columns in this number. A second formula, useful on wide matrices, is

$$
 \boxed{\sum_{S\subseteq[m]}(-1)^{m-|S|}2^{|S|+c(S)}-2^n.}
$$

Include the empty column set temporarily. For any $S$, exactly $2^{c(S)}$ column sets have support union contained in $S$. Fix such a column set with union $D$. Its contribution to the alternating sum is

$$
 \sum_{S\supseteq D}(-1)^{m-|S|}2^{|S|}
 =2^{|D|}(2-1)^{m-|D|}=2^{|D|}.
$$

Subtract one per column set for the empty row choice. The empty column set now contributes zero. Tally exact supports, then for each row add the count at every subset missing it to the corresponding subset containing it. After all rows this gives the $c(S)$. The cost is $O(mn+m2^m)$ arithmetic operations.

**Q390.** For integral entries and positive integer $a$, maintain the vector of row sums capped at $a$. Initially only the zero vector occurs, once. On reading column $p$, each old state $s$ contributes its count to both $s$ and $\min(a,s+p)$, with the minimum taken coordinatewise. These contributions add even when the states coincide. Nonnegativity ensures that a capped coordinate never needs to decrease.

For each final vector use the number of coordinates equal to $a$ as the exponent $r$ in $2^r-1$, and multiply by its count. This includes the harmless empty column set. There are at most $(a+1)^m$ states and $O(mn(a+1)^m)$ arithmetic operations. Scaling rational data may make this bound large.

## What a single count can encode

Even the positive case with exactly two ones per row can recover the number of vertex covers of any graph with an edge. Make one column per vertex and one row per edge, with ones at its endpoints. For $n$ columns repeat each row $n+1$ times. Put $B=2^{n+1}$ and write $N$ for the answer on the repeated matrix. Then

$$
 N+2^n=\sum_{V\subseteq[n]} B^{h(V)},
$$

where $h(V)$ counts original edges meeting $V$. Each digit in base $B$ is at most $2^n<B$. Thus the digit at the number of edges counts all vertex covers. For a triangle the leading digit is four, counting its three pairs and the whole triangle.

At any fixed integer threshold $a\ge1$ add $a$ new columns and a row supported on exactly these columns. Add ones in the same $a-1$ new columns to every old row. A column set passes all rows just when it contains all new columns and its old columns cover every edge. Apply the same repetition and digit extraction with the new width and new row count. This explains why simply asking for the total can still encode a full family of constraints.

## Reproduce

Run `python3 -IB verify.py` and `python3 -IB independent.py`. [The first program](verify.py) compares the formulas and row-size counts to direct enumeration on 7,892 matrix and predicate pairs, the displayed example, and three rational tests. [The second](independent.py) extracts the leading digit and counts vertex covers separately for 1,307 graph and predicate pairs. Both use the standard library. The formulas are elementary enumerations and make no claim of historical priority or formal verification.
