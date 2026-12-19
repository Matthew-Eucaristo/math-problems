from itertools import combinations, permutations


def order(word):
    rank = {v: k for k, v in enumerate(sorted(word))}
    return tuple(map(rank.get, word))


def centered(word):
    n = len(word)
    return n < 3 or word.index(0) < n//2 < word.index(n-1)


def witness(word, gaps):
    out = []
    for j, value in enumerate(word):
        if j in gaps:
            out.append(10*len(word)-j if j <= len(word)//2 else -j)
        out.append(value)
    return order(out)


def main():
    probes, embeddings = 0, 0
    for n in range(1, 7):
        for p in permutations(range(n)):
            if not centered(p):
                continue
            for mask in range(1 if n < 3 else 1 << (n-1)):
                gaps = {j for j in range(1, n) if mask >> (j-1) & 1}
                w = witness(p, gaps)
                found = []
                for size in range(n, len(w)+1):
                    for idx in combinations(range(len(w)), size):
                        embeddings += 1
                        q = order(tuple(w[i] for i in idx))
                        if centered(q):
                            used = {j for j in range(1, size) if idx[j] > idx[j-1]+1}
                            found.append((q, used))
                assert found == [(p, gaps)], (p, gaps, w, found)
                probes += 1
    print(f"checked {probes} probes and {embeddings} embeddings through arity 6")


if __name__ == "__main__":
    main()
