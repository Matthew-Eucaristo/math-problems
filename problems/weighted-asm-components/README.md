# When do two boundary events reinforce one another?

**Q324.** Proposed answer to Takeyoshi Kogiso, [§9, question (3)](https://arxiv.org/pdf/2612.38378v1#page=14). We obtain a connected-subgraph expansion for the reweighted alternating sign matrix polynomial. For positive real $u,v$ and every fixed $n\ge3$, all its two-site determinants have nonnegative coefficients in the threshold variables **if and only if** $v\ge\max(1,u)$. In particular this includes $u=\lambda,\ v=1+\lambda$ for $\lambda>0$.

## The problem in two copies

A monotone triangle has increasing rows, bottom row $1,\ldots,n$, and $L\le X\le R$ at each position $X$ with children $L,R$ immediately below. Its local weight is $1$ for $X=L$, $u$ for $X=R$ and $v$ otherwise. Its ideal $I$ consists of the true variable thresholds $X\ge k$ of [Definition 7.1](https://arxiv.org/pdf/2612.38378v1#page=9). Write $y_I=\prod_{i\in I} y_i$. The polynomial $H_n$ sums $y_I$ times the product of local weights. At two distinct thresholds write

$$H_n=A+y_j B+y_i C+y_i y_j E,\qquad K_{ij}=AE-BC.$$

Group the ordered pairs of ideals as in [Theorem 4.3](https://arxiv.org/pdf/2612.38378v1#page=4) by intersection $H$ and union $U$. Both $i,j$ must belong to $D=U\setminus H$. Let $\mathcal C$ be the components of the comparability graph on $D$. Each component goes to one copy or the other. These choices are independent because any predecessor in $U$ of a member of $D$ lies in $H$ or in its own component. The component of $i$ is fixed in the second copy. The determinant takes sign $+$ if the component of $j$ makes the same choice and $-$ otherwise.

## Where the extra edges come from

Write $X^-,X^+$ for a position's values in the triangles of $H,U$. All variable thresholds of a single position in $D$ form a chain. Hence a varying position has a unique owning component, which decides which copy gets its higher value.

Inspect each of the two inequalities at each position, written $P\le Q$.

* If one position is fixed or the owners agree, the number of equalities across the two copies is constant. Count these equalities in the two extreme triangles. Let $l_X,r_X$ count them for the left and right inequalities at $X$.
* With distinct owners one must have $P^+\le Q^-$, since the choices are independent. A strict gap never gives equality. At a **touch** $P^+=Q^-$, exactly one equality occurs when the owners choose opposite copies, and none occurs otherwise. Draw an edge between the owners. Label it $w_e=1$ for a left touch and $w_e=u$ for a right touch. Keep parallel edges.

Let $d_X$ count the touch edges made at $X$. Then $l_X+r_X+d_X\le2$. Indeed, choose all owners of its touching children opposite to the owner of $X$ simultaneously. Each copy can have at most one equality at $X$ because its children are strictly ordered. Define

$$M=\prod_X u^{r_X}v^{2-l_X-r_X-d_X}.$$

At a given assignment the weight of the two triangles together is $M$ times a product over edges. Each edge contributes $w_e$ for opposite choices and $v$ for the same choice. This follows by counting the equalities at each position and giving every remaining slot weight $v$. No division is needed.

## The formula

For each pair $H\subseteq U$ as above let $G=(\mathcal C,\mathcal E)$ be the resulting multigraph. For $F\subseteq\mathcal E$ let $c(F)$ count components of the spanning subgraph, including isolated vertices. Write $i\sim_F j$ when their owners are connected, including identical owners. Then

$$
K_{ij}=\sum_{H,U}y_H^2 y_{D\setminus\{i,j\}} M
\sum_{\substack{F\subseteq\mathcal E\\ i\sim_F j}}
2^{c(F)-1}\prod_{e\in F}(v-w_e)\prod_{e\notin F}w_e .
$$

Expand each edge weight as $w_e+(v-w_e)[\text{same choice}]$. Selecting the second term forces agreement along that edge. If the owners are disconnected, flipping the component of $j$ cancels the two determinant signs. Otherwise all signs are positive and exactly $2^{c(F)-1}$ choices remain. This is the usual two-state random-cluster expansion applied to the contact graph constructed above. At $u=v=1$ only the empty edge set contributes and we recover Theorem 4.3.

## Sharpness in order three

Use $a,b,c,d$ from Example 7.11 of the source. The seven ideals give

$$H_3=1+u(a+b)+uvab+u^2ab(c+d)+u^3abcd.$$

The constant coefficient of $K_{ab}$ is $u(v-u)$. Since $K_{cd}=u^3ab(1+u(a+b)+uvab)-u^4a^2b^2$, its coefficient of $a^2b^2$ is $u^4(v-1)$. Those two terms force both inequalities. In higher orders set to zero the variable thresholds at rows three and below, and all top thresholds above three. The rows from three down are now $1,\ldots,r$ and have unit local weights where applicable. The same two coefficients survive. The expansion proves sufficiency. The sign claim concerns coefficients in $y$ for fixed positive parameters, and makes no claim of positivity as polynomials in $u,v$.

## Independent check

Run `python3 -IB verify.py`. [The program](verify.py) enumerates the 7, 42 and 429 monotone triangles in orders 3, 4 and 5 by interlacing. It compares direct signed pairs in the determinant with a separate expansion over edges. Each comparison checks an entire polynomial in $u,v$ at a specified threshold monomial. The 1,050,810 comparisons include all boundary pairs and all possible nonzero monomial locations in those orders. In order five, 1,530 intervals have parallel edges. These finite checks supplement the general proof.
