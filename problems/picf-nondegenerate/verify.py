#!/usr/bin/env python3
"""Verification driver.

Two independent searches are compared:

  (S1) `search_box.c`  -- definitional box search.  Uses only the PCF-variety equations: enumerates
       (a_1..a_{l-1}) in [-R,R]^(l-1) and every a_l, b giving m <= MMAX, and records for each m whether a
       (1,l)-type expansion was seen, and whether a non-degenerate one was seen.  No theory.
  (S2) `picf.py`       -- Pell equation + Farey graph distance (exact membership in M_{1,l} among the first
       `kmax` powers of the fundamental unit), then the constructive proof (Lemma A / Lemma B) producing an
       explicit non-degenerate expansion, re-checked by `check_certificate` in exact integer arithmetic.

Usage:  python3 verify.py [MMAX]         (default 1000; the README numbers use 3000)
Exit status 0 iff no discrepancy and no counterexample is found.
"""
import json, os, subprocess, sys, time
from picf import construct, check_certificate, nondegenerate, numeric_value, is_square, min_period_same_parity

HERE = os.path.dirname(os.path.abspath(__file__))
# (l, R): box radius for the definitional search
BOXES = [(1, 0), (2, 200), (3, 200), (4, 110), (5, 150)]
LMAX_CONSTRUCT = 10

def box_search(l, R, mmax):
    exe = os.path.join(HERE, "search_box")
    if not os.path.exists(exe):
        subprocess.check_call(["gcc", "-O2", "-o", exe, os.path.join(HERE, "search_box.c"), "-lm"])
    out = subprocess.check_output([exe, str(l), str(R), str(mmax)], text=True)
    res = {}
    for line in out.split("\n"):
        if line.strip():
            m, nd, dg = map(int, line.split())
            res[m] = bool(nd)
    return res

def main(mmax):
    ok = True
    t0 = time.time()
    certs = []
    members = {}
    print(f"[S2] constructive certificates, 2 <= m <= {mmax}, 1 <= l <= {LMAX_CONSTRUCT}")
    for l in range(1, LMAX_CONSTRUCT + 1):
        mem = []
        for m in range(2, mmax + 1):
            if is_square(m):
                continue
            res = construct(m, l)
            if res is None:
                continue
            b, a = res
            u, v = check_certificate(m, b, a)
            assert len(a) == l and nondegenerate(a)
            x = numeric_value(b, a, 30)
            assert x is not None and abs(float(x*x - m)) < 1e-6
            mem.append(m)
            certs.append({"m": m, "l": l, "b": b, "a": a})
        members[l] = set(mem)
        print(f"  l={l:2d}: {len(mem):5d} values of m in M_(1,l); all have a verified non-degenerate expansion")
    with open(os.path.join(HERE, "certificates.json"), "w") as f:
        json.dump({"mmax": mmax, "certificates": certs}, f, separators=(",", ":"))
    print(f"  wrote certificates.json ({len(certs)} certificates)")

    print(f"[S1] definitional box search vs [S2]")
    for l, R in BOXES:
        box = box_search(l, R, mmax)
        s1, s2 = set(box), members[l]
        only1, only2 = sorted(s1 - s2), sorted(s2 - s1)
        no_nd = sorted(m for m in s1 if not box[m])
        print(f"  l={l}, R={R}: S1 finds {len(s1)}, S2 finds {len(s2)}; "
              f"S1-only {len(only1)}, S2-only {len(only2)}; "
              f"S1 members without a non-degenerate hit inside the box: {len(no_nd)}")
        if only1:
            ok = False
            print("    DISCREPANCY: found by box search but not by Pell/Farey:", only1[:20])
        if only2:
            # outside the box: not an error, but report
            print("    (S2-only values lie outside the box; first few:", only2[:10], ")")
        for m in no_nd:
            if m not in s2:
                ok = False
                print("    POSSIBLE COUNTEREXAMPLE:", m)
        if no_nd:
            print("    (all of them have a non-degenerate certificate from S2 with entries outside the box;"
                  " first few:", no_nd[:10], ")")
    print(f"done in {time.time()-t0:.1f}s:", "OK" if ok else "FAILED")
    return 0 if ok else 1

if __name__ == "__main__":
    sys.exit(main(int(sys.argv[1]) if len(sys.argv) > 1 else 1000))
