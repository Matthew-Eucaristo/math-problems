"""Finite descriptions of the paths, the signal circuit and the tile predicate.

No list of all tiles is needed. Tile codes and wire symbols are integers.
Port and direction order is east, north, west, south throughout.
"""
from collections import defaultdict
from itertools import combinations, permutations

E, N, W, S = range(4)
DIR = ((1, 0), (0, 1), (-1, 0), (0, -1))
SHAPES = tuple(permutations(range(4), 2))
SIZE = 5**5


def opposite(i):
    return (i+2) % 4


def routes():
    result = {}
    for a, b in SHAPES:
        rot = (a-W) % 4
        reflect = (b-rot) % 4 == S
        word = ("EENWWNEEEESWSSWWWSEEEENN" if b == opposite(a)
                else "EEESWWWSEEEENNNNWSWWWNEE")
        x, y = (2+2*v for v in DIR[a])
        via, entry = {}, a
        out = [((-1 if reflect else 1)*"ENWS".index(c)+rot) % 4
               for c in word]
        for i in out + [b]:
            assert (x, y) not in via and 0 <= x < 5 and 0 <= y < 5
            assert i != entry
            via[x, y] = (entry, i)
            dx, dy = DIR[i]
            x, y, entry = x+dx, y+dy, opposite(i)
        assert (x, y) == tuple(2+3*v for v in DIR[b]) and len(via) == 25
        result[a, b] = via
    return result


ROUTE = routes()


