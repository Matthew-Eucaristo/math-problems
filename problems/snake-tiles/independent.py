"""Trace signal paths from the gate map alone and check small physical examples."""
from itertools import permutations, product
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import hierarchy as h
import geometry as g
import tracks as t


def nets():
    # No use of the routing table PINS. Work only from the physical gate types.
    station = {(20+10*j, 16): pins for j, (op, pins) in enumerate(h.GATES)}
    dirs = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    links = {}
    terms = {}
    for p, op in h.TABLE.items():
        x, y = p
        for i, (dx, dy) in enumerate(dirs):
            u = (x, y, i)
            if p in station:
                if station[p][i] is None:
                    continue
                terms[u] = station[p][i]
                connected = ()
            elif op == "cross":
                connected = (i ^ 2,)
            else:
                assert op.startswith("join")
                if str(i) not in op:
                    continue
                connected = [int(c) for c in op[4:] if c != str(i)]
            links[u] = [(x, y, j) for j in connected]
            v = (x+dx, y+dy, i ^ 2)
            if max(v[:2]) >= h.SIZE or min(v[:2]) < 0:
                base = 6 if i % 2 == 0 else 2
                pin = y if i % 2 == 0 else x
                assert pin-base in (0, 2)
                terms[u] = h.PORTS[i][(pin-base)//2]
            else:
                links[u].append(v)
    seen, components = set(), set()
    for start in links:
        if start in seen:
            continue
        queue, ids = [start], []
        while queue:
            u = queue.pop()
            if u in seen:
                continue
            seen.add(u)
            if u in terms:
                ids.append(terms[u])
            for v in links[u]:
                assert u in links[v]
                queue.append(v)
        assert len(ids) >= 2 and len(set(ids)) == 1
        assert ids[0] not in components
        components.add(ids[0])
    assert components == set(range(5+len(h.FORMULAS)))
    print("Physical circuits traced", len(components), "wire ends", len(links))


def walk_checks():
    size = 125
    for entry, exit_side in permutations(range(4), 2):
        prev = entry
        x, y = [(size-1, 62), (62, size-1), (0, 62), (62, 0)][entry]
        visited = set()
        while 0 <= x < size and 0 <= y < size:
            assert (x, y) not in visited
            visited.add((x, y))
            a, b = h.local_path(x, y, (entry, exit_side), size)
            assert a == prev
            prev = b ^ 2
            dx, dy = g.DIR[b]
            x += dx
            y += dy
        assert len(visited) == size*size and prev == exit_side ^ 2
        assert (x, y) == [(size, 62), (62, size), (-1, 62), (62, -1)][exit_side]
    print("Visited all 12 squares of side", size)


def contacts():
    exposed = {}
    for shape in permutations(range(4), 2):
        for c in range(8):
            m, path = g.outline(*shape, c, [c]*4, 3, 3)
            faces = [set() for _ in range(4)]
            for x, y in g.cells(path):
                for i, (a, b) in enumerate(g.DIR):
                    if x*a+y*b == m:
                        faces[i].add(y if a else x)
            for i, face in enumerate(faces):
                if i in shape:
                    assert face == {0}
                else:
                    exposed[shape, c, i] = face
    pairs = 0
    for (a, c, i), lhs in exposed.items():
        for (b, d, j), rhs in exposed.items():
            if j == i ^ 2:
                assert bool(lhs & rhs) == (c != d)
                pairs += 1
    print("Unused-side pairs with three-bit colors", pairs)


def frames():
    # Rotate or reflect and optionally reverse an entire sequence of runs.
    # A marker gives the frame without consulting the encoded color bits.
    total = 0
    for a, b in permutations(range(4), 2):
        for code in (0, 5, 15):
            _, p = g.outline(a, b, code, [0, 1, 2, 3], 4, 2)
            obs = list(g.runs(p))
            images = set()
            for rot, sign, back in product(range(4), (-1, 1), (False, True)):
                view = [((d*sign+rot+2*back) % 4, n) for d, n in
                        (reversed(obs) if back else obs)]
                lens = [k for d, k in view]
                start = [j for j in range(len(lens)) if
                         lens[j:j+7] == [1, 2, 1, 7, 1, 3, 1]]
                assert start == ([] if back else [1])
                if not start:
                    view = [(d ^ 2, k) for d, k in reversed(view)]
                entry = view[10][1]-8
                turn = (view[1][0]-view[0][0]) % 4
                read_sign = 1 if turn == 1 else -1
                read_rot = (view[0][0]-read_sign*(entry ^ 2)) % 4
                widths = [view[14+4*j][1] for j in range(4)]
                assert sum((k-4) << j for j, k in enumerate(widths)) == code
                assert (entry, read_rot, read_sign) == (a, rot, sign)
                images.add((read_rot, read_sign, not start))
                total += 1
            assert len(images) == 16
    print("Marker readings", total)


def levels():
    # Build the sparse grids independently by visiting trigger squares.
    size, height = 7, 3
    last = size**height
    grid = [[0]*last for _ in range(last)]
    for j in range(height):
        z = size**j
        start = 3*z
        for x, y in product(range(start, last, size*z), repeat=2):
            chosen = sorted(sum((1+(k >> i & 1))*size**i for i in range(j))
                            for k in range(1 << j))
            for off in chosen:
                for v in range(z):
                    assert not grid[y+v][x+off] & t.V
                    assert not grid[y+off][x+v] & t.H
                    grid[y+v][x+off] |= t.V
                    grid[y+off][x+v] |= t.H
                grid[y][x+off] |= t.BOTTOM
                grid[y+z-1][x+off] |= t.TOP
                grid[y+off][x] |= t.LEFT
                grid[y+off][x+z-1] |= t.RIGHT
                grid[y+chosen[0]][x+off] |= t.FIRST_Y
                grid[y+chosen[-1]][x+off] |= t.LAST_Y
                grid[y+off][x+chosen[0]] |= t.FIRST_X
                grid[y+off][x+chosen[-1]] |= t.LAST_X
                for u in chosen:
                    grid[y+u][x+off] |= t.BOTH
            grid[y+chosen[-1]][x+chosen[0]] |= t.GUIDE
    crossings = 0
    for x, y in product(range(last), repeat=2):
        z = grid[y][x]
        assert z == t.tag_at(x, y, height, size)
        crossings += (z & 7) == (t.V | t.H)
    assert crossings == 0
    print(last*last, "tag checks, including", crossings, "different-rank crossings")


if __name__ == "__main__":
    nets()
    walk_checks()
    contacts()
    frames()
    levels()
