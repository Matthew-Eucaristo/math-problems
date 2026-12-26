# Three colors per column for A347855

[Oshima, Otsuki and Murakami, Section 5](https://arxiv.org/pdf/2612.38078v1#page=20) ask for groups of $3^n$ objects when $3\nmid n$. They allow either an explanation on their enriched trees or a different combinatorial model.

We propose **a different model**, a board with one token per column, obtained by a uniform gcd rule. For the indicated sizes the last $n$ tokens each have three independent positions. A reversible card insertion code proves the count. We also show that in the paper's tree model **no grouping can preserve the whole outdegree histogram** for any such $n\ge4$.

The board uses global arithmetic on the column heights. It gives no local tree operation or finite grammar for the normalized counts. The divisibility itself is known, including the residue count in [Appendix A](https://arxiv.org/pdf/2612.38078v1#page=21).

## Make the board

1. Write the numbers from $n+1$ through $4n$, dropping every third number starting at $n+3$. These are the first $2n$ column heights. Append $n$ marked columns of height three.
2. For $j=1,\ldots,2n$, start a request $d=j$. In column order, with current height $h$, put $g=\gcd(d,h)$. Replace $h$ by $h/g$ and $d$ by $d/g$. Stop this request when it reaches one. Keep the shortened heights for the next request.
3. An object is one placement of a token in each final column, with cells numbered from zero at the bottom. At $n=0$ the empty placement is unique.

For $n=2$ the process is small enough to see completely.

| After request | 3 | 4 | 6 | 7 | Mark 1 | Mark 2 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Start and 1 | 3 | 4 | 6 | 7 | 3 | 3 |
| 2 | 3 | 2 | 6 | 7 | 3 | 3 |
| 3 | 1 | 2 | 6 | 7 | 3 | 3 |
| 4 | 1 | 1 | 3 | 7 | 3 | 3 |

The last request splits into two factors of two in two columns. The ordinary part admits 21 placements. Every one has nine colorings, giving 189 objects.

## Why every request succeeds

For a prime power $q$ coprime to three, write $n=bq+r$, $0\le r<q$. The interval $(n,4n]$ has $3b+\lfloor4r/q\rfloor$ multiples of $q$. In each consecutive triple of multiples exactly one has the discarded residue $n\bmod3$. Among the remaining $t=\lfloor4r/q\rfloor\le3$ multiples at most one is discarded. Thus at least
$$
2b+\max(0,t-1)\ \ge\ 2b+\lfloor2r/q\rfloor =\lfloor 2n/q\rfloor
$$
ordinary heights supply this prime power. Indeed if $2r\ge q$ then $t\ge2$. Summing over powers of a fixed prime gives the required number of copies in $(2n)!$.

For powers $q$ of three and $3\nmid n$, all multiples in the interval survive. An interval of $3n$ consecutive integers has at least $\lfloor 3n/q\rfloor$ of them. Consequently the ordinary heights alone have product divisible by $(2n)!$.

If $3\mid n$, the marked heights supply all required threes since
$$
\sum_{e\ge1}\lfloor 2n/3^e\rfloor\le \sum_{e\ge1}2n/3^e=n.
$$

In either case take the sufficient initial segment of columns just proved. Before request $j$ its product is divisible by $j(j+1)\cdots(2n)$. Each gcd operation consumes as many copies of each still-needed prime as the current column can give. After scanning the segment no deficit remains, and its product has been divided by exactly $j$. Induction proves the invariant. In particular when $3\nmid n$ **no request reaches the marked columns**.

## A reversible counting argument

Begin with a token in each original column and an empty deck. When a height is divided by $g$, write the old position as $gx+u$ with $0\le u<g$. Keep $x$ and pass $u$ to the current request. The digits from request $j$ have bases with product $j$. Starting at zero, successively replace $s$ by $gs+u$. This makes a gap index $0\le s<j$. Insert card $j$ in gap $s$ of the existing $j-1$ cards, counting from the left.

Conversely, remove cards from largest to smallest. The position of card $j$ recovers its gap index. Read off the digits by division in reverse order and put each back in its token position. The column splits depend only on $n$ so their entire schedule can be regenerated. This is a bijection between initial placements and pairs consisting of a final placement and a permutation of $2n$ cards.

The initial number of placements is $3^n$ times the product of the ordinary heights. By [equation (30)](https://arxiv.org/pdf/2612.38078v1#page=21), dividing by the deck count gives exactly
$$
a_n=\frac{3^n(4n)!}{(2n)!\,n!\,\prod_{k=1}^n(n+3k)}.
$$
This count did not assume integrality of the ratio. For $3\nmid n$, translate the marked positions independently modulo three. This free action partitions the final objects into the required groups, each specified by its ordinary tokens alone.

## A restriction on any solution using the original trees

There is a specific obstruction to trying to recolor a fixed tree. Even allowing all plane shapes with the same outdegree histogram does not always provide enough freedom.

Write $n=3m+r$, $r\in\{1,2\}$ and $m\ge1$. Take all trees with $m$ vertices of outdegree three, one of outdegree $r$ and all other vertices leaves. Under the paper's [Theorem 17](https://arxiv.org/pdf/2612.38078v1#page=14), removing the distinguished leaf and cyclically reading the remaining node types gives all length-$n$ words of total arity $n$. This operation preserves the nonleaf histogram. By [equation (16)](https://arxiv.org/pdf/2612.38078v1#page=8), the numbers of decorations in degrees $0,1,2,3$ are $1,9,54,325$. Our histogram class therefore has size
$$
H=n\binom{n-1}{m}325^m A_r,\qquad A_1=9,\quad A_2=54.
$$

The factors $n$ and 325 are prime to three. Each power of three up to $n-1$ contributes at most one to the valuation of the binomial coefficient by subtraction of factorial floors. Hence
$$
v_3(H)\le 1+r+\lfloor\log_3(n-1)\rfloor<n.
$$
For the last inequality, $3^m\ge 3m$ gives $n-1\le 3m+1<3^{m+1}$ and $1+r+m<3m+r$. So this class cannot be a union of groups of size $3^n$. In particular any partition of the whole set into the requested groups must mix histograms somewhere. For $n=4$ this class already has size $4\cdot3\cdot325\cdot9=35100$, which is divisible by 27 but not 81.

## Reproduction

- `python3 -I -B verify.py` tests exact counts, marked columns and inverse examples through $n=300$. It enumerates all 4,555 initial placements through $n=2$, including the empty one. An independent coefficient calculation uses the paper's equations (9), (11) and (15), then $[z^n]A(z)^n$, through $n=80$. All 198 eligible histogram classes through $n=300$ fail the divisibility test as predicted.
- `lean -DwarningAsError=true Board.lean` with Lean 4.37.1 checks the remainder bound, quota arithmetic, local digit inverses, their bounds and a gcd fact. The counting bijection, the prime-power accounting and the tree obstruction are written arguments.

This is a proposed answer to the alternative-model part. The broader question about systematic local rules is still open here.
