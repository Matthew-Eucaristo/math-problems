"""Positive real monomials and Euler products. No network, eval, or floating point."""

from fractions import Fraction as F
from math import lcm
from pathlib import Path
import ast
import json
import re
import sys


class M:
    """A sign and a rational exponent for each named positive base."""

    def __init__(self, sign=1, **v):
        self.sign = sign
        self.v = {s: F(n) for s, n in v.items() if n}

    def __mul__(a, b):
        return M(
            a.sign * b.sign,
            **{s: a.v.get(s, 0) + b.v.get(s, 0) for s in a.v.keys() | b.v.keys()},
        )

    def __pow__(a, n):
        n = F(n)
        if a.sign < 0 and n.denominator != 1:
            raise ValueError("Nonpositive base")
        return M(a.sign if n % 2 else 1, **{s: n * k for s, k in a.v.items()})

    def __truediv__(a, b):
        return a * b ** (-1)

    def __eq__(a, b):
        return a.sign == b.sign and a.v == b.v

    def __neg__(a):
        return M(-a.sign, **a.v)

    def __str__(a):
        return ("-" if a.sign < 0 else "") + (
            " * ".join(s if v == 1 else f"{s}^({v})" for s, v in sorted(a.v.items()))
            or "1"
        )


def symbol(key):
    return M(**{key: 1})


one = M()
two, three, u, v, pi, E, g, h, j = map(
    symbol, ["2", "3", "U", "V", "Pi", "exp(Pi)", "G", "H", "J"]
)


def integer(n):
    if type(n) is not int or not n:
        raise ValueError(n)
    t = one if n > 0 else -one
    n = abs(n)
    for i, a in [(2, two), (3, three)]:
        while n % i == 0:
            t = t * a
            n //= i
    if n != 1:
        raise ValueError(n)
    return t


def rational(n):
    if isinstance(n, ast.Constant) and type(n.value) is int:
        return F(n.value)
    if isinstance(n, ast.UnaryOp) and isinstance(n.op, ast.USub):
        return -rational(n.operand)
    if isinstance(n, ast.BinOp) and isinstance(n.op, ast.Div):
        return rational(n.left) / rational(n.right)
    raise ValueError(ast.unparse(n))


def gamma(x):
    if x > 1:
        r = x - 1
        return integer(r.numerator) / integer(r.denominator) * gamma(r)
    if x < 0:
        return gamma(x + 1) * integer(x.denominator) / integer(x.numerator)
    prod = two ** F(1, 2) * three ** F(-1, 4) * g**2
    ratio = two**2 * pi / (u * three ** F(1, 2) * h**2)
    return {
        F(3, 4): g,
        F(1, 4): two ** F(1, 2) * pi / g,
        F(2, 3): h,
        F(1, 3): two * pi / three ** F(1, 2) / h,
        F(7, 12): (prod * ratio) ** F(1, 2),
        F(11, 12): (prod / ratio) ** F(1, 2),
        F(1, 6): two ** F(5, 3) * pi ** F(3, 2) / three ** F(1, 2) / h**2,
        F(5, 6): two ** F(-2, 3) * three ** F(1, 2) * h**2 / pi ** F(1, 2),
        F(5, 8): j,
        F(7, 8): j * v ** F(1, 2) * g / two / pi ** F(1, 2),
    }[x]


def radix(a, b, sub):
    # a +/- b, where each summand is a signed unit, integer or sqrt.
    if sub:
        b = -b
    for d, x, z in [(2, two, v), (3, three, u)]:
        s = x ** F(1, 2)
        for m, w in [(one, z), (x, s * z)]:
            for c, t in [(a, b), (b, a)]:
                if c == m and t == s:
                    return w
                if c == -m and t == -s:
                    return -w
        for c, t in [(a, b), (b, a)]:
            if c == -one and t == s:
                return integer(d - 1) / z
            if c == one and t == -s:
                return -integer(d - 1) / z
            if c == x and t == -s:
                return s * integer(d - 1) / z
            if c == -x and t == s:
                return -s * integer(d - 1) / z
    for c, t in [(a, b), (b, a)]:
        if c == two and t == three ** F(1, 2):
            return u**2 / two
        if c == two and t == -(three ** F(1, 2)):
            return two / u**2
        if c == -two and t == three ** F(1, 2):
            return -two / u**2
    raise ValueError((str(a), str(b)))


