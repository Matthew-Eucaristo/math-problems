# A recursive misère comparison when the universe omits the unit

[Huntemann, Maciosowski and Milley, Open Problem 4.1, p. 21](https://arxiv.org/pdf/2612.41240v1#page=21) asks for a comparison test using P-free games of the dicot universe or another universe without the integers. With the paper's **literal** definition on [p. 4](https://arxiv.org/pdf/2612.41240v1#page=4), the only P-free test game in any such universe is zero. Thus the test reduces to the outcomes of the two input games themselves. This answers the question for short games with that definition.

## Why only zero survives

A short game is a finite tree with options for Left and Right. In misère play whoever has no move wins. A P-position is one where the player who moves first loses, whichever player that is. A form is P-free if none of its subpositions, including the form itself, is a P-position.

Every nonempty hereditary universe contains the terminal form $0$. If it omits some integer it must omit $1$, since addition of copies of $1$ and conjugation would supply all integers. It also omits the conjugate $\overline{1}$. This reasoning concerns literal game forms.

In a nonterminal game, choose a nonterminal subposition of smallest height. Every option there is $0$, leaving only three possibilities because options are sets.

| Left can move | Right can move | Form | Reason excluded |
| --- | --- | --- | --- |
| yes | no | $1$ | Heredity would put $1$ in the universe. |
| no | yes | $\overline{1}$ | Conjugation would put $1$ in the universe. |
| yes | yes | $\ast$ | Either starter moves to $0$ and loses. |

Therefore every nonterminal game in the universe has a P-subposition. Zero itself is P-free since either starter wins. Dicot games fall under the same argument because every nonterminal subposition has moves for both sides.

## Comparison algorithm

Define $W(G,p)$ recursively as true when player $p$ has no move at $G$, or has an option $H$ for which $W(H,\bar p)$ is false. By [Definition 1.1](https://arxiv.org/pdf/2612.41240v1#page=2), $G\ge_{\mathrm{pf}(U)} H$ holds precisely when Left does at least as well in both starting orders after adding each test game. The only addition is $0$, which creates no move. Return the conjunction

$$
(W(H,L)\Rightarrow W(G,L)) \quad\land\quad
(W(G,R)\Rightarrow W(H,R)).
$$

The inputs can be arbitrary short games. If both are themselves P-free members of $U$, both are zero. Memoizing by position and side evaluates the test in linear time in the combined game graphs, counting vertices and option edges.

## Verification

[Misere.lean](Misere.lean) proves the collapse and comparison including disjunctive addition on arbitrary game graphs with a decreasing natural height. Its family hypotheses are heredity, a zero and the exclusion of both unit forms, justified above. [verify.py](verify.py) independently enumerates the 220,898 forms omitting units through height three with at most three options per side at the root. It checks all 65,536 ordered comparisons of the 256 unrestricted games of height at most two.

Run here with Lean 4.37.1 and Python 3.10 or later.

~~~sh
lean -DwarningAsError=true Misere.lean
python3 verify.py
~~~
