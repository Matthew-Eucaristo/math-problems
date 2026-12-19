from collections import deque


def transducer(m, q):
    initial = (q, 0, 1, 0)
    todo = deque([initial])
    seen = {initial}
    answers = set()
    while todo:
        carry, a, b, delta = todo.popleft()
        if carry == 0:
            answers.add(delta)
            continue
        for digit in range(m):
            k, out = divmod(carry + digit, m)
            nxt = k, b, (a+b) % m, (delta+a*(out-digit)) % m
            if nxt not in seen:
                seen.add(nxt)
                todo.append(nxt)
    return answers


def predicted(m, q, image, fib):
    h, d = 1, 0
    while h < q:
        h *= m
        d += 1

    def block(k):
        s, i = 0, 0
        while k:
            k, t = divmod(k, m)
            s += t*fib[i]
            i += 1
        return s

    possible = set()
    for x in range(h):
        if x+q < h:
            possible.add((block(x+q)-block(x)) % m)
        else:
            shift = block(x+q-h)-block(x)-fib[d+1]
            possible.update((z+shift) % m for z in image)
    return possible


def main():
    n = 0
    for m in range(2, 21):
        fib = [0, 1]
        for _ in range(m*m+12):
            fib.append((fib[-1]+fib[-2]) % m)
        image = set(fib[:m*m])
        assert transducer(m, 1) == {(z-1) % m for z in image}
        for q in sorted(set(range(33)) | {m*m-1, m*m, m*m+1}):
            actual = transducer(m, q)
            assert actual == predicted(m, q, image, fib)
            if q > 0 and len(image) == m:
                assert len(actual) == m
            n += 1
        if m in (8, 11, 12):
            print(f"m={m}, missing from Δ(1): {sorted(set(range(m))-transducer(m, 1))}")
    print(f"matched the independent carry automaton on {n} pairs")


if __name__ == "__main__":
    main()