def parse(s, names, call):
    def walk(n):
        if isinstance(n, ast.Name):
            return names[n.id]
        if isinstance(n, ast.Constant):
            return integer(n.value)
        if isinstance(n, ast.UnaryOp) and isinstance(n.op, ast.USub):
            return -walk(n.operand)
        if isinstance(n, ast.BinOp):
            a = walk(n.left)
            if isinstance(n.op, ast.Pow):
                return a ** rational(n.right)
            b = walk(n.right)
            if isinstance(n.op, ast.Mult):
                return a * b
            if isinstance(n.op, ast.Div):
                return a / b
            if isinstance(n.op, (ast.Add, ast.Sub)):
                return radix(a, b, isinstance(n.op, ast.Sub))
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and not n.keywords:
            return call(n.func.id, n.args, walk)
        raise ValueError(ast.unparse(n))

    return walk(ast.parse(s.replace("^", "**"), mode="eval").body)


def constant(s):
    def convert(name, args, walk):
        (a,) = args
        if name == "Gamma":
            return gamma(rational(a))
        if name == "sqrt":
            return walk(a) ** F(1, 2)
        if name == "exp":

            def coeff(n):
                if isinstance(n, ast.Name) and n.id == "Pi":
                    return F(1), 1
                if isinstance(n, ast.UnaryOp) and isinstance(n.op, ast.USub):
                    c, p = coeff(n.operand)
                    return -c, p
                if isinstance(n, ast.BinOp):
                    c, p = coeff(n.left)
                    d, r = coeff(n.right)
                    if isinstance(n.op, ast.Mult):
                        return c * d, p + r
                    if isinstance(n.op, ast.Div):
                        return c / d, p - r
                return rational(n), 0

            c, p = coeff(a)
            if p != 1:
                raise ValueError(name)
            return E**c
        raise ValueError(name)

    return parse(s, {"Pi": pi}, convert)


q = symbol("q")


def P(d):
    if d <= 0 or int(d) != d:
        raise ValueError(d)
    return symbol(f"P{int(d)}")


