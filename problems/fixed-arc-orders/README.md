# A fixed number of comparisons gives a polynomial

Left to Solve already credits proofs for [A147796 by @ivillar](https://github.com/lefttosolve2/open-math-agents/pull/30023), [A147817 by @ivillar](https://github.com/lefttosolve2/open-math-agents/pull/30153) and [A147821 by @caa1982](https://github.com/lefttosolve2/open-math-agents/pull/30158). Here we derive the counting polynomials from the combinatorial objects and treat all fixed numbers of arcs together.

On $n$ labeled objects choose $k$ distinct statements $i<j$, with $i\ne j$. Count each set once if some total order satisfies it. Write $D_k(n)$ for the count. We count the statements actually chosen, without adding their transitive consequences. For instance $1<2,2<3$ is a set of two statements.

Orient each chosen pair from the smaller to the larger object in the statement. A directed cycle precludes a consistent ordering. Conversely every nonempty acyclic digraph has a source, since following predecessors indefinitely would give a cycle. Repeatedly deleting a source gives the required ordering. This identifies the counts with the columns of Vladeta Jovovic's [A081064](https://oeis.org/A081064), as discussed in the entries by Petros Hadjicostas.

## The general formula

Let $B_{k,j}$ count acyclic digraphs with $k$ arcs on $j$ specified vertices, none isolated. The endpoints occupy at most $2k$ vertices. Choosing them gives
$$D_k(n)=\sum_{j=0}^{2k} B_{k,j}\binom nj.$$
In particular $B_{k,2k}=(2k)!/k!$, since disjoint directed arcs can be read from an ordered list of all endpoints, dividing only by the order of the arcs. Thus $D_k$ has degree **exactly** $2k$ with leading coefficient $1/k!$.

Summing the binomial series, including zero counts before the first possible index, gives
$$\sum_{n\ge0}D_k(n)x^n=\frac{P_k(x)}{(1-x)^{2k+1}},\qquad
P_k(x)=\sum_{j=0}^{2k} B_{k,j}x^j(1-x)^{2k-j}.$$
The numerator at one is $B_{k,2k}>0$, so this denominator is reduced. In particular the shortest eventual homogeneous linear recurrence with constant coefficients has order $2k+1$. Any shorter one would multiply the series into a polynomial using a smaller denominator. Coefficient comparison gives the recurrence for every $n\ge 2k+1$,
$$D_k(n)=\sum_{i=1}^{2k+1}(-1)^{i-1}\binom{2k+1}{i}D_k(n-i).$$

## Computing the small table from the counting problem

Let $F_n(y)=\sum_k D_k(n)y^k$ with $F_0=1$. Apply inclusion–exclusion to the events that particular vertices have indegree zero. If a prescribed set of $s$ vertices consists of sources, arcs leaving that set can be chosen freely, and the rest is an arbitrary acyclic digraph. This is the source recurrence also encoded in A081064,
$$F_n(y)=\sum_{s=1}^n (-1)^{s-1}\binom ns (1+y)^{s(n-s)}F_{n-s}(y).$$
Truncate at degree $k$ and stop at $n=2k$. Subtract cases with isolated vertices by binomial inversion, or equivalently take successive forward differences at zero to obtain $B_{k,j}$.

| $k$ | First $j$ | Counts $B_{k,j}$ in increasing order through $2k$ |
|---|---:|---|
| 3 | 3 | 6, 128, 240, 120 |
| 4 | 4 | 186, 2120, 5280, 5040, 1680 |
| 5 | 4 | 108, 5640, 48492, 140280, 188160, 120960, 30240 |

For instance on five vertices with five arcs, the count is $5640+5\cdot108=6180$. Substitution into $P_k$ gives Colin Barker's conjectured numerators in R. H. Hardin's entries.

| Entry | Numerator | Recurrence valid from |
|---|---|---|
| [A147796](https://oeis.org/A147796) | $2x^3(3+55x+x^2+x^3)$ | 7 |
| [A147817](https://oeis.org/A147817) | $2x^4(93+688x+18x^2+48x^3-7x^4)$ | 9 |
| [A147821](https://oeis.org/A147821) | $12x^4(9+416x+1826x^2+46x^3+291x^4-78x^5+10x^6)$ | 11 |

Expanding the binomial basis also gives the entry polynomials
$$D_3(n)=\binom n3(n^3-5n-6),\qquad
D_4(n)=\binom n4(n^4+2n^3-5n^2-22n-30),$$
$$D_5(n)=\frac{n(n-1)(n-2)(n-3)}{120}
(n^6+n^5-15n^4-45n^3-4n^2+326n+900).$$
Hadjicostas gives the three-arc polynomial and a direct proof. Václav Kotesovec gives the four- and five-arc polynomials. These are the definitions used in the corresponding Left to Solve files. The endpoint argument and source calculation justify their use for the original combinatorial question.

## Independent evaluation

Instead of inclusion–exclusion, count by the **exact** first layer of $s$ sources. If the remaining graph has $t$ sources, each of those $t$ must receive at least one arc from the removed layer. Other vertices can receive any subset. For a fixed layer and fixed remaining graph the factor is
$$((1+y)^s-1)^t(1+y)^{s(n-s-t)}.$$
Choose the layer in $\binom ns$ ways. Starting with the empty graph at zero sources this gives a second calculation with nonnegative integer coefficients.

[verify.py](verify.py) compares both calculations through 20 vertices and 15 arcs, then directly tests subsets of up to five arcs on up to five vertices for the three columns of interest. It also certifies the related polynomials recorded by Kotesovec for [six](https://oeis.org/A147860), [seven](https://oeis.org/A147872), [eight](https://oeis.org/A147881), [nine](https://oeis.org/A147883) and [ten](https://oeis.org/A147964) arcs. The code lists their coefficients in descending order. Equality at $0,\ldots,2k$ suffices because both polynomials have degree at most $2k$. This is one method for the whole family.

[Differences.lean](Differences.lean) checks the three recurrence identities for integer polynomials after multiplying by $k!$ and shifting indices forward. The acyclic graph counts, degree bound and series argument are written proofs. Run `lean -DwarningAsError=true Differences.lean` and `python3 -I -B verify.py`. Pass a path to an OEIS export containing `seq` as the optional argument for record comparisons.

This note adapts statements and formulas from the OEIS Foundation and contributors under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The derivations and checks were added here. No priority or upstream acceptance is claimed.
