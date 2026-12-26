# The closest cube-net cover misses two squares

[Left to Solve mse-104012](https://lefttosolve.com/p/mse-104012)
asks for the minimum symmetric difference between a $12\times12$
square and a nonoverlapping arrangement of cube nets. As permitted by
[the question](https://math.stackexchange.com/questions/104012),
**copies, rotations and reflections are unrestricted**. We work on the
square grid. Under this convention the minimum is **four**.

## A witness

The square is the inner $12\times12$ of this picture, with a one-cell
margin. Each letter is a complete six-square piece. Dots are empty.

```text
.A............
.AAAACCCEEEGG.
.AICCCEEEGGGK.
.IIIIMMMOGKKK.
.IQMMMOOOKKSS.
.QQQQOOUUSSSW.
.Q.XXUUUVSWWW.
.XXXTUVVVWW.R.
.XTTTVVPPRRRR.
.TTLLPPPNNNRJ.
.LLLHPNNNJJJJ.
.LHHHFFFDDDJB.
.HHFFFDDDBBBB.
............B.
```

Count rows and columns from zero inside the square. The two holes
are $(5,1),(6,10)$. Pieces A and B protrude at $(-1,0),(12,11)$.
The union has 144 cells. The witness has half-turn symmetry, but the
lower bound does not assume any symmetry of the arrangement.

## Why fewer edits are impossible

With $h$ holes, $e$ protruding cells and $p$ pieces,
$e-h=6(p-24)$. For $h+e<4$ this forces $p=24$ and
$h=e\in\{0,1\}$. Two finite checks suffice.

1. For a perfect cover choose the first empty cell in row-major order.
   In every completion it must be the first cell of its piece. Try each
   such piece contained in the free set, and cache the answer by free set.
   All branches fail. This visits 62,344 different states.
2. If $h=e=1$, the lone exterior square is adjacent to the board by
   connectivity. A rotation and possibly reflection put it in row $-1$,
   column 0 through 5. Keep all interior placements and all placements
   whose only exterior cell is in that range. Assign one Boolean variable
   per placement and one per possible hole. At each board cell require
   exactly one covering placement or that cell's hole variable. Require
   exactly one hole overall, exactly one protruding placement and at
   most one placement at each exterior cell. Any arrangement gives a
   satisfying assignment. Conversely a satisfying assignment specifies
   all its pieces and one hole. The generated formula with 5,967
   placements (215 protruding), 42,264 variables including auxiliaries
   and 108,453 clauses is unsatisfiable.

### Are all the nets included?

[verify.py](verify.py) grows all connected sets one edge at a time,
normalizing translation by the lexicographically first cell. Ordering
the cells along a spanning tree shows that every connected set occurs.
The 216 fixed hexominoes yield 64 oriented cube nets. The fold test
labels one square by a signed orthogonal frame, then propagates frames
using quarter turns across edges. A net uses each of the six outward
normals once and must assign the same frame along every path. Conversely
the propagated frames place each square on its own cube face with all
adjacencies glued along the required edges. The verifier checks every
letter separately. The placement loop includes every possible topmost
anchor, including row $-1$.

## Replay both parts

Use Python 3.10+ with assertions enabled. Save both Python files together.
The upper bound and perfect-cover exclusion use only the standard library.
The distance-two exclusion is a separate **computer-assisted proof**.
It uses the sequential counter encoding in python-sat and CaDiCaL 1.9.5.
The proof emitted for the CNF was independently accepted by
[DRAT-trim](https://github.com/marijnheule/drat-trim/tree/2e3b2dc0ecf938addbd779d42877b6ed69d9a985).
The checker verifies the unsatisfiability certificate. The translation
of the tiling problem into constraints is justified above.

```sh
python3 -I -B verify.py
uv run --no-project --with python-sat==1.9.dev27 python -I -B lower.py --proof-dir proof
drat-trim proof/lower.cnf proof/lower.drat
```

The CNF SHA-256 is
`da3cd8a50be8bcb5c4e85696abf06290db24dc8bdb30139e8e63482fecccd448`.
The solver may emit different valid traces. The question is paraphrased
from Math Stack Exchange question 104012 and the linked Left to Solve
record. Credit to the original question author and contributors under
[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