def J(a, b):
    # Jacobi triple product. Each progression has first exponent <= step.
    def exponent(m):
        if set(m.v) != {"q"} or m.v["q"] <= 0 or m.v["q"].denominator != 1:
            raise ValueError(str(m))
        return int(m.v["q"])

    A, B = exponent(a), exponent(b)
    t = A + B
    step = t if a.sign * b.sign == 1 else 2 * t
    f = [0] * (2 * step + 1)
    for shift in range(0, step, t):
        sg = (a.sign * b.sign) ** (shift // t)
        for pos, sign in [(A, a.sign), (B, b.sign), (t, -a.sign * b.sign)]:
            for n in range(shift + pos, 2 * step + 1, step):
                if sign * sg == 1:
                    f[n] -= 1
                    if n <= step:
                        f[2 * n] += 1
                else:
                    f[n] += 1
    m = one
    for d in range(1, len(f)):
        if f[d]:
            if 2 * step % d:
                raise ValueError("Non-Euler progression")
            e = f[d]
            m = m * P(d) ** e
            for n in range(d, len(f), d):
                f[n] -= e
    return m


def series(s):
    def convert(name, args, walk):
        if name == "f" and len(args) == 2:
            return J(*map(walk, args))
        (a,) = map(walk, args)
        if set(a.v) != {"q"}:
            raise ValueError("Expected a q monomial")
        k = a.v["q"]
        if name in ("phi", "theta_3"):
            return J(a, a)
        if name == "theta_4":
            return J(-a, -a)
        if name == "theta_2":
            return two * a ** F(1, 4) * P(4 * k) ** 2 / P(2 * k)
        if name == "psi":
            return J(a, a**3)
        if name == "f":
            return J(a, -(a**2))
        if name == "chi":
            return P(2 * k) ** 2 / P(k) / P(4 * k) if a.sign == 1 else P(k) / P(2 * k)
        if name == "eta" and a.sign == 1:
            return q ** (k / 24) * P(k)
        raise ValueError(name)

    return parse(s, {"q": q, **{f"P{k}": P(k) for k in range(1, 50)}}, convert)


eta_i = pi ** F(1, 4) / two ** F(1, 2) / g
R = {
    1: two ** F(1, 8),
    2: one,
    4: two ** F(-3, 8),
    8: two ** F(-13, 16) * v ** F(-1, 4),
    6: two ** F(1, 12) * three ** F(-3, 8) * u ** F(-1, 6),
}
r312 = two ** F(1, 12) * three ** F(-3, 4) * u ** F(-2, 3)


def reduce_product(m):
    val = M(m.sign)
    if m.v.get("P3", 0) != m.v.get("P12", 0):
        raise ValueError("unpaired")
    for s, n in m.v.items():
        if s.startswith("P"):
            d = int(s[1:])
            r = ({3: r312, 12: one} | R)[d]
            val = val * (eta_i * E ** F(d, 24) * r) ** n
        elif s == "q":
            val = val * E ** (-n)
        elif s in ("2", "3"):
            val = val * symbol(s) ** n
        else:
            raise ValueError(s)
    return val


def coefficients(m, length):
    """Ordinary coefficients after stripping q^offset, by logarithmic differentiation."""
    k = [0] * length
    start = F(m.sign)
    for s, e in m.v.items():
        if s == "q":
            continue
        if not s.startswith("P"):
            start *= F(int(s)) ** int(e)
            if e != int(e):
                raise ValueError("constant")
            continue
        if e != int(e):
            raise ValueError("power")
        for j0 in range(int(s[1:]), length, int(s[1:])):
            for z in range(j0, length, j0):
                k[z] -= int(e) * j0
    out = [start]
    for n in range(1, length):
        out.append(sum(k[z] * out[n - z] for z in range(1, n + 1)) / n)
    return out


def translate(t):
    t = t.rstrip(".")
    if re.search(r"in powers of [qx]\^", t):
        raise ValueError("change variable")
    t = re.split(r" in powers of | where |, where | = Sum_", t)[0]
    if "Jacobi theta function " in t:
        t = t.split("Jacobi theta function ")[1]
    if re.match(
        r"Number of ways of writing n as (?:a|the) sum of \d+ (?:squares|triangular numbers)",
        t,
    ):
        return (
            ("Lattice points", "phi(q)^" + t.split("sum of ")[1].split()[0])
            if "squares" in t
            else ("Triangular numbers", "psi(q)^" + t.split("sum of ")[1].split()[0])
        )
    if re.match("Number of (integer )?solutions", t) and t.endswith(" = n"):
        arg = t.removesuffix(" = n").split("equation ")[-1].split(" to ")[-1]
        if re.fullmatch(r"(?:[0-9]*\*?[a-z]\^2)(?: \+ [0-9]*\*?[a-z]\^2)*", arg):
            return "Lattice points", "*".join(
                "phi(q^" + (s[:-3].rstrip("*") or "1") + ")" for s in arg.split(" + ")
            )
    if "Product_{" in t:
        t = t.replace(" ", "")
        m = re.search(r"Product_\{([nkm])(?:>=1|>0)\}", t)
        if not m:
            raise ValueError("prod")
        if t[: m.start()] not in (
            "Expansionof",
            "G.f.:",
            "Coefficientsintheexpansion",
            "Expansionofg.f.",
            'Numberof"cubicpartitions"ofn:expansionof',
        ):
            raise ValueError("Unexpected product")
        arg = t[m.end() :].replace("x", "q").replace(m[1], "k").replace("*k", "k")

        def bracket(m):
            sg, d, minus = m.groups()
            d = int(d or 1)
            c = int(minus or 0)

            def block(j):
                if c == 0:
                    return P(j * d)
                if d != 2 * c:
                    raise ValueError("progression")
                return P(j * c) / P(j * d)

            return "(" + str(block(1) if sg == "-" else block(2) / block(1)) + ")"

        arg = re.sub(r"\(1([-+])q\^\(?(\d*)k(?:-(\d+))?\)?\)", bracket, arg)
        if "k" in arg or "q" in arg:
            raise ValueError("prod arg")
        return "Euler products", arg
    if t.startswith("Expansion of "):
        t = t[13:]
    if t.startswith("G.f. = "):
        t = t[7:]
    if " = " in t:
        raise ValueError(t)
    t = t.replace(" ", "").replace("x", "q").replace("(0,q", "(q")
    t = re.sub(r"\)(?=[a-z])", ")*", t)
    if "theta_" in t:
        return "Jacobi theta", t
    if "eta(" in t:
        return "Dedekind eta", t
    if re.search(r"phi\(|psi\(|chi\(|f\(", t):
        return "Ramanujan theta", t
    raise ValueError("not classified")


def source_match(r, root):
    def read(i):
        return (
            (root / "seq" / i[:4] / (i + ".seq"))
            .read_text(encoding="utf8")
            .splitlines()
        )

    def field(lines, flag):
        return next(l[11:] for l in lines if l.startswith("%" + flag + " "))

    def seq(lines):
        return [
            int(v)
            for v in "".join(l[11:] for l in lines if l[:2] in ["%S", "%T", "%U"])
            .strip(",")
            .split(",")
        ]

    a, b = r["id"], r["source"]
    left, right = read(a), read(b)
    assert field(left, "N").rstrip(".") == "Decimal expansion of " + r["rhs"]
    assert field(right, "N") == r["title"]
    assert field(right, "A").replace("_", "") == r["author"]
    assert field(left, "A").replace("_", "") == r["attribution"]
    assert int(field(right, "O").split(",")[0]) == r["offset"]
    assert int(field(left, "O").split(",")[0]) == r["point"]
    assert "".join(map(str, seq(left)[:52])) == r["digits"]
    assert seq(right)[:20] == r["prefix"]
    assert f"%F {a} Empirical: Equals Sum_{{k>=0}} {b}(k) / exp(k*Pi)." in left


def verify(row):
    assert translate(row["title"]) == (row["group"], row["lhs"])
    m = series(row["lhs"])
    assert m.v.get("q", 0) == row["offset"] >= 0
    assert str(m) == row["product"]
    assert len(row["prefix"]) >= 18
    assert coefficients(m, len(row["prefix"])) == row["prefix"]
    left = reduce_product(m)
    right = constant(row["rhs"])
    assert left == right and str(left) == row["normal"]
    return m


def run():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    rows = json.loads(Path(__file__).with_name("cases.json").read_text(encoding="utf8"))
    assert len(rows) == 342
    for name in ("id", "source", "product"):
        assert len({row[name] for row in rows}) == len(rows)
    for row in rows:
        try:
            if len(sys.argv) > 1:
                source_match(row, Path(sys.argv[1]))
            verify(row)
        except Exception as error:
            raise ValueError(row["id"]) from error
    print(
        len(rows),
        "exact product identities and",
        sum(len(r["prefix"]) for r in rows),
        "prefix coefficients checked",
        "against OEIS snapshot" if len(sys.argv) > 1 else "offline",
    )


if __name__ == "__main__":
    run()
