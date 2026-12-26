# How close is the Prouhet order to optimal when a draft may stop early?

[I. J. L. Diaz, §IV E and Fig. 9](https://arxiv.org/pdf/2612.33660v1#page=17) asks whether the ratio to the best order stays bounded as the number of rounds grows. **Yes for each fixed number of players and both profiles in the search.** The decisive lower bound needs only the last two possible stops.

## The comparison

Fix $n\ge2$. Each round gives each player one pick in some order. A single schedule must serve all stops $R/2<r\le R$. At stop $r$ the $m=nr$ picks have values $f(k/m)$ for $0\le k<m$. In particular, the values of earlier picks are recomputed when the stop changes. Divide the range of player totals by the mean player total to get $\Delta_r$. The score to minimize is

$$
\max_{R/2<r\le R}(r/R)^2\Delta_r.
$$

The Prouhet order gives pick $k$ to the player numbered by the base-$n$ digit sum of $k$ modulo $n$, starting players at zero. It is round-based because the final digit runs through all residues. Here are the rates as $R$ grows, with constants allowed to depend on $n$.

| Profile | Optimal score | Prouhet score |
| --- | --- | --- |
| $(1-x)^2$ | $\Theta(R^{-3})$ | $\Theta(R^{-3})$ |
| $e^{-x}$ | $\Theta(R^{-2})$ | $\Theta(R^{-2})$ |

Throughout the window the weight lies between $1/4$ and one, and the mean player total is $\Theta(r)$. For example, at least half the picks have value at least $f(1/2)>0$.

## Upper bounds

In a full aligned block of $n^d$ picks, each player receives the same sum for any polynomial in the pick index of degree less than $d$. Indeed, expand into monomials in the $d$ varying digits. Each monomial omits some digit, and varying that digit alone visits every player while preserving the monomial.

* For the quadratic profile take $d=3$. All complete blocks cancel in player differences. The remaining fewer than $n^3$ picks have value at most $(n^3/m)^2$, giving gain range $O(m^{-2})$.
* For the exponential take $d=2$. In each complete block the constant and linear terms of Taylor expansion about its start cancel. The error per pick is bounded by $(n^2/m)^2/2$ because the second derivative is at most one. In the unfinished block every player receives the same number of picks, since it ends on a round boundary. After subtracting the block's starting value each remaining pick contributes at most $n^2/m$ in magnitude. The overall gain range is $O(m^{-1})$.

Dividing by the mean gives the asserted upper bounds.

## Quadratic lower bound by parity

Let $r=R-1$ with $R\ge3$. Use integer scores, summing the squares of distances $m-k$. If all players tie at $r$, compare those who receive distances 2 and 1 in the new round at $r+1$. Every earlier distance $d$ becomes $d+n$, increasing its square by $2nd+n^2$. The $n^2$ terms cancel between these players. Their new difference is even plus $2^2-1^2=3$, hence nonzero. At one stop the integer range is at least one. Dividing by the squared stop length and by the mean proves the lower bound.

## Exponential lower bound by controlling the earlier picks

Again set $r=R-1$. Select A and B who pick first and last in the new round. Let $F_s$ be A's gain minus B's at stop $s$, multiplied by $ns$. Each old round contributes a signed integral

$$
\int_{k_A}^{k_B} e^{-t/(ns)}\,dt
$$

with length at most $n-1$. At $s=r+1$ the fresh round contributes at least $a=(n-1)/e$. How much could changing $s$ offset this?

For fixed $t$ in an earlier round and $r\le s\le r+1$, write $y=t/(ns)$. The derivative with respect to $s$ is $ye^{-y}/s$. Since $ye^{-y}$ is increasing on $[0,1]$, the old integral changes by at most $a/r$ in magnitude. In the first $\lfloor r/2\rfloor$ rounds, $y\le1/2$, so the bound improves to $b/r$ where $b=(n-1)e^{-1/2}/2<a$.

At least a third of the $r\ge2$ old rounds satisfy the better bound. Their total change together with the other old rounds therefore has magnitude at most $(2a+b)/3$. Consequently

$$
F_{r+1}-F_r\ge(a-b)/3,\qquad
\max(|F_r|,|F_{r+1}|)\ge(a-b)/6.
$$

At one stop the unscaled gain range is at least $(a-b)/(6nR)$. Dividing by the mean and applying the stopping weight proves the lower bound. No optimality at a single preselected length follows from this argument.

## Verification

[Stopping.lean](Stopping.lean) proves the integer shift and parity argument and the ordered-field inequalities turning the derivative bounds into separation. The calculus and digit cancellation are written proofs above. [verify.py](verify.py) enumerates schedules through small horizons with the first round fixed by relabeling. It checks the adjacent-stop claims, computes actual optimum ratios and separately verifies the Prouhet block identities.

Run here with Lean 4.37.1 and Python 3.10 or later.

~~~sh
lean -DwarningAsError=true Stopping.lean
python3 verify.py
~~~
