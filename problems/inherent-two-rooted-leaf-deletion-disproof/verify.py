#!/usr/bin/env python3
"""Independent exhaustive verifier for the disproof of Conjecture 2 of arXiv:2611.06636."""

from __future__ import annotations


def build_windmill_4(m: int) -> tuple[int, list[set[int]]]:
    """Build W_4(K_{m+1}): four (m+1)-cliques sharing center vertex 0."""
    n = 4 * m + 1
    adj: list[set[int]] = [set() for _ in range(n)]
    for block in range(4):
        verts = [0] + [1 + block * m + j for j in range(m)]
        for i in range(len(verts)):
            for j in range(i + 1, len(verts)):
                u, v = verts[i], verts[j]
                adj[u].add(v)
                adj[v].add(u)
    return n, adj


def check_confinement(n: int, adj: list[set[int]], m: int) -> tuple[int, int]:
    """Exhaustively enumerate ALL copies of (H'_m, s, t) = (P_{2m+1} + K_1, s, t) in G.

    Returns (total_copies_checked, avoidable_copies_found).
    """
    path_len = 2 * m + 1
    t_pos = m

    def gen_paths(cur: list[int]):
        if len(cur) == path_len:
            yield tuple(cur)
            return
        last = cur[-1]
        for nxt in adj[last]:
            if nxt not in cur:
                cur.append(nxt)
                yield from gen_paths(cur)
                cur.pop()

    total_copies = 0
    avoidable_copies = 0

    for start in range(n):
        for path in gen_paths([start]):
            t = path[t_pos]
            path_set = set(path)
            for s in range(n):
                if s in path_set:
                    continue
                total_copies += 1
                H_set = path_set | {s}
                s_ext = [x for x in adj[s] if x not in H_set]
                t_ext = [y for y in adj[t] if y not in H_set]
                avoidable = True
                for x in s_ext:
                    for y in t_ext:
                        if x == y:
                            continue
                        vis = {x}
                        stack = [x]
                        reached = False
                        while stack:
                            u = stack.pop()
                            if u == y:
                                reached = True
                                break
                            for v in adj[u]:
                                if v not in H_set and v not in vis:
                                    vis.add(v)
                                    stack.append(v)
                        if not reached:
                            avoidable = False
                            break
                    if not avoidable:
                        break
                if avoidable:
                    avoidable_copies += 1
    return total_copies, avoidable_copies


def main() -> None:
    # Exhaustively verify m = 2 (9-vertex friendship graph F_4 = W_4(K_3))
    n2, adj2 = build_windmill_4(2)
    tot2, av2 = check_confinement(n2, adj2, 2)
    assert tot2 > 0 and av2 == 0, f"m=2 failed: total={tot2}, avoidable={av2}"

    # Exhaustively verify m = 3 (13-vertex windmill W_4(K_4))
    n3, adj3 = build_windmill_4(3)
    tot3, av3 = check_confinement(n3, adj3, 3)
    assert tot3 > 0 and av3 == 0, f"m=3 failed: total={tot3}, avoidable={av3}"

    print(
        f"[OK] Verified Theorem 1 exhaustively: "
        f"W_4(K_3) ({tot2} copies, 0 avoidable) and W_4(K_4) ({tot3} copies, 0 avoidable)."
    )


if __name__ == "__main__":
    main()
