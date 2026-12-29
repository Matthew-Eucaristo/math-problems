# Why two copies suffice for a periodic snake

A snake visits distinct lattice cells in unit steps. The only pairs of cells sharing a side are the ones visited consecutively. A single valid word can fail at the join. For example, $ENNW$ is a snake, but the next $E$ returns to a visited cell.

**Answer to [Marikov, Section 8, Problem 4](https://arxiv.org/pdf/2612.24925v1#page=9).** For every nonempty move word $Q$,
$$ QQ\text{ is a snake}\quad\Longleftrightarrow\quad
Q\text{ repeated in both directions is a snake}.$$
This gives the requested one-sided conclusion too. The paper credits the assertion to Yann David in 1997 and reports testing through length 20.

## Roll one period into a loop

Suppose $QQ$ passes the test. Write $m=|Q|$, $p_0=0,p_1,\ldots,p_m=v$ for the first copy. Then $v\ne0$. If $\|v\|_1=1$, its endpoints touch, forcing $m=1$, which works. Assume $\|v\|_1\ge2$.

Identify points of the plane differing by an integer multiple of $v$. The result is a cylinder. Walking from $p$ to $p+kv$ makes a closed curve on this cylinder with winding number $k$. A simple closed curve can wind at most once in absolute value. Indeed, in coordinates with $v=(1,0)$, the map
$$(x,y)\longmapsto e^y(\cos(2\pi x),\sin(2\pi x))$$
identifies the cylinder with the punctured plane. The index of a simple closed curve about the missing point is $0$ outside and $\pm1$ inside, by the winding number form of the Jordan curve theorem.

The projected unit grid is still an embedded graph, possibly with parallel edges. Translates by integer vectors can only make two grid edges meet at endpoints or coincide exactly. No edge becomes a loop under our norm assumption.

## First rule out a return

If two of $p_0,\ldots,p_{m-1}$ have the same projection, choose such a pair $p_i,p_j$ with $i<j$ and $j-i$ minimal. Write $p_j=p_i+kv$. The cases $k=0,\pm1$ would repeat a cell in $QQ$.

The projected subpath closes and has no further repeated vertex. It cannot traverse one edge and immediately reverse it, since that would reverse the lifted step too. Hence it is a simple closed curve, even in the case of two distinct parallel edges. Its winding has absolute value at least two, a contradiction. The doubly infinite lift therefore has no repeated cell.

## Now rule out a stray contact

Two distinct translates of the same representative cannot be neighbors since $\|v\|_1\ge2$. After translation and ordering the representatives, any other contact is between $p_j$ and $p_i+kv$ with $0\le i<j<m$. For $k=0,\pm1$ both cells occur, with their correct time difference, in a translate of $QQ$. Only consecutive contact is possible.

For $|k|\ge2$, follow the projected path from $p_i$ to $p_j$ and close it by the unit edge to $p_i+kv$. The arc has distinct projected vertices. The closing edge can coincide with one of its edges only if the arc has one step and we retrace it, which would give $k=0$. Thus we again have a simple loop with impossible winding. This excludes every distant contact. The converse follows by taking a finite segment.

## How to test a proposed period

Walk $QQ$ once, storing the visited cells in a set. Each new cell must be fresh and must have exactly one neighbor in the set, namely its predecessor. This takes linearly many dictionary operations. For a further list of forbidden move factors of maximum length $l$, check each factor starting in the first period, extending the word by $l-1$ moves as needed.

| Length | Snakes starting east | Repeatable |
|---|---:|---:|
| 4 | 17 | 15 |
| 8 | 561 | 351 |
| 12 | 17,753 | 9,645 |

Run `python3 -IB verify.py` for a [direct translate check](verify.py) of 30,700 snakes through length 12. A failure between representatives forces $|k|\|v\|_1\le m$ by the triangle inequality. Run `python3 -IB independent.py` for a [quotient calculation](independent.py) on 118,096 nonbacktracking words through length 10. It counts the four possible neighboring **cells** separately even if two project to the same vertex. The finite checks illustrate the proof.