def local_path(x, y, shape, side=SIZE):
    """Read base-five digits from the coarsest sub-square downward."""
    while side > 1:
        assert side % 5 == 0
        side //= 5
        shape = ROUTE[shape][x//side, y//side]
        x, y = x % side, y % side
    return shape


JOIN = {sum(1 << i for i in group): "join"+"".join(map(str, group))
        for r in (2, 3) for group in combinations(range(4), r)}
UNARY = ("kind", "dec", "one", "f0", "f1", "f2", "f3")
OPS = ("idle", "cross", *JOIN.values(), *UNARY, "mask", "rel", "head")
ID = {op: j for j, op in enumerate(OPS, 1)}
EMPTY = (None,)*4


def circuit():
    """Gate list, values of the derived nets, and the eight outside ports."""
    gates, formulas = [], []
    # Nets 0..4 are the parent D and its four w symbols.
    def value(op, *args):
        formulas.append((op, args))
        return 4+len(formulas)

    def unary(op, arg):
        out = value(op, arg)
        gates.append((op, (out, None, arg, None)))
        return out

    def mask(flag, arg):
        out = value("mask", flag, arg)
        gates.append(("mask", (out, None, flag, arg)))
        return out

    gates.append(("head", (None, None, 0, None)))
    outside = [(unary("f"+str(i), 0), i+1) for i in range(4)]
    k = unary("kind", 0)
    for name in OPS:
        flag = unary("one", k)
        gated = tuple(mask(flag, i+1) for i in range(4))
        if name == "head":
            # Check parent's W input against parent D. Other inputs vanish.
            gates.append(("rel", (gated[W], None, mask(flag, 0), None)))
            gates.append(("idle", (gated[E], gated[N], None, gated[S])))
        else:
            gates.append((name, gated))
        if name != OPS[-1]:
            k = unary("dec", k)
    return gates, formulas, outside


GATES, FORMULAS, PORTS = circuit()


def layout():
    """One gate per station, one horizontal bus per logical net."""
    gates, lines, ends = {}, defaultdict(dict), defaultdict(list)

    def contact(p, side, net):
        assert side not in lines[p], (p, side)
        lines[p][side] = net

    def route(net, points):
        for (x, y), (xx, yy) in zip(points, points[1:]):
            assert (x == xx) != (y == yy)
            i = (E if x < xx else W) if y == yy else (N if y < yy else S)
            dx, dy = DIR[i]
            while (x, y) != (xx, yy):
                contact((x, y), i, net)
                x, y = x+dx, y+dy
                contact((x, y), opposite(i), net)

    def rise(net, points):
        x = points[-1][0]
        ends[net].append(x)
        route(net, [*points, (x, 32+net)])

    for j, (op, pins) in enumerate(GATES):
        x = 20+10*j
        p = x, 16
        gates[p] = op
        rays = [[(x+4, 16)], [], [(x-4, 16)], [(x, 14), (x+2, 14)]]
        for net, ray in zip(pins, rays):
            if net is not None:
                rise(net, [p, *ray])
    for i, pair in enumerate(PORTS):
        for j, net in enumerate(pair):
            u, v = 2+2*j, 6+2*j
            m = SIZE-1
            lead = ([(m, v), (m-v, v)], [(u, m)], [(0, v), (v, v)],
                    [(u, 0), (u, 1+2*j), (10+2*j, 1+2*j)])[i]
            contact(lead[0], i, net)
            rise(net, lead)
    for net, xs in ends.items():
        assert len(set(xs)) == len(xs) >= 2
        route(net, [(min(xs), 32+net), (max(xs), 32+net)])
    assert len(ends) == 5+len(FORMULAS)
    for p, contacts in lines.items():
        assert all(0 <= z < SIZE for z in p)
        if p in gates:
            continue
        mask = sum(1 << i for i in contacts)
        if mask == 15:
            assert contacts[E] == contacts[W] and contacts[N] == contacts[S]
            gates[p] = "cross"
        else:
            assert len(set(contacts.values())) == 1
            gates[p] = JOIN[mask]
    return gates, {p: tuple(c.get(i) for i in range(4))
                   for p, c in lines.items()}


if __name__ == "__main__":
    table, pins = layout()
    print(len(OPS), "types,", len(GATES), "stations,", len(table), "wired sites")


TABLE, PINS = layout()
WIRING = {name: mask for mask, name in JOIN.items()}


def walls(x, y):
    return ((x == SIZE-1) + 2*(y == SIZE-1) + 4*(x == 0) + 8*(y == 0))


def midpoint(x, y, i):
    return (y if i % 2 == 0 else x) == SIZE//2


class Rules:
    """One finite signal alphabet. Tags 0..tags-1 apply to a whole square."""
    def __init__(self, tags=1, update=lambda x, y, u: 0, stop=False):
        self.tags = 16 if stop else tags
        self.update = update
        self.stop = stop
        self.ordinary = self.tags*len(SHAPES)*SIZE*SIZE
        self.end = self.ordinary+int(stop)
        self.limit = 32+2*self.ordinary

    def code(self, x, y, shape=(W, E), tag=0):
        assert 0 <= x < SIZE and 0 <= y < SIZE and 0 <= tag < self.tags
        return 1+((tag*12+SHAPES.index(shape))*SIZE+y)*SIZE+x

    def unpack(self, d):
        assert 1 <= d <= self.ordinary
        q, x = divmod(d-1, SIZE)
        q, y = divmod(q, SIZE)
        tag, j = divmod(q, 12)
        return x, y, SHAPES[j], tag

    def kind(self, d):
        if self.stop and d == self.end:
            return "idle"
        return TABLE.get(self.unpack(d)[:2], "idle")

    def child_info(self, d):
        if self.stop and d == self.end:
            return (W, E), 15
        x, y, shape, tag = self.unpack(d)
        v = walls(x, y) & tag if self.stop else self.update(x, y, tag)
        return local_path(x, y, shape), v

    def side(self, d, i):
        if self.stop and d == self.end:
            return 17
        x, y, (a, b), tag = self.unpack(d)
        if walls(x, y) & (1 << i):
            wall = self.stop and (tag >> i) & 1
            flow = 1
            if midpoint(x, y, i):
                if i == a:
                    flow = 2+opposite(i)
                if i == b:
                    flow = 2+i
            return flow+8*int(wall)
        low = d-(1 if i == W else SIZE if i == S else 0)
        return 32+2*(low-1)+(i % 2)

    def unary(self, op, z):
        if op == "one":
            return int(z == 1)
        if op == "dec":
            return max(0, z-1)
        if not 1 <= z <= self.end:
            return 0
        if op == "kind":
            return ID[self.kind(z)]
        assert op in UNARY and op.startswith("f")
        return self.side(z, int(op[1]))

    def gate(self, name, w, d=None):
        e, n, a, s = w
        if name == "idle":
            return not any(w)
        if name == "cross":
            return e == a and n == s
        if name in WIRING:
            flags = WIRING[name]
            chosen = {z for i, z in enumerate(w) if flags >> i & 1}
            return len(chosen) == 1 and all(z == 0 or flags >> i & 1
                                            for i, z in enumerate(w))
        if name in UNARY:
            return n == s == 0 and e == self.unary(name, a)
        if name == "mask":
            return n == 0 and e == (s if a == 1 else 0)
        if name == "head":
            return (e == n == s == 0 and 1 <= a <= self.end and
                    self.unpack(d)[2:] == self.child_info(a))
        assert name == "rel"
        return (not any(w) or
                (n == s == 0 and 1 <= a <= self.ordinary and 1 <= e <= self.end
                 and self.unpack(a)[2:] == self.child_info(e)))

    def valid(self, d, w):
        return (1 <= d <= self.end and len(w) == 4
                and all(0 <= z <= self.limit for z in w)
                and self.gate(self.kind(d), w, d))

    def signals(self, d, w):
        out = [d, *w]
        for op, args in FORMULAS:
            if op == "mask":
                flag, val = args
                z = out[val] if out[flag] == 1 else 0
            else:
                z = self.unary(op, out[args[0]])
            out.append(z)
        return out

    def expand(self, d, w):
        """Return random access to the unique expansion of a valid tile."""
        assert self.valid(d, w)
        nets = self.signals(d, w)
        shape, tag = self.child_info(d)

        def child(x, y):
            return (self.code(x, y, shape, tag),
                    tuple(nets[v] if v is not None else 0
                          for v in PINS.get((x, y), EMPTY)))
        return child
