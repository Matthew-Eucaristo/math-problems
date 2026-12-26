# A bounded test for every rounding exception on $K_{2,t}$

[Zhao, Yan and Lu, *List-color function thresholds for K₂,t and general graphs*, §6, PDF p. 21](https://arxiv.org/pdf/2612.35800v1#page=21) ask which $t\ge4$ give exceptions to their rounding formula. Here is an exact criterion using a bounded number of integer comparisons in each exceptional window. It also gives a counting asymptotic. If $E(T)$ counts exceptions up to $T$, then

$$
E(T)\sim \frac{\sqrt T}{4\sqrt{\log 2}}.
$$

All logarithms are natural. This is a proposed solution with a written proof, local formal checks and reproducible computations. No claim of priority is made.

## How the test works

A vertex list specifies its allowed colors. In the complete bipartite graph $K_{2,t}$ the two vertices on the short side can be colored independently. Each of the other $t$ vertices must then avoid those two chosen colors. Counting the available choices separately is what makes the product formula below possible.

For a concrete example take $t=10$. The common three-color palette gives $3\cdot2^{10}+6=3078$ colorings. No assignment of three colors per vertex does worse, while the rounded prediction is four. This places 10 in the exception set. At $t=12$ the same rounded prediction holds, but three copies of each of the four regular list types below give 11,264 colorings against 12,294 from the common palette. So 12 is outside the set.

## Which integers are exceptions?

Put $R(t)=1+(1-2^{-4/t})^{-1/2}$ and $T_0(q)=4\log 2/[-\log(1-(q-1)^{-2})]$. By [Theorem 1.1, pp. 2–3](https://arxiv.org/pdf/2612.35800v1#page=2), only integers in a window

$$
T_0(q)<t<T_0(q)+3,\qquad q\ge3
$$

need testing. There $q=\lceil R(t)\rceil-1$. Indeed $T_0(q+1)-T_0(q)>3$ by the bounds $4\log 2\,((q-1)^2-1)\le T_0(q)\le4\log 2\,(q-1)^2$ from integrating $1/(1-x)$. No crossing is integral since $[q(q-2)/(q-1)^2]^t=1/16$ is impossible in lowest terms. To test $T_0(q)<t$ use $16[q(q-2)]^t<(q-1)^{2t}$.

In the window the threshold is either $q$ or $q+1$. The exception, namely threshold $q$, occurs **if and only if every entry of the following bounded test is at least**

$$
P=q(q-1)^t+q(q-1)(q-2)^t.
$$

Use lists $A=C\cup\{x_1,x_2\}$ and $B=C\cup\{y_1,y_2\}$ on the two-vertex side, with $|C|=q-2$ and four distinct private colors outside $C$. Form $t$ lists on the other side as follows.

1. Use at most two missing occurrences of common colors altogether. A list missing one common color has three private colors. A list missing two has all four. Use at most two designated common colors to account for the omissions, allowing repetition across lists.
2. Among lists containing all of $C$, at most three are pure, meaning they contain both $x$ colors or both $y$ colors.
3. All remaining lists have type $ij$, containing $C,x_i,y_j$. Write $a,b,c,d$ for their multiplicities in order $11,12,21,22$. Use all nonnegative solutions with the required total and

$$
|a-d|\le4,\qquad |b-c|\le4,\qquad |a+d-b-c|\le44.
$$

For each entry evaluate the exact coloring count

$$
\sum_{u\in A,\ v\in B}\ \prod_{i=1}^t (q-|\{u,v\}\cap C_i|),
$$

where $C_i$ are the constructed lists. This follows by first coloring the two-vertex side. The three signed differences and the total determine the four multiplicities. The unmarked common colors are interchangeable, with equal and unequal pairs counted separately. Hence the number of patterns and integer powers to compare is bounded independently of $t$. The bit lengths still grow.

| $q$ | Window integers | Exceptions |
|---:|---|---|
| 3 | 10, 11, 12 | 10, 11 |
| 4 | 24, 25, 26 | 24, 25 |
| 5 | 43, 44, 45 | 43 |
| 6 | 68, 69, 70 | 68, 69 |
| 7 | 99, 100, 101 | 99 |
| 8 | 135, 136, 137 | 135 |
| 9 | 177, 178, 179 | none |

## Why only these lists can matter

In the window let $y=1/(q-1)$, $z=1-y^2$, $w=z^{t/4}$ and $\epsilon=(1-y)^t$. Thus

$$
0<y\le1/2,\qquad w>\tfrac12 z^{3/4}\ge 2/5,\qquad
\epsilon\le y^2/64.
$$

The last inequality is [Lemma A.1(ii)](https://arxiv.org/pdf/2612.35800v1#page=23) evaluated above the crossing. Write $\alpha=(1-y)^{1/2}z^{-1/4}$ and $\beta=(1-y)z^{-1/4}$, called $A_y,B_y$ in the paper. We use $\alpha\ge1-y/2$ from Lemma A.1(i), $\beta\ge1-y$ and $\log(1-y)\ge-3y/2$. The logarithm bound follows from the chord on $[0,1/2]$.

Start with arbitrary $q$-element lists $A,B$ and let $r=q-|A\cap B|$. As in [§3, p. 6](https://arxiv.org/pdf/2612.35800v1#page=6), we may take $C_i\subseteq A\cup B$, replacing external colors by unused members of the union without increasing the count. Let $Z$ count omitted occurrences from $A\cap B$. Write $\Delta$ for the list count minus $P$, divided by $(q-1)^t$.

For $r=0$ the count is ordinary. For $r=1$, [Lemma 3.1 and the first case on p. 8](https://arxiv.org/pdf/2612.35800v1#page=8) give $\Delta\ge yZ-1+(1-y)^Z\ge0$ for every $t$. For $r\ge3$, the algebra of equation (3.7) gives

$$
\Delta/r\ge yZ/r-1+r w\beta^{Z/r}-(r-1)\epsilon.
$$

The inequality uses only Lemma 3.1, before restricting $w$ by the crossing. Since $Z/r\le t$ and $w\beta^t=\epsilon$, decrease $r$ to 3 in the last two terms while holding $Z/r$ fixed. With $v=yZ/r$, the result is at least

$$
v-1+\tfrac65 e^{-3v/2}-2\epsilon
\ \ge\ \tfrac23(1+\log(9/5))-1-2\epsilon>0.
$$

The middle bound minimizes the elementary function, and $\log(9/5)\ge4/7$ by $\log x\ge2(x-1)/(x+1)$ for $x\ge1$.

### Only two omissions

It remains to treat $r=2$. Let $n_j$ count lists omitting exactly $j$ common colors for $j=1,2$, let $p$ count pure lists, and put $u=Z/2=(n_1+2n_2)/2$. Call the four pairs $(x_i,y_j)$ the quartet. Denote their normalized contributions by $W_{ij}$ and their geometric mean by $G$. Common diagonal pairs contribute at least $q-2+yZ$ by Bernoulli. Every remaining nonquartet pair contributes at least $\epsilon$. Subtracting the ordinary count gives

$$
\Delta\ge yZ-2+\sum W_{ij}-2\epsilon,\qquad
G=w z^{-p/4}\alpha^{n_1}\beta^{n_2}.
$$

For the product formula, a regular list contributes normalized factors $1-y,1+y,1,1$ in some order, a pure list contributes four ones, and a list missing $j$ common colors contributes $2j$ factors $1-y$ and otherwise ones.

If $u\ge2$, then $\alpha^2\ge\beta$ gives

$$
\Delta\ge 2uy-2+2z^{3/4}\beta^u-2\epsilon.
$$

This lower bound increases in $u$ on that range. Indeed $z^{3/4}\beta^u\le z^{1/4}(1-y)^2$ and $-\log\beta\le y/(1-y)$. At $u=2$ it is positive since $z^{1/4}\ge1-3y^2/10$ and

$$
4y-2+2(1-3y^2/10)(1-y)^2\ge 7y^2/5.
$$

The fourth-root estimate follows from the chord of $(1-x)^{1/4}$ for $0\le x\le1/4$. If $Z=3$, at least two lists have omissions, hence $4G\ge2z^{1/4}(1-y)^{3/2}$. Taylor's formula gives $(1-y)^{3/2}\ge1-3y/2+3y^2/8$, so $4G\ge 2-3y+3y^2/20$. Again $\Delta>0$.

We can now assume $Z\le2$. The product inequality gives $\alpha^{n_1}\beta^{n_2}\ge1-uy\ge1/2$. If $p\ge4$, then $4G\ge2z^{-1/4}(1-uy)$ and $z^{-1/4}\ge1+y^2/4$, forcing $\Delta>0$.

### Balancing opposite cells

Group the quartet as $11,22$ and $12,21$. For each pair $i$ let $D_i$ be the logarithm of the ratio of its two contributions. It is the corresponding signed difference $a-d$ or $b-c$ times $\log((1-y)/(1+y))$, plus at most two signed terms $\log(1-y)$ from lists omitting one common color.

If either difference has magnitude at least five, $|D_i|\ge 10y-3y=7y$, since $\log((1+y)/(1-y))\ge2y$. Applying AM–GM to the two pair sums yields

$$
\sum W_{ij}\ge4G\sqrt{\cosh(D_1/2)\cosh(D_2/2)}
\ge4G(1+2y^2).
$$

Here $\cosh(D_i/2)\ge1+49y^2/8\ge(1+2y^2)^2$. Since $4G\ge2(1-y^2)(1-uy)$ and $(1-y^2)(1+2y^2)\ge1+y^2/2$, we get $\Delta>0$.

Finally suppose both differences have magnitude at most four. The pair sums are exactly

$$
P_i=2(1-y)^{Z/2}z^{L_i/2}\cosh(D_i/2),
\qquad (L_1,L_2)=(a+d,b+c).
$$

Each list with one omission puts one factor $1-y$ in each opposite pair, and with two omissions puts two in each. We have $|D_i|\le4(5y/2)+3y=13y$. If $L_1-L_2\ge45$, then

$$
P_1/P_2\le z^{45/2}\exp(169y^2/8)
\le z^{45/2-169/8}<z.
$$

We used $\cosh x\le e^{x^2/2}$ and $-\log z\ge y^2$. Both $a,d$ are positive, so replace one copy each of types $11,22$ by $12,21$. This preserves the row and column sums and every nonquartet contribution. The quartet sum decreases strictly from $P_1+P_2$ to $P_1/z+zP_2$. The reverse exchange handles the opposite disparity. Iteration proves the final bound on $|L_1-L_2|$. Thus any negative deficit is witnessed by the bounded test, proving both directions.

## Counting the exceptions

Write $\delta=t-T_0(q)\in(0,3)$. In the bounded family let $M$ count unordered pairs of omissions of the same common color. Write $D_i=-h_i y+O(y^2)$ where $h_i$ is twice the signed regular difference plus one signed unit per single omission. The two $h_i$ both have parity $n_1$.

The common diagonal contribution is $q-2+yZ+My^2$. Each private color occurs in $t/2+O(1)$ regular lists. Thus every other nonquartet contribution and the ordinary off-diagonal total, even after summing over $O(q^2)$ pairs, are exponentially small in $q$. Using $z^{T_0(q)/4}=1/2$ in the pair sums above gives the uniform expansion

$$
\Delta=y^2\left[
-\delta/2+(p+n_1+n_2)/2+Z(Z-2)/4
+(h_1^2+h_2^2)/8+M
\right]+O(y^3).
$$

Indeed the two terms proportional to $L_1-L_2$ cancel on summing. All differences, omission counts and $\delta$ are bounded, so the errors are uniform.

Apart from $-\delta/2$, the minimum coefficient is exactly $(t\bmod 2)/2$. For $Z=1$ both $h_i$ are odd, giving at least $1/2$. For $Z=2$ at least one list has omissions, again giving at least $1/2$. With $Z=0$ the relevant quantity is $(p+(a-d)^2+(b-c)^2)/2$, whose doubled value has parity $t$. The bound is attained by taking $p=0$, opposite differences zero for even $t$, or zero and one for odd $t$, and balancing the pair totals.

Consequently, outside crossings within any fixed small distance of an integer, for all sufficiently large $q$ the sole possible exception is the first integer above the crossing, and it is exceptional precisely when odd. Now

$$
T_0(q)=4(\log 2)(q-1)^2-2\log 2+O(q^{-2}).
$$

By Weyl's polynomial equidistribution theorem, these crossings are uniformly distributed modulo two, since $2\log 2$ is irrational and a vanishing perturbation preserves equidistribution. Irrationality also follows directly from the transcendence of $e$. Shrinking the excluded distance to zero, the number of exceptions per crossing averages $1/2$, since there are at most three in each window. There are asymptotically $\sqrt T/(2\sqrt{\log 2})$ crossings up to $T$, giving the claimed asymptotic.

## Verification scope

Run `python3 verify.py 10 11 12` to obtain the threshold and exception flag for each input. The implementation permutes the private colors and exchanges sides to normalize the first single omission. For a second single omission the missing private color is the same, the other on that side, or one on the opposite side. Omissions of common colors may coincide or differ. This covers all patterns. For fixed signed differences only the quartet depends on the two pair totals, so the program minimizes that sum first.

Run `python3 verify.py` for the table, explicit reconstruction of witnesses, 700 seeded comparisons of grouped and literal counts, and an independent exhaustive count of all reduced $r=2$ assignments at the first crossing. `lean Balance.lean` with Lean 4.37.1 checks local list products, feasibility of the balancing step, the integer comparison that makes it profitable, the parity identity in the asymptotic argument and the seven window starting points. The analysis, reduction to the bounded family and equidistribution argument are written proofs.
