"""Check the distance-two obstruction. Dependency: python-sat==1.9.dev27."""

from pathlib import Path
from argparse import ArgumentParser
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify import BOARD, placements
from pysat.card import CardEnc, EncType
from pysat.solvers import Solver
from pysat.formula import CNF


def encode():
    cells = {v: [] for v in sorted(BOARD)}
    outside = []
    count = 0
    for p in placements():
        ext = p - BOARD
        if len(ext) > 1:
            continue
        if ext:
            x, y = next(iter(ext))
            if x != -1 or y >= 6:
                continue
        count += 1
        if ext:
            outside.append(count)
        for s in sorted(p):
            cells.setdefault(s, []).append(count)
    top = count + 144
    holes = list(range(count + 1, top + 1))
    formula = CNF()

    def at_most_one(group):
        nonlocal top
        if len(group) < 2:
            return
        bound = CardEnc.atmost(group, bound=1, top_id=top, encoding=EncType.seqcounter)
        formula.extend(bound.clauses)
        top = bound.nv

    for (i, j), parts in cells.items():
        if (i, j) in BOARD:
            parts = parts + [holes[12 * i + j]]
            formula.append(parts)
        at_most_one(parts)
    for group in [holes, outside]:
        exact = CardEnc.equals(group, bound=1, top_id=top, encoding=EncType.seqcounter)
        formula.extend(exact.clauses)
        top = exact.nv
    print(
        count,
        "placements,",
        len(outside),
        "protruding.",
        formula.nv,
        "variables,",
        len(formula.clauses),
        "clauses.",
        flush=True,
    )
    return formula


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--proof-dir", type=Path)
    args = parser.parse_args()
    problem = encode()
    if args.proof_dir:
        args.proof_dir.mkdir(exist_ok=True, parents=True)
        problem.to_file(str(args.proof_dir / "lower.cnf"))
    with Solver(
        name="cadical195",
        bootstrap_with=problem.clauses,
        with_proof=bool(args.proof_dir),
    ) as solver:
        if solver.solve() is not False:
            raise ValueError("Unexpected satisfying assignment")
        print("Distance two excluded.")
        if args.proof_dir:
            (args.proof_dir / "lower.drat").write_text(
                "\n".join(solver.get_proof()) + "\n"
            )
