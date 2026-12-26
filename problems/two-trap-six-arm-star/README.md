# The exact two-trap value on a star with six equal arms

[Salim Rostami, The Booby Trap Game on Trees and Beyond, Proposition 7 and §7](https://arxiv.org/pdf/2612.38048v1#page=34) gives a lower bound on this star. **The bound is tight.** When the star has total length one, the unrestricted value is $10/87$. By Proposition 7 the best single connected partition gives $1/9$, hence retains $29/30$ of the optimum. This settles the example and leaves the worst loss over arbitrary trees open.

The attacker chooses a connected set on a metric tree, earning its length if it avoids both hidden point traps and zero otherwise. Measure distance in units of **one arm** until the last step. The target in these units is $20/29$.

## Strategies at a glance

| Side | Probability | Action |
| --- | --- | --- |
| Attack | $24/29$ | One uniform arm without the center |
| Attack | $5/29$ | Two uniform distinct arms with the center |
| Defense | $4/29$ | The center and a point on one uniform arm |
| Defense | $25/29$ | A point on each of two uniform distinct arms |

Every random point on an arm is independently uniform on its first $9/20$ units measured from the center. This concentration near the center is what protects against connected sets spanning several short prefixes.

The attack is Rostami's. A center trap leaves at least five safe singleton attacks, giving $(24/29)(5/6)=20/29$. With no center trap at least four singleton attacks and six pair attacks survive. This gives at least $(24/29)(4/6)+2(5/29)(6/15)=20/29$.

## Matching defense

**Away from the center.** A connected attack lies in one arm, in an interval of length $x$. Its intersection with the first $9/20$ units has length at least $x-11/20$, so a point sampled there hits with probability at least $(20x-11)/9$. The defense samples that arm with probability $(4+2\cdot25)/(29\cdot6)=9/29$. The expected reward, multiplied by 29, is therefore at most

$$
x(40-20x)=20-20(1-x)^2\le20.
$$

This upper bound remains valid for small intervals where the lower bound on hitting is negative.

**Through the center.** A connected attack takes prefixes of the six arms. Call a prefix saturated if it reaches $9/20$ in length. Write $k$ for their number and $u$ for the total length of the shorter prefixes. Endpoints of these intervals do not affect continuous sampling. The attack has length at most $k+u$.

Only the defense choosing two distinct arms can miss. Order its two choices uniformly. Neither can be on a saturated arm, so $k\ge5$ gives zero. Otherwise the first point survives on an unsaturated arm with probability $(6-k-20u/9)/6$. Conditional on its arm, at most $5-k$ of the five remaining arms are unsaturated. Ignoring the chance of a hit on a short prefix on the second arm gives the upper bound

$$
(k+u)\frac{25}{29}\frac{6-k-20u/9}{6}\frac{5-k}{5}.
$$

For this to be at most $20/29$, it suffices that $P=(k+u)(5-k)(9(6-k)-20u)\le216$. The slack is nonnegative for every $u\ge0$.

| $k$ | $216-P$ |
| --- | --- |
| 0 | $135/4+(20u-27)^2/4$ |
| 1 | $19/4+5(8u-5)^2/4$ |
| 2 | $12u+60u^2$ |
| 3 | $54+66u+40u^2$ |
| 4 | $144+62u+20u^2$ |

Both players attain their target. Dividing by six gives $10/87$ for total length one.

## Verification

[Defense.lean](Defense.lean) proves the interval and central payoff inequalities over ordered fields and the integer count for the lower bound. The geometry and probability model are justified in the written proof. [verify.py](verify.py) enumerates both sampled arms, including the second point's hit probability. Exact checks cover 28 trap placement types, 5,050 intervals on a hundredth grid and 230,230 unordered central profiles on a twentieth grid.

Run here with Lean 4.37.1 and Python 3.10 or later.

~~~sh
lean -DwarningAsError=true Defense.lean
python3 verify.py
~~~
