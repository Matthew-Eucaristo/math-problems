from collections import defaultdict
from itertools import product

A, B = "HTTTTH", "TTHHTT"
p = {"H": 105, "T": 253}
den = sum(p.values())


def direct(n):
    answer = 0
    for raw in product(p, repeat=n):
        w = "".join(raw)
        mass = 1
        for x in w:
            mass *= p[x]
        i, j = (sum(w.startswith(q, k) for k in range(n)) for q in (A, B))
        answer += ((i > j) - (j > i)) * mass
    return answer


def main():
    lead = {}
    states = {("", 0): 1}
    for n in range(1, 87):
        nxt = defaultdict(int)
        for (suffix, diff), mass in states.items():
            for x, coefficient in p.items():
                word = suffix + x
                nxt[word[-5:], diff + (word == A) - (word == B)] += mass * coefficient
        states = nxt
        assert sum(states.values()) == den**n
        lead[n] = sum(((d > 0) - (d < 0)) * mass for (_, d), mass in states.items())
        if n <= 12:
            assert lead[n] == direct(n)
    changes = [n for n in range(2, 87) if lead[n-1] * lead[n] < 0]
    assert changes == [82, 86]
    for n in [81, 82, 85, 86]:
        assert (lead[n] > 0) == (n in (81, 86))
        print(f"n={n}, (P(A wins)-P(B wins))*{den}^{n} = {lead[n]}")


if __name__ == "__main__":
    main()
