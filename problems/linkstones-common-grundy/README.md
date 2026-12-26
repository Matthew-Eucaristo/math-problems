# Grundy values when the hidden vertices share a frontier

[Oginuma and Shinoda, LinkStones, §6, p. 12](https://arxiv.org/pdf/2612.31793v1#page=12) ask for Sprague–Grundy values. Here is an exact formula for a family of positions after the opening. It allows arbitrary edges among hidden vertices, including cliques. The question for general positions remains open.

Call a vacant vertex **available** if it neighbors an occupied vertex. A turn occupies any nonempty subset of the vertices available before the turn. The last move wins. The Grundy value of a position is the smallest nonnegative integer absent from its option values.

Suppose the $w\ge1$ unavailable vertices all have the same nonempty set of $b$ neighbors among the available vertices. Let $i$ count the other available vertices. Then the Grundy value is

$$
g(w,b,i)=
\begin{cases}
i & i<w,\\
w+b+i & i\ge w.
\end{cases}
$$

For example, when three hidden vertices have two common available neighbors, the value jumps from 2 to 8 at the third other available vertex.

| $i$ | 0 | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- | --- |
| $g(3,2,i)$ | 0 | 1 | 2 | 8 | 9 | 10 |

## Proof by the options

If every vacancy is available, the value equals the number of vacancies, since a move leaves any smaller count. Now put $N=w+b+i$.

* Taking any common neighbor makes all the hidden vertices available. Such moves can take any count from one through $b+i$ by choosing a common neighbor first and filling the rest arbitrarily. This gives every option value in $[w,N-1]$.
* Taking only other available vertices leaves the hidden group unchanged. These moves give precisely $g(w,b,j)$ for $0\le j<i$.

Induct on $i$. If $i<w$ the second group fills $0$ through $i-1$, leaving $i$ missing. If $i\ge w$ the second group fills $0$ through $w-1$, and all its remaining values are below $N$. Together the two groups fill exactly $0$ through $N-1$. This proves both branches.

## Verification

[Grundy.lean](Grundy.lean) encodes the two move types on counts, proves every stated remaining count is possible and verifies both the minimum-excluded recurrence and uniqueness. The reduction from graphs to counts is justified above. [verify.py](verify.py) instead computes the full game tree on occupied vertex sets. It checks all 6,534 qualifying positions with hidden vertices on the 1,099 labelled simple graphs of orders one through five, including disconnected graphs and positions not necessarily reached from an opening.

Run here with Lean 4.37.1 and Python 3.10 or later.

~~~sh
lean -DwarningAsError=true Grundy.lean
python3 verify.py
~~~
