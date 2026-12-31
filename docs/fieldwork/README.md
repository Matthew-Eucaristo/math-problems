# Repeated sums and shuffled numbers

Read the [illustrated note](https://matthew-eucaristo.github.io/math-problems/fieldwork/) or open [index.html](index.html) locally. [targets.csv](targets.csv) records one row per formal target, including links, limitations and a snapshot of root-file matches from a PR search. [results.json](results.json) stores 44 reproducible summaries. Six other rows concern source review only.

The main results concern finite multiplicity thresholds in [A265262](https://oeis.org/A265262) and the distribution of output ratios in [A064537](https://oeis.org/A064537). The general conjectures remain open in this work. The notes give attribution to earlier arguments. Priority is unverified.

## Replay

Run in this directory with Python 3.11+ and a C++17 compiler. Python uses the standard library. Work in a temporary output directory for the compiled executable.

```sh
python3 -IB check.py --full
build=$(mktemp -d)
c++ -std=c++17 -O3 -Wall -Wextra -pedantic basis.cpp -o "$build/basis"
"$build/basis" > "$build/observed.txt"
diff -u basis.txt "$build/observed.txt"
```

The default Python run without `--full` tests every witness but enumerates only the first three thresholds again. The full run may take a few minutes. The C++ program explores one decision per integer. The independent Python search branches on the next chosen member and checks the two adjacent endpoints separately.

In [basis.txt](basis.txt) each row contains the budget b, first impossible endpoint H(b), number of C++ search nodes, number of extremal sets, then the elements of one such set. A pair uses two members of the set with repetition allowed. The budget counts distinct sums having at least three unordered representations. Each endpoint includes both zero and the endpoint.

## Sources and scope

* The [OEIS data snapshot](https://github.com/oeis/oeisdata/tree/68e507827919acaee9083f6f70bef6baa912ae51) includes the source sequences and related sequences used for comparison. Pass `--oeis /path/to/oeisdata/seq` to the Python checker. It compares the first up to 60 terms available in both inputs for each tested sequence. The 46 sequences include helpers such as A166133, shared by A255833 and A256557.
* For A278341, the script also compares the full zero list through 500,000 against a digest of the decimal list from [the existing proof](https://github.com/lefttosolve2/open-math-agents/blob/468021426363ce4eeeb3abe81f78544ccb60722d/proofs/oeis-a278341.R1.H1.lean#L31) and checks each total through 27,964 by a second method. The Lean file itself treats the window ending at 27,964.
* We read the [pinned statements](https://github.com/lefttosolve2/open-math-agents/tree/468021426363ce4eeeb3abe81f78544ccb60722d/statements) and public briefs on 31 December 2026 UTC. The statements are benchmarks for scope. We did not compile Lean or claim a Left to Solve submission. PR checks used open main-branch PRs found by searching titles for target IDs and inspecting non-removed files. This can miss work under other titles.
* The web checks use `python3 -IB scripts/check_fieldwork.py` from the root of Math Problems with Playwright and Chromium installed. They compare the static article and the two exports, exercise search and filters, and check every displayed sum against direct enumeration on three viewport widths.
