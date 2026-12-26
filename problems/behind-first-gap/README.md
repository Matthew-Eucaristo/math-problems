# A first-round gap that behind-first cannot close

In [I. J. L. Diaz, Conjecture 18, p. 12](https://arxiv.org/pdf/2612.33660v1#page=12), behind-first gives the best remaining pick of each round to the player with the lowest cumulative gain, the next pick to the next lowest player, and so on. The conjecture predicts that the final range of gains is bounded by a constant times the spread of the last round. **The conditions of Eq. (19) permit a counterexample for each fixed number of players $n\ge2$.**

## A slowly decaying profile

Let $R$ be the number of rounds, $M=nR$, and use the following values indexed from zero.

$$
v_k=2-\frac{k}{20M}+w(k),\qquad
w(k)=\frac{\log 2}{\log(2k+2)}.
$$

These are positive and strictly decreasing. In [Eq. (19), p. 8](https://arxiv.org/pdf/2612.33660v1#page=8) take $a_M=1$ and $f_r(x)=2-x/20$. For $L=\log(2x+2)$,

$$
w'(x)=-\frac{\log 2}{(x+1)L^2},\qquad
w''(x)=\frac{\log 2}{(x+1)^2}\left(L^{-2}+2L^{-3}\right).
$$

Integrating over unit intervals once and twice gives the required first and second difference bounds at $\beta=0$. This exponent is sharp. The first difference is asymptotic in magnitude to $\log 2/(k\log^2 k)$, which fails the bound for every negative $\beta$.

## The entire tail cannot catch up

Call the first and last players in round one A and B. A starts ahead of B by at least $w(0)-w(1)=1/2$. In any later round B can gain on A only by that round's spread. Because the values decrease, the sum of these spreads is at most the drop from the first remaining pick to the last pick of the draft. This is the round obstruction of Eq. (22) applied to the chosen profile.

$$
\sum_{r=1}^{R-1}(v_{nr}-v_{nr+n-1})
\le v_n-v_{M-1}\le w(2)+1/20 < 9/20.
$$

The last inequality follows from $6^2>2^5$, hence $w(2)<2/5$. A finishes ahead by at least $1/20$, under **every** assignment giving each player one pick per round. For fixed $n$ the last spread goes to zero since

$$
v_{M-n}-v_{M-1}\le \frac{n-1}{20M}+w(M-n)\longrightarrow0.
$$

No fixed multiple of this spread can bound the final range. The same normalization multiplies both sides of the conjectured envy inequality. The counterexample concerns the stated upper bounds on differences. It leaves intact results with additional hypotheses that force catch-up.

## Two-player simulation

| Rounds | Final gain range | Last spread | Ratio |
| --- | --- | --- | --- |
| 4 | 0.399244 | 0.01889954 | 21.12 |
| 64 | 0.327781 | 0.00056768 | 577.41 |
| 1,024 | 0.306258 | 0.00002931 | 10,449.83 |
| 4,096 | 0.300270 | 0.00000700 | 42,882.88 |

## Verification

[Gap.lean](Gap.lean) proves the one-round estimate, the telescoping bound, its numerical specialization and the impossibility of any positive constant for a vanishing last spread. The analytic estimates on the displayed profile are given above. [verify.py](verify.py) uses 50-digit decimal arithmetic to run 210 actual behind-first drafts, breaking ties by player index.

Run here with Lean 4.37.1 and Python 3.11 or later.

~~~sh
lean -DwarningAsError=true Gap.lean
python3 verify.py
~~~
