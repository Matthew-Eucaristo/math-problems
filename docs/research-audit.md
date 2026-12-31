# Proof Index research audit · 31 December 2026

## [Field notes on 50 Left to Solve targets](fieldwork/)

The [table](fieldwork/targets.csv) covers 49 distinct OEIS IDs. A281409 has two different quantifiers on the lag. A255833 and A256557 use one walk. No row adds a solved question to the numbered index.

* [A265262](fieldwork/#basis) has seven sharp finite thresholds. Independent searches in C++ and Python agree on the extremal counts and on failure at the next endpoint. The thresholds concern the number of sums with at least three representations. A search for the first failure with multiplicity bounded by three ran out of time, so there is no result here on that harder threshold.
* [A064537](fieldwork/#cards) has a limit law over output positions. It builds on the high-band return map described in the public work notes. A zero-density exceptional set of input labels would be consistent with this result.
* 40 further finite checks and two scope warnings are reproducible. A007949 replays an existing counterexample. A029766 has a mismatch at three vertices and existing disproof PRs. The other six records are reviews only.
* The [source comparison](fieldwork/#replay) used pinned statement files and OEIS data. The 208 exceptions for A278341 matched the upstream Lean list. Direct OEIS b-file access and three external proof reports were unavailable, so those reports remain unverified here. PR title search and file matching are a snapshot, not clearance to submit.

## Q433–Q482 · Fifty width-five binary boards

The [50 guides](https://matthew-eucaristo.github.io/math-problems/?view=entries&q=Q433-Q482) address empirical recurrences published by R. H. Hardin in 2018 and 2019. These are OEIS entries. We found none of these identifiers in the formal statements or proof paths at [Left to Solve revision 58b7af2](https://github.com/lefttosolve2/open-math-agents/tree/58b7af2208021611e8632c8ac6195869fd688530). Their appearance here carries no Left to Solve credit or external acceptance.

* All 50 have distinct coefficient lists and distinct vectors of the first 12 terms. They use one shared transfer matrix argument. Together with Q223–Q322 there are 150 distinct sequences and 144 different coefficient lists.
* The [archived records](../problems/binary-neighbor-recurrences/sources.txt) match the [OEIS snapshot](https://github.com/oeis/oeisdata/tree/68e507827919acaee9083f6f70bef6baa912ae51/seq) byte for byte. The additional records contribute 1,304 published terms and 200 example boards. In 23 of them the S, T and U lines end before the recurrence begins. The board counter uses the neighborhood condition independently of the proposed formula.
* [Q445](https://matthew-eucaristo.github.io/math-problems/explore/q445.html) needs three previous counts from length six. [Q437](https://matthew-eucaristo.github.io/math-problems/explore/q437.html) needs 82 from length 87. The dimension required to output every term from length one is respectively 5 and 86. The [proof](../problems/binary-neighbor-recurrences/README.md) gives both rank bounds and the finite residual test for every length.
* On 31 December 2026 a limited arXiv search for A298090, A301794, A297811 and A317761 individually returned no direct matches. Searches for Hardin with binary arrays and recurrences recovered related work cited in the proof. We have not established priority or checked every possible prior publication. These results are computer-assisted, without Lean formalization or peer review.

Reproduce all 150 proofs with `python3 -IB scripts/check_research.py binary-neighbor-recurrences`. Python checks forward transitions and modular determinants. Node.js counts backward using complementation, checks integer determinants and enumerates 28,552,910 small boards across the cases. Run `python3 -IB scripts/check_board_widgets.py` with Chromium and Playwright to compare interactive results, including two ways of computing large indices. The [offline ZIP](https://matthew-eucaristo.github.io/math-problems/binary-boards.zip) includes the examples, source records, CSV, proof, calculator and both checkers.


## Q430–Q432 · Designing networks under link budgets

[Compare the three designs](https://matthew-eucaristo.github.io/math-problems/?view=entries&q=Q430-Q432). Two targets come from papers and one is an explicit follow-up. Two proposed answers and one partial result are indexed. The papers use different criteria for network quality.

* [Q430](../problems/shock-balance/) is [Romero's degree conjecture on p. 5](https://arxiv.org/pdf/2612.20479v1#page=5). The paper treats cycle ranks up to two. The proof compares the leading failure count at one end with a spanning-tree exponent at the other. Six small witnesses are checked by cuts and by reachability. The nonexistence interval also uses Q431 at its lower endpoint.
* [Q431](../problems/shock-crossover/) extends [Romero's §4](https://arxiv.org/pdf/2612.20479v1#page=3) to cycle ranks three and four. This is our follow-up, not a second conjecture attributed to Romero. A finite kernel reduction and exact polynomial comparisons give optimal designs for all shock probabilities at these two budgets. Run `python3 -IB design.py 7 10 0.95` or change the last argument to `0.05`. The switch occurs where absolute reliability is extremely low. The results concern independent pair shocks with a common rate.
* [Q432](../problems/missing-links/) is [lead L225](https://matthew-eucaristo.github.io/math-problems/leads.html#L225), [Popat and Kırgız, Remark 3.2, p. 8](https://arxiv.org/pdf/2612.25508v1#page=8). The source supplies the complement reduction. Our construction gives a certified additive gap below one and exact answers in two regimes. The general exact question remains open here. Run `python3 -IB plan.py 4 7 14`. Edge placement is unweighted and both existing groups are cliques.

### Source and reproducibility checks

On 31 December 2026 the pinned PDFs matched the unversioned downloads byte for byte. Neither paper appeared in the earlier answer index. Limited arXiv searches paired “uniform reliability” with “dependent failures”, “uniformly most” with “2-reliable”, “adjacent edges” with “reliability” and “graph”, and checked “bipartite interconnections”, “algebraic connectivity”, and “Laplacian spectral radius” with related terms. [Weighted interlink allocation](https://arxiv.org/abs/2008.13036) uses different constraints. These checks did not identify a prior solution of the exact targets. They do not establish priority, peer review or formal certification.

From the main repository run `python3 -IB scripts/check_research.py shock-balance shock-crossover missing-links`. For Q431 the marked cases number 20 and 134. A separate catalog checks all 288 connected simple representatives at the two budgets through seven vertices. The two counts of configurations are verification work, not additional problems. For Q432 the checker covers 28,336 placements and 61,791 small full-matrix comparisons with integer arithmetic.

## Q421–Q429 · Fibonacci games, cliques and closed boxes

[Nine questions](https://matthew-eucaristo.github.io/math-problems/?view=entries&q=Q421-Q429) from three December preprints, in eight proof notes. Eight are proposed answers for review. Q428 is partial. Several use the same idea of accounting for fluctuations with a single sum of independent indicators. These labels describe the scope of the arguments. The notes have no Lean certification or claim of priority.

* [Q421 and Q422](../problems/lazy-game-laws/) take the block rule from Theorem 1.8 of [Alberti et al., p. 16 for the questions](https://arxiv.org/pdf/2612.21935v1#page=16). The first studies a uniform starting integer, with a local normal limit for the extra moves. The second bounds the two extremes of the error in longest game length. Random play at one fixed start is a separate distribution.
* [Q423](../problems/clique-fluctuations/) addresses the full variance and limit law in [Bodini, §8](https://arxiv.org/pdf/2612.12778v2#page=15), at fixed density and fixed uniformity. [Q424](../problems/clique-transition/) refines the log mean for uniformity at least three. The paper already gives the leading two-size reduction and a log ratio. The note bounds the error through the transition and extracts the limiting shares.
* [Q429](../problems/clique-tail/) addresses a separate question from the same section for ordinary graphs. It gives an explicit accuracy threshold and a sharp upper envelope for the fraction outside the pair from Corollary 5.1. A small example at density 0.9 shows why one should check the threshold.
* [Q425](../problems/rectangle-rounding/) uses the continuous location and bounded-distance result in [Bodini, §7 for the questions](https://arxiv.org/pdf/2612.13217v2#page=22). It distinguishes a four-corner search from rounding each coordinate to the nearest integer. [Q426](../problems/rectangle-fluctuations/) treats fluctuations in two dimensions. [Q427](../problems/tensor-fluctuations/) uses that argument to handle the dependence between different slice directions in higher dimensions. Both keep the density fixed and sides polynomially related.
* [Q428](../problems/thick-boxes/) treats the growing minimum side suggested on the same page. It reduces the integer search and gives the leading log count. Locating the continuous maximum with the precision of Theorem 4.1 remains open here.

### Source and verification scope

On 31 December 2026 the three versioned PDFs matched their unversioned downloads byte for byte. The earlier index contained none of these three identifiers. Limited arXiv searches paired “Zeckendorf game” with “longest”, “Zeckendorf” with “lazy” and “limit”, “maximal cliques” with “random graphs” or “random hypergraphs”, “formal concepts” with “random binary”, and “closed boxes” with “random”. No resolution of the precise targets was identified in this check. Terminology differs across fields and follow-up work may be missing.

Run from a checkout of the main repository.

```sh
python3 -IB scripts/check_research.py lazy-game-laws clique-fluctuations clique-transition rectangle-rounding rectangle-fluctuations tensor-fluctuations thick-boxes clique-tail
```

Each directory also has its own `python3 -IB verify.py`. Checks include exhaustive small games, inclusion–exclusion against direct counting, 4,352 binary tensors and 15 exact comparisons with the full size search. The transition test uses floating-point comparisons. Its approximation can still have visible error at moderate sizes. Small examples can even show negative covariance where a limiting covariance is positive. The asymptotic claims rest on the written proofs.

## Q416–Q420 · Snakes, repetition and computation

[Explore the five answers](https://matthew-eucaristo.github.io/math-problems/?view=entries&q=Q416-Q420) to [Marikov, Section 8](https://arxiv.org/pdf/2612.24925v1#page=9). Five source questions share three proof notes. The results are proposals for review, with no claim of first publication, peer review or proof-assistant verification.

* [Q416](../problems/two-snake-copies/) proves Problem 4, an assertion the source credits to Yann David. The two-copy test also controls side contacts.
* [Q417](../problems/snake-turns/) answers Problem 5 by adapting the continuous angle in Lemma 6.1 to a finite walk. The spiral shows sharp order, with no claim of a sharp constant.
* [Q418, Q419 and Q420](../problems/snake-tiles/) address Problems 1, 3 and 2, in that order. The proof gives explicit finite rules, a reduction for existence of a periodic tail and a separate reduction for bounded family size. The numerical bound of 24 applies only to the variable part before symmetry closure. The auxiliary code checks the circuit, geometry, tags and examples. It does not enumerate the forbidden families. Related constructions include [Durand, Romashchenko and Shen](https://arxiv.org/pdf/0910.2415v7#page=5) and [Kari’s space-filling paths as discussed by Barbieri and Bitar](https://arxiv.org/pdf/2611.36593v1#page=40).

| Source | SHA-256 |
|---|---|
| 2612.24925v1 | `5bd319d75653ae67fbfd0d54a2c5c03e1b566ad5ebf683ae4aedbd4d2009912e` |
| 2611.36593v1 | `4d23122959d3594f5d1c2fb4e248a8c5438ea3f6a270deee0f20f33ba8ed0ed1` |
| 0910.2415v7 | `a641c72039849e0eca20ec2fffac35085d5febbe4c40a8a2111686a8db53e0d7` |

Searches on arXiv included snake tilings, periodic snakes, neighbor avoidance, net turning, plane filling and self-simulating tilings. The searches cannot rule out equivalent earlier arguments. Replay with `python3 -IB scripts/check_research.py two-snake-copies snake-turns snake-tiles` and `python3 -IB independent.py` in each linked folder.

## Q411–Q415 · Stars, switches and spectra

[Explore five answers from three December papers](https://matthew-eucaristo.github.io/math-problems/?view=entries&q=Q411-Q415). The questions appear in the closing sections of the cited versions. These are proposed proofs, with no claim of first publication, peer review or formal verification.

* [Q411](../problems/star-components/) and [Q412](../problems/star-centers/) answer the two questions at the end of [Kittipassorn and Tulabadee, Section 6](https://arxiv.org/pdf/2612.43713v1#page=19). Q411 uses the adjacent ratio identified by the authors and proves that optimizing over all hosts gives the stated cutoff. The finite reversal table uses a computer-assisted proof. Q412 is for each fixed forbidden path length and sufficiently large stars. The sufficient star sizes are not claimed to be optimal.
* [Q413](../problems/seidel-repeats/) concerns the repeated-degree selector Q in [Gervacio, Section 7](https://arxiv.org/pdf/2612.42550v1#page=17). The proof includes a direct table for small odd orders. The longer periods in the source concern a different selector.
* [Q414](../problems/neighbor-degrees/) and [Q415](../problems/repeated-cycle/) address separate questions in [Meng, Bian and Lin, Section 8](https://arxiv.org/pdf/2612.41696v1#page=29). The determinant argument recovers neighbor-degree profiles using the full family of spectra. The second note classifies spacings for which recovery of a cycle pattern with one repeated degree is guaranteed, and gives failures for every other spacing. Particular assignments of the degree values can have additional constraints.

| Source | SHA-256 |
|---|---|
| 2612.43713v1 | `73c43f1a9e01d4c050ed555fdc488be4eb4a61456364fd857c740bf5e4d743aa` |
| 2612.42550v1 | `4623d6c242fd1494054e2a97537640359dd95700bffb1485b308d2632458146f` |
| 2612.41696v1 | `8bb4adf0427aec28f42cc6040f3c6c38feff46335ebf0582e8248ba4629c93ac` |

Related-work searches on arXiv included disjoint stars, forbidden paths, star forests, antiregular Seidel switching, complete truncations, weighted spectra and cycles. The search can miss equivalent results under other descriptions. Run `python3 -IB scripts/check_research.py star-components star-centers seidel-repeats neighbor-degrees repeated-cycle` and `python3 -IB independent.py` inside each linked folder. The second switching check reads the formula from the first file and computes the orbits separately.

## Q406–Q410 · Balancing labels on graphs

[Explore the five problems](https://matthew-eucaristo.github.io/math-problems/?view=entries&q=Q406-Q410) from [Xu, Lau and Zhang, §6](https://arxiv.org/pdf/2610.14486v1#page=13). Four notes give two answers, including a credited earlier result, and three partial results. These are written arguments and finite checks, without a claim of formal verification, review or priority.

* [Q406](../problems/even-hubs/) treats Problem 6.1 by reversing three intervals. The source’s Theorem 3.1 concerns odd multiplicity. [Q407](../problems/odd-hubs/) uses the two cyclic orders allowed on [page 2](https://arxiv.org/pdf/2610.14486v1#page=2). The labelling with 27 edges shows that the two parameters alone cannot specify the value in Problem 6.2. The base-order case and every case with multiple connectors are settled. The remaining order dependence is only partially classified.
* [Q408 and Q409](../problems/cycle-products/) share a construction. The star product in Problem 6.3 for odd cycle length is already implied by [Lau, Shiu and Ng, Theorem 3.18 and the discussion above it](https://arxiv.org/pdf/1805.04888v1#page=13). The note also treats even lengths, including cases beyond the sufficient conditions in the source’s §5. For Problem 6.5 the general result concerns a biregular factor, with a separate equal-degree case for cycle products.
* [Q410](../problems/middle-graphs/) gives exact values for stars, short paths and cycles in Problem 6.4. Even cycles are credited to the paper’s Corollary 4.2. The odd case uses Q407, without counting this application as another independent proof. The bounds for longer paths are one apart.

| Source | SHA-256 |
|---|---|
| 2610.14486v1 | `922ad589ee5a2a42666a8c9095d53a5cf01c799144967267bd1012fba0515b29` |
| 1805.04888v1 | `53bb81120f5869ab88bf0d808c49f172fb5e797c895986f5f2ef34aee013a04d` |
| 2112.04142v1 | `06abfdfdddda37b13a03f188af1a7edd9a8a8dad01cd06adb1f05a43d2c14a33` |
| 2612.15117v2 | `40fc249ff2a4f6bed78d7c0256ace9c6efb01bc65a2eb01dff2a8d686cefe278` |

Other comparisons include [cycle-related joins II](https://arxiv.org/pdf/2112.04142v1) and [Lau’s cut-and-merge paper](https://arxiv.org/pdf/2612.15117v2), which studies total labellings. ArXiv searches included local antimagic labelling, direct and tensor products, middle graphs, cycles and bipartite graphs. Index coverage is incomplete. Run `python3 -IB scripts/check_research.py even-hubs odd-hubs cycle-products middle-graphs` and run `python3 -IB independent.py` in each of the four directories.

## Q399–Q405 · From Lucas numbers to lattice points

[Explore seven questions](https://matthew-eucaristo.github.io/math-problems/?view=entries&q=Q399-Q405). Six proposed answers and one partial classification in six notes. These written arguments and finite checks have no claim of formal verification, peer review or priority.

* [Q399](../problems/lucas-first/) proves the minimum in [Ashburn, Conjecture 15](https://arxiv.org/pdf/2610.05776v1#page=7) for every number of rows from two on. The source proves that the proposed Lucas number works and checks the minimum through ten. The note generalizes both the hit and minimality arguments to all positive integral parameters.
* [Q400](../problems/latin-stair/) proves the enumeration in [Daugherty et al., Conjecture 6.3](https://arxiv.org/pdf/2610.29291v1#page=12). The extra criterion covers shapes with repeated shortest row. Compare [Chow and Fan, Proposition 7](https://arxiv.org/pdf/math/0205288v1#page=12) and the source’s Theorem 3.2. The general wide partition conjecture remains open here.
* [Q401](../problems/mixed-parameters/) treats [Clarke, Conjecture 8.5](https://arxiv.org/pdf/2610.17988v1#page=38) via mixed degrees and the paper’s Lemma 7.3. The consequence for Remark 8.9 is confined to involutions. [Q402](../problems/fixed-polygon/) excludes the obstruction in [Question 6.7](https://arxiv.org/pdf/2610.17988v1#page=27). This improves the dimension bound in Question 6.8 without determining the minimum.
* [Q403](../problems/minimal-join/) refutes the three conditions of [Question 6.6](https://arxiv.org/pdf/2610.17988v1#page=27) using the construction attributed to Ziegler in [Example 9.2](https://arxiv.org/pdf/2610.17988v1#page=40). The note supplies an inclusion-minimality argument, an explicit simplex and a family. Earlier counterexamples by Chalmers, Clarke and Ziegler are discussed in Clarke §9 and in [the work on rational simplices and cross-polytopes](https://arxiv.org/pdf/2610.41529v2#page=1). The comparison with the independent preprints is through these sources.
* [Q404 and Q405](../problems/odd-dilates/) share one note. The odd case of [Conjecture 8.7](https://arxiv.org/pdf/2610.17988v1#page=39) follows by coefficient selection. The even result is credited to [Stapledon, Theorems 1.4–1.5](https://arxiv.org/pdf/2311.17273v3#page=3). The answer to Question 8.8 is partial. Clarke’s Example 5.6 gives precisely the odd scales starting at three by exact polynomial interpolation. The general finite cutoff uses Q401.

| Source | SHA-256 |
|---|---|
| 2610.05776v1 | `3598f412bf41b5594597356abea3aa92a7154b21cd615f77801e9d7aacf01036` |
| 2610.29291v1 | `01622265a2d1dc917af966d9b34b6773729148c2d2174485873d3acab148b1e9` |
| math/0205288v1 | `73870f6ee82ed3b84c66c08eac5e2ab76cbed81287ec81c05c42795e82da46ae` |
| 2610.17988v1 | `ae0e90ad42ea400711b6a41f5779c473aa493374ce3cc1a500c3713f2cceb8e5` |
| 2610.41529v2 | `59483d1a7dee4132ebede791b3ce4ac7eb19c21cc09ba819b54bfe3c74e6738b` |
| 2311.17273v3 | `44f2b4e01cbd43f325a797f856487d7d09c70025538a4ae8eca1d2f57b709aca` |

Searches on arXiv included A358359, Kimberling, Lucas numbers, wide partitions, Latin tableaux, equivariant Ehrhart theory, effectiveness, polynomiality and dilations. Results indexed under other terms or outside arXiv may be missing. Run `python3 -IB scripts/check_research.py lucas-first latin-stair mixed-parameters fixed-polygon minimal-join odd-dilates` and run `python3 -IB independent.py` within each of these six directories.

## Q396–Q398 · Coloring edges and counting neighbors

[Explore the three questions](https://matthew-eucaristo.github.io/math-problems/?view=entries&q=Q396-Q398). Three proposed answers, with no claim of priority, peer review or formal verification.

* [Q396](../problems/outerplane-six/) answers the question after [Theorem 2](https://arxiv.org/pdf/2610.37497v1#page=2), also stated in [Vuolo §4.2](https://arxiv.org/pdf/2608.09787v1#page=5). Vuolo attributes the upper bound with six colors to Martin, Ruszinkó and Sárközy, whose October version states nine. The lower bound deciding the question uses a 13-vertex counterexample to five. Finite tables give a separate upper check at six, seven and eight. Minimality uses a separate search and is unnecessary for the sharp constant.
* [Q397](../problems/planar-neighbors/) gives the sharp constant ten in [Question 21](https://arxiv.org/pdf/2610.37497v1#page=20). Compare [Li, Rao and Wang, Theorem 4](https://arxiv.org/pdf/1706.02476v2#page=2) for the earlier minimum-degree-five case, and [Hu, Kong and Xue, Theorem 1](https://arxiv.org/pdf/2612.08750v1#page=2) for the ordinary coloring bound. The structural proof is independent of the computations.
* [Q398](../problems/degenerate-palettes/) addresses the final question of [Jiang §4](https://arxiv.org/pdf/2609.12519v1#page=12). Theorem A in that paper treats the planar case already. The general bound of [Hu, Kong and Wang, Theorem 1.1](https://arxiv.org/pdf/2609.02845v1#page=2) has an additive term depending on degeneracy and common neighbors. The proposed proof removes it even for lists at a sufficiently large degree. The finite tests check local counts and matching, with no extrapolation from small graphs.

| Source | SHA-256 |
|---|---|
| 2610.37497v1 | `cebf9c4f1b22d1add4018687b2e4b278c68d7d7566cca20065fe38d42a9e5f43` |
| 2608.09787v1 | `82bba69eefa1b73e7d5ab2abcb842137c007bb6fa08fe0960d65dd51e3bf3879` |
| 1706.02476v2 | `02fe9a34fb11d56978fcd68722c00b52c3c5b9ec6d160958334affdcbd77ab24` |
| 2612.08750v1 | `f8c15faf29274ea43c99ac87a372cbab6b06f1e450cc8ea8192bc2e37875d1a3` |
| 2609.12519v1 | `14fa0a6e755df558cb6c0ae4dc1d7340052a97995fab5eb2223a0e56830a9061` |
| 2609.02845v1 | `a79e4af468034794abd8b58e28796a59563943786368e870b23816ac685d6868` |

Searches on arXiv included outerplanar B-colorings, rainbow four-cycles, light stars, bounded codegree, degeneracy and list coloring. Related results under other names or in other venues may be missed. Run `python3 -IB scripts/check_research.py outerplane-six planar-neighbors degenerate-palettes`. Each directory also includes an `independent.py` check. Q396 documents the two additional C++17 programs.

## Q393–Q395 · Recoloring and spectral radii

[Explore the three questions](https://matthew-eucaristo.github.io/math-problems/?view=entries&q=Q393-Q395). Two proposed answers and a partial result appear in three notes. No claim of priority, peer review or formal verification is made.

* [Q393](../problems/hypergraph-recoloring/) answers [Question 18](https://arxiv.org/pdf/2611.17022v1#page=12) with a finite distance formula, an exact algorithm for the least palette size, a sharp general bound and closed formulas for complete uniform families. The rotations and partition recurrence build on [Q114](../problems/recoloring-threshold/). This is an exact algorithm with exponential enumeration. The later [Theorem 2](https://arxiv.org/pdf/2612.41364v1#page=2) already addresses the separate graph diameter conjecture in §8 of the November paper.
* [Q394](../problems/narrow-recoloring/) addresses the question about additional graph classes in [§6](https://arxiv.org/pdf/2612.41364v1#page=7) using two width bounds. It adapts the permutation block in §4 and uses the upper bound in Theorem 1. This is a partial result on the class question. The planar target of Q115 stays open here.
* [Q395](../problems/zagreb-hubs/) answers [Conjecture 6.1](https://arxiv.org/pdf/2611.05057v2#page=15). The same proof applies to every real power of the degree product at least one. The note separately proves a sharp cutoff at order 15 for three independent cycles and exponent one, using finite polynomial certificates. The source reports an enumeration through 12 and compares the two leading families through 200. Its Theorem 1.1 already settles the first three cyclomatic numbers for exponent one.

| Source | SHA-256 |
|---|---|
| 2611.17022v1 | `3f70f784b3f840fdaf1b1e18a9139ed58d9c6a46217915487ce8e55ab82c0e48` |
| 2612.41364v1 | `4bc135a43f5f417b19adfea583d6c0896368d5955948db784838416da9063186` |
| 2611.05057v2 | `c33d23198bddfce47c79687c013b7e80da63303a5a8a8b58c4e6228cf02136a9` |

Searches on arXiv included hypergraph recoloring, stability thresholds, second Zagreb spectral radius, cyclomatic number and degree-based weighted adjacency. Other terminology or venues can hide related results. Run `python3 -IB scripts/check_research.py hypergraph-recoloring narrow-recoloring zagreb-hubs`. Each folder also has an `independent.py` check. The last uses SymPy, tested with 1.14.

## Q388–Q392 · Positive submatrices and products

[Explore five questions from Păun, version 3 of 14 December 2026](https://matthew-eucaristo.github.io/math-problems/?view=entries&q=Q388-Q392). Four notes cover one question posed in prose, three numbered counting problems and a conjecture. Two counting problems share their main argument. These are proposed answers without a claim of priority, formal verification or peer review.

* [Q388](../problems/partition-products/) addresses the converse in [Remark 1.22](https://arxiv.org/pdf/2611.41266v3#page=13). The source gives a counterexample with a zero row in one factor and asks about factors with no such row. The symmetric example meets that restriction. The note also gives two one-factor criteria and a correspondence with hypergraph colorings.
* [Q389 and Q390](../problems/submatrix-counts/) answer [Problems 1.23 and 1.24](https://arxiv.org/pdf/2611.41266v3#page=14). Both follow by counting eligible rows after choosing the columns. The support transform for positivity and capped sums for integral thresholds use different computations.
* [Q391](../problems/positive-partitions/) answers both parts of Problem 1.25. The refinement interpretation is based on Definitions 1.17–1.19 and [the earlier Definitions 2.10–2.12](https://arxiv.org/pdf/2304.05227v1#page=6). The note handles other interpretations separately.
* [Q392](../problems/markov-counter/) refutes [Conjecture 2.13](https://arxiv.org/pdf/2611.41266v3#page=19) with zero rows permitted. Exponential lower bounds of Martyugin, discussed by [Gerencsér, Gusev and Jungers](https://arxiv.org/pdf/1602.07556v1#page=6) and [Vorel](https://arxiv.org/pdf/1403.3972v4#page=5), already imply this failure. The note supplies a direct example at order eleven. Conjectures 2.6 and 2.10 remain outside the conclusion.

The versioned arXiv downloads matched the unversioned PDFs. The SHA-256 checksums follow.

| Source | SHA-256 |
|---|---|
| 2611.41266v3 | `b774e4290eacdde06e1d9d29ab3ad8320eb4fd13598e332cc1b2762c2604c92c` |
| 2304.05227v1 | `3ea966f936317b7fb4dc76a7678522f79bfad382b2d48d35946c4d51f619acc4` |
| 1602.07556v1 | `ef299dce760a09a778e73d38bc8aaea6fce51e55af2c951ecc13e3c88c65dffb` |
| 1403.3972v4 | `c71622e79a6094562cc9374ec5fc01e403e213c7e5099decdd98ff5063bc575a` |

The arXiv searches covered row-allowable matrices, partitions, positive columns and careful synchronization. They can miss work under other names or elsewhere. Run `python3 -IB scripts/check_research.py partition-products submatrix-counts positive-partitions markov-counter`. Each of the four folders also contains an `independent.py` check. These finite checks complement the mathematical arguments.

## Q382–Q387 · Double stars and Bohr recurrence

[Explore the six questions](https://matthew-eucaristo.github.io/math-problems/?view=entries&q=Q382-Q387). Five have answers, including two attributed results. The limit question has a partial answer. There is no claim of formal verification, peer review or historical priority.

### A tree with two centers

[Khamseh and Safareh, pages 7–8](https://arxiv.org/pdf/2612.18292v1#page=7) give the equality decision at one leaf per side and failures at 10, 15 and every value from 28 on. Their Question 1.2 concerns the maximum of the tree order and the threshold of the largest star.

* [Q382](../problems/double-star-threshold/) proposes six as the first failure in Problem 9.1, plus four exact thresholds. Two independent searches exclude bad colorings on 6, 8, 10 and 12 vertices. For 15, 18, 20 and 22 vertices, the proof combines counting arguments with two checks of the possible neighborhood sizes.
* [Q383](../problems/double-star-growth/) treats growth in Problem 9.2. It uses the familiar three Clebsch graphs on 16 vertices, proves a linear gap, proposes an upper bound with a polynomial certificate and proves convergence. The limiting constant still needs to be evaluated.
* [Q384](../problems/double-star-extensions/) treats the separate question about other parameters at the end of Problem 9.2. It proposes counterexamples for every fixed number of colors at least three, including cases in which the star threshold strictly exceeds the tree order.

### A clock and a moving point

[Goswami and Nagar, page 18](https://arxiv.org/pdf/2612.16640v1#page=18) pose three related problems. We take integer return times to neighborhoods of the point as in their proof of Proposition 3.19. Q385 explains the difference from reading the display in Definition 3.18 literally.

* [Q385](../problems/bohr-translates/) answers Problem 3.25 by Theorem 3.21 of the paper. This is a direct consequence.
* [Q386](../problems/bohr-coding/) answers Problem 3.26 negatively. It uses standard almost automorphic dynamics and gives a specific rotation, the two boundary readings and a classification for the example.
* [Q387](../problems/bohr-fibers/) answers Problem 3.27 on the orbit closure. In the minimal compact metric setting this follows from Huang, Shao and Ye, [Theorem 6.8](https://arxiv.org/pdf/1110.6599v1#page=30) and [Theorem 8.2.1](https://arxiv.org/pdf/1407.1179v1#page=79) at order one. The note includes a compact Hausdorff argument and a distal skew rotation.

### Sources and checks

Versioned PDFs matched the unversioned copies. The SHA-256 checksums follow.

| Source | SHA-256 |
|---|---|
| 2612.18292v1 | `0d8225ac703a2fed6bfd0d990149726d6652a9aff0efb32de5f435a4c658349c` |
| 2612.16640v1 | `f3a52d603cddea5a9d2aad7c0f359d3b87c04935e129c4ec160f5a71c0118467` |
| 1110.6599v1 | `abec16160aa445e4c3042cadc6c0a37a5f8aa148f17df725584053cee73ae41d` |
| 1407.1179v1 | `841fe4965489c99f387d287588f5895edb200eaae375db53e2c54c0ae23013e3` |

Searches on arXiv used double stars, chromatic Ramsey numbers, Bohr recurrence and almost automorphic points. Other terminology and work outside arXiv can be missed. Run `python3 -IB scripts/check_research.py double-star-threshold double-star-growth double-star-extensions bohr-translates bohr-coding bohr-fibers`. Q382 needs a C++20 compiler. Its optional SAT route and the second checks for the other notes are documented in the proof directories. The number of graphs, profiles, computations or return sets does not increase the question count.

## Q379–Q381 · Saturation for degree-monotone paths

[Explore the three questions](https://matthew-eucaristo.github.io/math-problems/?view=entries&q=Q379-Q381). [Ranđelović, page 12](https://arxiv.org/pdf/2612.26514v1#page=12) asks Problem 15 for general fixed path order and singles out two exact-value questions immediately afterwards. The first two entries address those exact questions. The third is one case of Problem 15. All three are proposed results. The proofs include finite checks and have no claim of peer review, formal verification or priority.

* [Q379](../problems/monotone-five/) proposes all values for five vertices. The six-vertex repeating block predates the two December papers. Ranđelović and [Davoodi](https://arxiv.org/pdf/2612.23384v1#page=2) settle residues zero and one. The note rules out equality in the other residues except at order nine.
* [Q380](../problems/monotone-six/) proposes an exact residue table for six vertices, including exceptions at orders 6, 7 and 15. Both papers obtain the asymptotic constant. Davoodi also gives the exact multiples of twelve. The residual computation separates the cost-free triangles without assuming they form disconnected blocks. A Python enumeration and an independent C++17 enumeration test the classifications and exclusions.
* [Q381](../problems/monotone-seven/) uses the cubic-component lemma proved with Q380. The proposed limit for seven vertices is 32/23, attained at every multiple of 23. Its lower bound and Q380 imply eventual monotonicity for the step from six to seven in [Caro, Lauri and Zarb, Problem 4](https://arxiv.org/pdf/1409.5213v1#page=11). This is a corollary. Problem 15 for arbitrary path order is still open here.

The versioned PDFs matched the unversioned downloads. SHA-256 checksums follow.

| Source | SHA-256 |
|---|---|
| Ranđelović, 2612.26514v1 | `803b120f29333eb7751e0e8a9cd25a894c9bad2dfe433fb45bc7df7327cdfe97` |
| Davoodi, 2612.23384v1 | `529f699837e15c56e3ba10e6bec6f4e67b0ae5240cd0e25b18281878fbaa8bfa` |
| Caro, Lauri and Zarb, 1409.5213v1 | `a79405c9961839431a1299afe5a5dd725fe8e934dc0d1225f3727e31c1741ce1` |

The arXiv searches paired “degree-monotone” and “degree monotone” with “saturation”, “limit” and “saturation number”. They can miss unpublished work and other terminology. Davoodi cites Z. He, DOI 10.5281/zenodo.25122257. We could not independently retrieve that preprint and rely only on Davoodi's own structural lemmas and the statements in the retrieved papers.

Run `python3 -IB scripts/check_research.py monotone-five monotone-six monotone-seven` in the Math Problems repository. Each note gives its independent replay. The counts of constructions, inserted edges and tested inequalities measure verification work only.

## Q376–Q378 · Granular graphs

[Explore the three questions](https://matthew-eucaristo.github.io/math-problems/?view=entries&q=Q376-Q378) or [read the shared proof and exact checks](../problems/granular-graphs/). All three come from [Hanlon, Moon and Park, §6, page 15](https://arxiv.org/pdf/2612.37901v1#page=15), 22 December 2026. These are proposed answers over the complex numbers without a claim of priority, external review or formal verification.

* Q376 classifies trees and forests. The paper proves the star and spider cases, gives a lemma on lengthening arms and reports examples with two branch vertices. The new step proposed here handles arbitrary pairs of centers at distance two and excludes all other branch patterns.
* Q377 addresses the cycle conjecture. The paper reports checks through eight vertices. The note reduces all basic weights to matchings and gives a total Betti number formula via a transfer matrix.
* Q378 treats arbitrary finite simple graphs and therefore includes both earlier cases. The proposed chain map for inserting three vertices reduces the remaining possibilities to a finite list. The 294 labelled cases, the 1,756,672 basis elements of the positive cases and the optional 71,010 vertex additions describe checks, not additional research problems.

The versioned PDF matched the unversioned download with SHA-256 `b1ae0b3a27efecba61ccf0b7aab4b3df326ee5b671f3e2a276f4cdb75fa5b6d6`. Searches on arXiv for graph Lie algebra homology, granularity, Betti numbers of cycles and nilmanifolds can miss other papers and unpublished work.

Run `python3 -IB scripts/check_research.py granular-graphs` and `python3 -IB problems/granular-graphs/dual.py`. The independent dual calculation uses the same case list. The optional census and the graph classifier have instructions in the note.

## Q372–Q375 · Three cycles and matching determinants

[Explore four questions from two papers](https://matthew-eucaristo.github.io/math-problems/?view=entries&q=Q372-Q375). These are proposed answers, including the stated interpretations of “canonical” in Q374. They have no claim of priority, external review or formal verification.

* [Q372](../problems/tricyclic-distance/) addresses [Hayat and Khan, Problem 5.1](https://arxiv.org/pdf/2612.32925v1#page=14), 20 December 2026. The source excludes multiple leaves and attached cycles. A bound on consecutive degree-two vertices leaves 19 multigraphs. Two integer searches give the same survivor, K₂,₄. The 801,298 length assignments and 330,913 representatives describe the same search space.
* [Q373](../problems/average-roots/) proposes a proof of [Mira-Albanés, Conjecture 6.6](https://arxiv.org/pdf/2612.29742v1#page=24), 17 December 2026. The substitution of independent labels with ties allows the principal submatrix method of [Leake and Ravichandran, Theorem 2.12](https://arxiv.org/pdf/1609.04195v2#page=9). The paper by Mira-Albanés reports tests through seven vertices. The claim for all sizes rests on the argument in the note.
* [Q374](../problems/skew-support/) addresses Remark 6.7 of the same preprint. Q373 implies that a matrix supported on a matching exists. The paper’s own four-cycle calculation rules out invariance of absolute weights under automorphisms. A canonical isomorphism class is a weaker condition. Full support with repeated roots and no symmetry condition is not asserted.
* [Q375](../problems/unicyclic-deck/) addresses [Remark 6.10](https://arxiv.org/pdf/2612.29742v1#page=25) for connected unicyclic graphs. The result uses the paper’s cycle expansion and derivative identity. The new step proposed here recovers the remaining coefficient from the minimum on the cards and the first noninteger coefficient. The paper cites a related result in preparation about a polynomial with extra cycle variables. That manuscript was not used.

Versioned PDFs matched the corresponding unversioned downloads. SHA-256 for 2612.32925v1 was `f2c6cdefe83dad42a095d327b1edfc09e48ab239ae448bfdec1b8e661051294a`, for 2612.29742v1 `0cad19f98ae8d62f5a1022b95dea416dfb80d8cf5a37f55011cd2e521bd1cda4` and for 1609.04195v2 `8fc2ad38f129b092e8d85f27d8f7d30c7e255215a526b4a9eea5af5f32cf8b62`. Searches on arXiv for the problem titles, tricyclic distance spectra, graph reconstruction and interlacing for submatrices can miss other results.

Run `python3 -IB scripts/check_research.py tricyclic-distance average-roots skew-support unicyclic-deck`. Q372 gives a separate C++ replay command.

## Q368–Q371 · Four notes on one Hamming graph paper

[Compare all four](https://matthew-eucaristo.github.io/math-problems/?view=entries&q=Q368-Q371). The source is [Hayat and Khan, §7, Problems 7.1–7.4](https://arxiv.org/pdf/2612.41461v1#page=15), 24 December 2026. The notes share arguments. Two give partial results. Two answer narrower, explicitly stated questions.

* [Q368](../problems/hamming-odd/) proves a conditional result for Problem 7.1. All distance sums must be equal for this argument to apply. The finite exceptional case uses two enumerations in different orders. Their agreement concerns the finite test only.
* [Q369](../problems/hamming-even/) gives bounds for Problem 7.2. The signed-label construction is from §3 of the paper. The proposed supply of patterns comes from line arrangements. The lower bound assumes equal sums. The upper bound applies without this assumption and improves the paper’s dimension at every even alphabet size at least ten.
* [Q370](../problems/hamming-diameter/) addresses the structural part of Problem 7.4. It gives necessary and sufficient vector conditions, a restriction on possible dimensions, and constructions in infinite ranges. The parametrization may repeat graphs. Existence in some dimensions remains unsettled here.
* [Q371](../problems/hamming-square/) answers the two-position case of Problem 7.3 for three through five symbols, gives the five-symbol identification for Problem 7.1 and bounds the first possible dimension at four symbols in Problem 7.2. The case of three symbols is known by [Suil O, Theorem 1.1(c)](https://arxiv.org/pdf/2611.00126v1#page=2) as noted in the original paper. Counting the three parameters separately would overstate the contribution.

The versioned source PDFs matched the unversioned files. SHA-256 for 2612.41461v1 was `0f7290260a13696886d2813287465124af8892287768ed0f34cfab3ffddf99ba` and for 2611.00126v1 was `02df70584567d280c8b79b3f41dfbfdd6b82f466f5a8db2ebe014c1ec5b1a05d`. Searches on arXiv for Hamming graphs, distance spectra and related constructions may miss prior work. No claim of priority, external review or formal verification is intended.

Run `python3 -IB scripts/check_research.py hamming-odd hamming-even hamming-diameter hamming-square`. Q368 and Q371 include separate C++ programs with build commands in their notes.

## Q363–Q367 · Five questions from one parking paper

[Compare the five results](https://matthew-eucaristo.github.io/math-problems/?view=entries&q=Q363-Q367). The questions come from [Clifton, Harris and Khaqan, §5](https://arxiv.org/pdf/2611.29890v1#page=27), 23 November 2026. The two rules always occupy the same spots. They can leave different cars there. M sends the newcomer to the first vacancy. B sends the old occupant there.

* [Q363](../problems/parking-minimum/) is partial. The authors list minima through ten cars. The proposed extension through fifteen uses a pruned search with two branching orders. At sixteen a single branching order covers all sixteen positions of the last car. The independent replay confirms 73,305 histories for the displayed order. Its minimality and uniqueness depend on the pruned search. The unpruned calculation reaches thirteen. A restricted average improves the exponential upper bound in Remark 4. There is no formula for the general minimum here.
* [Q364](../problems/parking-motzkin/) expresses the number of lists for a fixed initial run by at most twice its length in consecutive Motzkin numbers. Theorem 1.8 and its corollaries treat the first three cases.
* [Q365](../problems/parking-displacement/) gives algorithms for arbitrary distance multisets and compares the counts for all pairs and for each fixed nonempty multiset on sufficiently long streets. The proof uses the paper’s Theorem 1.16 for B on pairs. In Theorem 1.14 on [p. 22](https://arxiv.org/pdf/2611.29890v1#page=22) the displayed count for a single distance lacks the factor n! present in the authors’ [proof on p. 23](https://arxiv.org/pdf/2611.29890v1#page=23). We use the latter normalization. The additional comparison question for varying larger multisets remains open here.
* [Q366](../problems/parking-agreement/) gives a criterion for matching distance multisets, a recurrence by number displaced and an exponential probability bound. It uses the counts of displaced cars in the original §4.
* [Q367](../problems/parking-street/) treats the extra-space question for counts by outcome, their extremes and their multiplicities, and both distributions by number of cars displaced. The distance results in Q365 and Q366 also allow spare spots. This is a specified extension of the paper, with no claim to exhaust possible variations.

The PDF for 2611.29890v1 matched the unversioned download. SHA-256 was `b451b465916cbd9d767558fb7e1ac42605e7e4cdba366c0bdb7a2403706d4841`. Searches for the title and the parking rules may miss other work. These are proposed results with computational checks. No claim of priority, peer review or formalization is intended.

Run `python3 -IB scripts/check_research.py parking-minimum parking-motzkin parking-displacement parking-agreement parking-street` and `python3 -IB problems/parking-displacement/verify.py --pairs`. The two larger C++ searches have separate instructions in Q363. The 1,021,076 direct simulations through seven spots test several claims on the **same** lists.

## Q361–Q362 · What a spare point changes in a Kneser coloring

[Compare two questions](https://matthew-eucaristo.github.io/math-problems/?view=entries&q=Q361-Q362) from two December 2026 preprints. Both results count families of sets, each once regardless of the number of ways to color them.

* [Q361](../problems/kneser-omissions/) gives a proposed disproof of the universal classification in [Huajun Zhang, Conjecture A](https://arxiv.org/pdf/2612.43430v1#page=18). The 25-point example suffices. The proof extends it to every $k=r\ge8$, $n=3r+1$, and gives three further examples. The colorable family ties the best partition in the conjecture. Its point frequencies rule out that representation. The unrestricted maximum is undetermined here. [Naserasr and Wang, §2.1](https://arxiv.org/pdf/2612.42004v1#page=6) discuss related constructions with triples and a spare point, including the work of Kiselev and Kupavskii. The counterexample fits their weighted framework, so it does not refute their conjectures.
* [Q362](../problems/kneser-triples/) proves the proposed structure in [Naserasr and Wang, Conjecture 3](https://arxiv.org/pdf/2612.42004v1#page=6) and [Zhang, Conjecture B](https://arxiv.org/pdf/2612.43430v1#page=18) for triples. This is one question common to the two sources. [Section 7.1](https://arxiv.org/pdf/2612.42004v1#page=25) already announces the optimum size, and both papers establish the case of two colors. Our argument uses [Polcyn and Ruciński, Theorems 2–4](https://arxiv.org/pdf/1608.06114v1#page=3) and also counts labelled families at the largest two sizes. The conjecture for general set sizes remains open here.

The arXiv checks covered the source titles, Kneser graphs and partial colorings, maximum colorable families, unions of intersecting families, deletions and intersecting triple systems. Later work and overlap outside these searches remain possible. No priority or formal verification is claimed. The versioned PDFs matched the downloads by identifier. Their SHA-256 digests are

| Source | Digest |
|---|---|
| 2612.43430v1 | `272d2a07ccd1b6e74ba11d2c6ee522ba5349c58f8a54909ff4b1b76e9cf21e92` |
| 2612.42004v1 | `a2ce33f420674d5eff7d7cadaef1abe1eb4a30c619cb7ccfc7f6192d1da311f0` |
| 1608.06114v1 | `66d73a18d741a78feb7ce4bde852613149de0d8fd32ecb2fe404947994c43b7c` |

Run `python3 -IB scripts/check_research.py kneser-omissions kneser-triples`. The separate [C++ replay](../problems/kneser-omissions/profiles.cpp) checks 38,230,290 exact polynomial profiles for Q361. These are verification cases.

## Q356–Q360 · When sensors lose their names

[Five entries](https://matthew-eucaristo.github.io/math-problems/?view=entries&q=Q356-Q360) cover two July 2026 papers in three notes. There are four proposed answers at the stated scope and a partial result. They share techniques. Counts of graphs, sensor sets and search states measure verification work.

* [Q356 and Q357](../problems/subdivided-complete/) treat [Problem 24 and the question that follows](https://arxiv.org/pdf/2607.10311v1#page=27). The edge argument covers every original order from three up. The vertex spectrum covers the one-subdivision case only. This extends [Tables 1 and 2](https://arxiv.org/pdf/2607.10311v1#page=22) in that column. Exhaustive small checks work directly on distances as well as by degree sequences.
* [Q358 and Q359](../problems/all-landmarks/) address [Problems 5.1 and 5.2](https://arxiv.org/pdf/2607.28813v1#page=7). Allikvere supplied the original order-11 example in [Table 1](https://arxiv.org/pdf/2607.28813v1#page=4). The note uses it as a forcing block, includes two further blocks and gives certificates at every small order. Python and C++20 separately checked the 134,215,680 subsets across orders 11–26. For 27–77, small-block forcing reduces the rest to 2,294 choices. A path handles every larger order. The diameter conclusion gives an infinite family. A structural classification of all extremizers remains open here.
* [Q360](../problems/landmark-growth/) gives quadratic order for the logarithm of each count in [Problem 5.3](https://arxiv.org/pdf/2607.28813v1#page=7). This is a lower-bound construction and a trivial upper bound, with no claim of an exact asymptotic equivalent.

We compared the source PDFs to the cited arXiv versions. We searched arXiv for multiset dimension, the edge and vertex variants, subdivisions, the authors and the extremal questions. The later [hypercube paper](https://arxiv.org/abs/2608.09983) treats a different family. Work outside this search may overlap these notes. The arguments are open for independent review. The checks are executable tests and finite certificates. No formal verification or priority is claimed.

The SHA-256 values of the two source PDFs are

| Source | Digest |
|---|---|
| 2607.10311v1 | `4f3c25c5364fa3b453687d4968c8dba7d2dd9eeacbc7d74ce25342d55148bdf1` |
| 2607.28813v1 | `4fd417095c00e982e60b7ebf55f95af95e7a4463a80c3416d6b1964f5912e078` |

Replay with `python3 -IB scripts/check_research.py subdivided-complete all-landmarks landmark-growth`. For the separate C++ test follow the instructions in [the all-landmarks note](../problems/all-landmarks/).

## Q344–Q355 · Spectra of cographs and threshold graphs

[These twelve entries](https://matthew-eucaristo.github.io/math-problems/?view=entries&q=Q344-Q355) cover named questions and subquestions from **four source papers, in eight proof notes**. Three papers appeared in October or November 2026. One question came from July 2025. These are proposed mathematical arguments with executable checks. Several entries share a method, and the total is not a count of independent discoveries.

* [Q344 and Q345](../problems/cograph-dq-width/) give a counterexample to [Conjecture 5.5](https://arxiv.org/pdf/2610.08599v1#page=11), a sharp additive correction and a formula for the determinant asked for in [Problem 14.6](https://arxiv.org/pdf/2611.06981v1#page=23). The repeated conjecture numbered 10.10 is counted only once. The question about the second eigenvalue is separate.
* [Q346](../problems/threshold-dq-spectrum/) gives a creation-word formula and an obstruction to radicals for [Problem 15.1](https://arxiv.org/pdf/2610.22838v1#page=20). The survey itself already records the two-word construction in Theorem 12.1. The note supplies a proof and a count.
* [Q347, Q348 and Q354](../problems/cograph-spectral-edges/) address the intervals in [14.2(i), 14.3 and 14.5](https://arxiv.org/pdf/2611.06981v1#page=22). The two copies of a branch in the first two arguments build on the survey's example on page 15. The restricted eccentricity bound has precedent in [Ashokan and Chithra](https://arxiv.org/pdf/2509.16657v1#page=12). We address both retention conventions and prove sharpness. Spectral determination is a separate part of those questions.
* [Q349](../problems/cotree-mates/) treats the almost-all part of 14.7 using [Wang and Huang's cotree approach](https://arxiv.org/pdf/2507.16730v1). A common reflection handles several matrices. A generating function counts interchangeable classes, allowing for automorphisms. The exponential estimate concerns large orders. The constants could be very small.
* [Q350](../problems/threshold-cubic/) treats [Conjecture 13.6](https://arxiv.org/pdf/2610.22838v1#page=17), including a correction to the sample triple. [Q351 and Q355](../problems/threshold-eccentricity/) separate determination within threshold graphs, deduced using [Lazzarin, Márquez and Tura](https://arxiv.org/pdf/1806.07358v1#page=11), from a negative result among cographs. These threshold eccentricity statements use the maximum convention in Theorem 13.5. Q355 also addresses [Wang and Huang, §4](https://arxiv.org/pdf/2507.16730v1#page=8).
* [Q352](../problems/cograph-distance-width/) gives a recursive equality criterion and witnesses at every width for 14.2(ii). [Q353](../problems/cograph-q-width/) concerns the multiplicity part of 14.4. Its companion bound for the distance signless Laplacian is kept in the same entry. Bounds throughout use the specific local-value exclusions given in each note.

We compared the cited arXiv versions with the downloaded papers and searched arXiv for work on cograph and threshold graph spectra, cospectrality, the named authors, and the relevant matrix intervals. For example, [the later antiregular switching paper](https://arxiv.org/abs/2612.42550) concerns switching dynamics. A search can miss related work. No priority, peer review or proof-assistant verification is asserted. The Python checks use standard-library integer and rational arithmetic. Finite tests illustrate the general proofs and can catch errors in examples.

### Source checks for the spectrum notes

| arXiv PDF | SHA-256 |
| --- | --- |
| [2610.08599v1](https://arxiv.org/pdf/2610.08599v1) | `f1e3f325b62afbda20f74d05dc97b930af6c2a36a52d710b0a19f369ca90de54` |
| [2611.06981v1](https://arxiv.org/pdf/2611.06981v1) | `2e98484aa3a75a74736df6c5715833dee4e3eba38f944851e1f096938be54009` |
| [2610.22838v1](https://arxiv.org/pdf/2610.22838v1) | `aa387e5c17aef1db2a47cb595b478dc73f777cf422592defd0e0323219439e47` |
| [2507.16730v1](https://arxiv.org/pdf/2507.16730v1) | `3f5e5cad6aaf1a15a4069739ea6c87868dbef2719c37eb850454d3d7c2acb1a0` |
| [2509.16657v1](https://arxiv.org/pdf/2509.16657v1) | `337804036bcdb57a20780996fc7ed889d6db9c1398f91e60de24abe21b91a63e` |
| [1806.07358v1](https://arxiv.org/pdf/1806.07358v1) | `18afc6c88ea93c7070b8994a56c42a3d9b07a7c77ba150d69a43620518f9f2b5` |

In the Math Problems checkout, replay this group with Python 3.10 or newer.

```sh
python3 -IB scripts/check_research.py cograph-dq-width threshold-dq-spectrum cograph-spectral-edges cotree-mates threshold-cubic threshold-eccentricity cograph-distance-width cograph-q-width
```

## Q338–Q343 · Discounted domination and box colorings

[Six indexed results](https://matthew-eucaristo.github.io/math-problems/?view=entries&q=Q338-Q343) come from **two source papers**. Several results treat one general problem. They have written arguments and executable checks. No formal verification, exhaustive priority search or peer review is implied.

* [Q338](../problems/jump-interval/) answers the second question in [Allagan, Gao and Pereyra, Section 7](https://arxiv.org/pdf/2612.43533v1#page=21). The proof relies on their Lemma 6.2 and adapts the forcing argument of Lemma 6.3. It adds a layer recurrence with overlapping forcing ranges and a uniform bound on the effect of one branch. Rational calculations check finite examples. The existence of a whole interval in the closure uses the written limit argument. The first question, about finite attainment of a volume ratio, remains separate.
* [Q339](../problems/box-52/), [Q340](../problems/fano-stack/), [Q341](../problems/thin-stacks/) and [Q343](../problems/first-layer-gap/) address [Alm and Miller, Problem 3](https://arxiv.org/pdf/2611.19635v1#page=14). The 52-layer certificate refutes the specific [Section 6 conjecture](https://arxiv.org/pdf/2611.19635v1#page=8), compared with the authors’ [50-layer example](https://github.com/algorithmachine/box-free-colorings/blob/main/README.txt). The 42-layer result uses a Fano plane. Thin grids reduce to six-symbol rectangle avoidance. The earlier grid construction of [Fenner et al., Theorem 3.6](https://arxiv.org/pdf/1005.3750v2#page=16) already gives some of these heights. The first failure is in lexicographic order. Its parity obstruction also illustrates Problem 5. We leave the classification of arbitrary bases open.
* [Q342](../problems/box-asymptotic/) treats [Problem 2](https://arxiv.org/pdf/2611.19635v1#page=13). The leading limit follows from [Cooper et al., Theorem 3.1](https://arxiv.org/pdf/0810.3019v1#page=4). The additional estimates concern the order of the saving and its coefficient along a subsequence. The exact coefficient and the minimum at side 11 are unresolved here.

Searches on arXiv used the authors, “discounted domination”, “monochromatic boxes”, “box-free”, “rectangle-free” and “grid coloring”, among related terms. These searches and the authors’ certificate list are limited checks against duplication. The four linked arXiv editions matched the unversioned downloads byte for byte on 29 December 2026. The two primary PDF SHA-256 values are below.

```text
d20f22784d54f6fadb59716678860883aa258b94917893216058987293fa91a3  2612.43533v1.pdf
3009ee3d1040575d49e8e4cde40deb0c2ba0022b68875fc8e93a5d5b317c314f  2611.19635v1.pdf
```

Run all six checks from the root with the standard library.

```sh
python3 -IB scripts/check_research.py jump-interval box-52 fano-stack thin-stacks box-asymptotic first-layer-gap
```

## Q323–Q337 · Five December preprints

The [15 questions](https://matthew-eucaristo.github.io/math-problems/?view=entries&q=Q323-Q337) have **14 proposed answers and one partial result** in ten notes. The question numbers here specify the claims. A question and its equivalent conjecture count once. Multiple applications of one construction are labelled. None of the ten notes claims Lean verification, peer review, priority or acceptance by an upstream project.

| Index | Primary source | Scope and dependencies |
|---|---|---|
| Q323–324 | [Kogiso, pp. 11 and 14](https://arxiv.org/pdf/2612.38378v1#page=11) | Minimum order and classification of paths, then a weighted boundary formula. For the rigidity of a monotone segment we credit [Kogiso's later Lemma 5.5](https://arxiv.org/pdf/2612.42672v1#page=10). The new argument uses extreme displacements across runs. The second result uses the random-cluster expansion on a graph of contacts. |
| Q325–330, Q334 and Q337 | [Kaygorodov, Khudoyberdiyev and Yusupov, pp. 29–37](https://arxiv.org/pdf/2612.38449v1#page=29) | Scalar multiples, strict products and quasi-multiplicative bases are distinct notions. Q329 answers Conjecture 9 alone. Q330 gives only the first embedding dimension. Q334 includes the least counterexample dimension. Q337 improves the universal upper bound, using a table independent of the law and allowing law-dependent scalars. The exact minimum is unknown here. |
| Q331 | [Gowda, p. 10](https://arxiv.org/pdf/2612.32806v1#page=10) | A model for A116986 using Whitney's broken-circuit theorem and Zaslavsky's region count. The packet ordering is artificial. The verification uses the paper's threshold counts for larger dimensions. |
| Q332–333 | [Tien, p. 18](https://arxiv.org/pdf/2612.35329v1#page=18) | A series with an explicit truncation error and a separate geometric bijection. The density uses the fixed-point denominator in [Yang, Section 5.2](https://arxiv.org/abs/1605.08739). The pairing requires a norm ball containing the indicated square. |
| Q335–336 | [Mojallal, pp. 16–17](https://arxiv.org/pdf/2612.08785v1#page=16) | One operation proves both connected extensions. Base values come from Theorem 5.2. The code checks the fort certificates independently. The examples do not decide Question 6.3. |

**Literature check.** Compared the source statements in the pinned PDFs against the index and reviewed relevant prior results in those papers. Searches of arXiv metadata included the titles, “multiplicative bases” with “degeneration”, “fractional zero forcing” with “connected”, “zero forcing” with “fort number”, “Farey” with “Yang” and “toric surfaces”, A116986, and “boundary determinants” with “convex”. The five source identifiers were absent from the previous catalog. These are candidates for further review. A title or abstract search can miss a differently phrased result, an unindexed article, an answer inside a paper, or a recent revision.

**Unresolved cases.** For the separate three-symbol conjecture after Question 6, checking selected two-dimensional laws against candidate tables cannot certify that a table accepts every law. No universality conclusion in dimension two is counted. For Question 2 the one-line extension proves the bound for Nq but gives no matching bound for Nqm.

**Reproduction.** Use Python 3.10+ with SymPy 1.14.0. For the site checks use Pandoc, Playwright and Chromium. The code checks finite instances and exact certificates. Each general argument must also be read.

```sh
python3 -IB scripts/check_research.py convex-run-paths weighted-asm-components basis-counts strict-magma multiplicative-loci threshold-blocks farey-density basis-cancellation connected-fort-gaps universal-table
python3 -IB scripts/build_guides.py
python3 -IB scripts/build_previews.py --papers-only
python3 -IB scripts/build_story.py
python3 -IB scripts/build_research.py
python3 -IB scripts/check_reader.py
python3 -IB scripts/check_guides.py
python3 -IB scripts/check_homepage.py
```

**Source fingerprints.** For each identifier the unversioned and v1 PDFs compared byte for byte at retrieval. SHA-256 digests of the downloaded PDFs follow.

```text
49ce85eee16efdb196140c6f7666d3244597810971970e3c1fe3f0fc8b411624  2612.38378v1
78972a98ba7c252655df400a1e2ddc8b825f36ac002094caee0a37a0da7b3712  2612.42672v1
84bc8e0a093f4470dcd0f8880127312ffa43e55aff8f50976c71c54839b17844  2612.38449v1
31afe60b83bc937dc870ae246abb8f224ea755df820c1bf64a38a5f254670ec8  2612.32806v1
9fd36487fc7eadac377c11be53c5d8cb5c59e7e2637846f3b0f7b29e93b3fc4c  2612.35329v1
81727ee1535822f4ea77a66eef6d67816387a56c5af1a5cf3b4eb6ce6e80a6ae  2612.08785v1
```

## Earlier review · 28 December 2026

## Q223–Q322 · Binary boards

**Scope.** [These 100 questions](https://matthew-eucaristo.github.io/math-problems/?view=entries&q=Q223-Q322) concern 100 distinct OEIS sequences by R. H. Hardin. Each first-twelve-term vector is different. There are 95 distinct lists of recurrence coefficients and one transfer matrix argument. The index now has 320 questions (205 answers including attributed work, 42 partial results and 73 open here) and 342 separate series evaluations.

**Source.** The 100 records match [OEIS revision 60567c3](https://github.com/oeis/oeisdata/tree/60567c3605c2f31af858d85360bd6401a7f0112d/seq) byte for byte. Each 2018 record labels its formula empirical. Searches for A297810, A301791, A302064 and A302214 on arXiv and a search by board restrictions did not establish priority. Related work on [Hardinian arrays](https://arxiv.org/abs/2309.00487) uses a different rule. We make no claim of a first proof, formal Lean verification or acceptance by OEIS or Left to Solve.

**Proof.** The [argument and certificates](https://github.com/Matthew-Eucaristo/math-problems/tree/5fae26c601335813ec35bda030ef2485d89c2a5f/problems/binary-neighbor-recurrences) prove each formula from its stated index onward, exhibit a failure one step earlier and exclude shorter eventual homogeneous linear recurrences with constant coefficients. In [Q263](https://matthew-eucaristo.github.io/math-problems/explore/q263.html) the order-two rule would predict 152 at length three, where only 148 boards are valid. In [Q272](https://matthew-eucaristo.github.io/math-problems/explore/q272.html) the 61-lag rule starts at length 63.

**Reproduction.** From the math-problems checkout, use Python 3.10+ and Node.js 18+. The final test requires Playwright and Chromium.

```sh
python3 -IB scripts/check_research.py binary-neighbor-recurrences
python3 -IB scripts/check_board_widgets.py
```

The two counting directions agreed. The checks covered 13,072 residuals in the proof windows, 2,770 published sequence terms, 597 example boards and 1,492,910 small boards across all cases. The browser test compared 10,000 slider values with direct matrix counts and exercised the board controls at each question. The [portable reader](https://matthew-eucaristo.github.io/math-problems/research.html#binary-neighbor-recurrences) includes the sources, checks and results.

## Earlier review · 27 December 2026

## Q81 and Q82 · Roman reinforcement

**Two questions from one paper.** One proposed answer and one partial result. The 220 questions now comprise 105 answers (including attributed results), 42 partial results and 73 open entries. The separate 342 series evaluations still use the same shared theorem.

**Source and scope.** Leonard M. Paleta, [Section 7, Problems 2 and 4](https://arxiv.org/pdf/2612.33352v1#page=16). The current PDF matched the stored v1 SHA-256 digest `2574a3f35cd09328e6350b45db180cceb5f66e7cdd4c14818042cec63c712fa4`. The new work uses unrestricted simple graphs and unit-cost missing edges for the reinforcement numbers. It is distinct from the archive's price threshold, zero-spread test and prescribed-decrease increments.

**[Q81, prescribed maximum degree](https://matthew-eucaristo.github.io/math-problems/explore/q81.html).** The exact maximum and extremizer test cover $d+3\le n\le 2d+3$. The upper bound $n-5$ outside this range leaves the exact optimum unresolved. Python tested 296 trees, including every deletion of one edge from the proposed large repair. The Python and C++ enumerations independently found 62 connected classes at order seven and maximum degree three. Exactly 29 are extremal, including three with Roman domination number five.

**[Q82, spectral bounds](https://matthew-eucaristo.github.io/math-problems/explore/q82.html).** Counting pairs of visits and averaging completions of a good initial pair give bounds in opposite directions. The equality cases for the unrounded inequalities are proved for connected noncomplete strongly regular graphs. The endpoints for three centers on the common rook and Shrikhande spectrum both occur. This does not assert the best possible interval for each spectrum. The replay checks 240 sizes on 24 examples, two cubes and a separate direct enumeration of Petersen labelings.

**Literature check, 27 December 2026.** arXiv searches included "Roman reinforcement", "reinforcement spread", "upper Roman reinforcement", "closed neighborhoods" with "strongly regular", "partial domination" with "spectral", and "Roman domination" with "eigenvalues". The direct phrase search found Paleta's paper. Related hits included [minimum Roman dominating distance energy](https://arxiv.org/abs/2203.16805) and [k-Roman domination on cylindrical grids](https://arxiv.org/abs/2603.02831). These checks do not establish priority, especially for the spectral techniques or the classical graph examples.

**Replay.** Run `python3 -IB scripts/check_research.py roman-spread roman-spectral` with Lean 4.37.1 available. Six auxiliary statements concern counting, numerical constraints and equality. The graph and spectral arguments are written. The [spread note](https://matthew-eucaristo.github.io/math-problems/research.html#roman-spread) gives a separate C++20 command. These are personal research notes and have no associated Left to Solve submission.

## Q178 · Which profiles can share a final increasing block?

**One expanded partial result.** The [new argument and explorer](https://matthew-eucaristo.github.io/math-problems/research.html#profile-blocks) settle the previous boundary at 750,168,042,779. They give an uninterrupted decision rule through 11,190,218,702,500. Through 100,000,000,000,000 only one profile at each of 11,190,218,702,501 and 11,376,897,279,593 remains undecided here. Weighted inequalities rule out one construction there. The existence of other permutations for these profiles remains open here. The earlier summaries below describe earlier scopes. There are still 220 questions and 342 evaluations of one theorem.

The [original question](https://arxiv.org/pdf/2612.05879v1#page=33) asks for universality over all upward-closed subsets. The latest PDF fetched matches the v1 digest in the earlier audit. ArXiv searches included the title, identifier, increasing-root profiles, equitable partitions, equitable coloring of permutation graphs and divisors. No other resolution was located. The Left to Solve identifier lookup returned 404. Upstream PR searches for the identifier, author names and increasing-root profiles found no corresponding contribution. The same three unrelated rejected PRs remain open with unchanged head identifiers. No new upstream work was taken. The searches establish no priority.

**Checks.** Two implementations enumerate the 105,023 lengths needing the finite argument. C++ verifies 12,644,802 Python cut certificates, 40 explicit block lists and the two weighted inequalities. The cut stream has SHA-256 `580945103be814874a58162a6b29991d6fd7b8483cbb14ce96bbde2758808296` with LF endings. The small inversion-graph test covers 9,060 decisions. Run `python3 -I -B scripts/check_research.py profile-blocks profile-powers profile-cuts profile-sums` with Lean 4.37.1, then the separate [survey and C++ replay](https://matthew-eucaristo.github.io/math-problems/research.html#profile-blocks-files). Lean checks eight supporting statements in this addition. Selecting branches at a single capacity in the recurrence of Theorem 3.10 (pp. 22–23) reduces one exclusion to blocks for permutations avoiding 132 or 213. Both patterns are therefore necessary for either remaining witness. The check covers 37,748 exclusions on 23,234 permutations at five small lengths. The combinatorial proof and finite coverage rely on written arguments and executable checks outside Lean. Run `python3 scripts/check_padding_widget.py` with Playwright and Chromium to check the explorer.

## Q178 · Two remaining shapes and the finite boundary

**One expanded partial result.** The [new note](https://matthew-eucaristo.github.io/math-problems/research.html#profile-powers) shows that, absent additive obstructions, all lengths work except possibly the two forms `p³q²r` and `p⁴q²r` with increasing primes. This includes the general case of one repeated prime and that of two squared primes. The insertion uses the union of the requested rectangles. Extending skipped steps of a chain justifies dropping requests for shorter classes in an exclusion test. This develops the earlier two-sided cut experiment. The Proof Index still contains 220 questions and 342 evaluations of one shared theorem.

The [original question](https://arxiv.org/pdf/2612.05879v1#page=33) concerns all upward-closed subsets, allowing a different permutation for each profile. The unversioned PDF fetched again matches the v1 SHA-256 in the table. Searches on arXiv for the title, identifier, increasing-root profiles, divisors, equitable coloring of permutation graphs and related phrases found no separate resolution. The Left to Solve identifier lookup gave 404. Searches of upstream PRs by arXiv identifier, author names and increasing-root profiles found no match. The open rejection list still has the same three unrelated PRs with matching commit identifiers. No upstream work was taken. The searches are limited and establish no priority.

**Scope.** The reduction plus finite tests decide universality through 750,168,042,778. Two separate enumerations yield 4,875 residual lengths with exponent 3 and 25 with exponent 4. Python proposes 589,875 cuts. C++ independently checks the candidate list and the cuts. The generated text has SHA-256 `26cf6e03f75ce88fdb1bb811cc84b2847b059a02a9ef4292c4883a12d796291a` with LF line endings. At the next length, the tests fail for one specified profile and excluded count. This is a limitation of these certificates. The proof gives no negative answer there.

**Replay.** Run `python3 -I -B scripts/check_research.py profile-powers profile-cuts profile-sums` with Lean 4.37.1 and follow the separate [C++ and permutation checks](https://matthew-eucaristo.github.io/math-problems/research.html#profile-powers). Lean checks five arithmetic implications in the new note. The construction, classification and finite search use written arguments and executable checks outside Lean. The explicit tests cover 749 words, 218 omission checks and an inversion-graph search with 1,120 decisions on 158 profiles. The samples may overlap. Run `python3 scripts/check_padding_widget.py` with Playwright and Chromium to verify the interactive tests.

## Q178 · Two prime factors, squarefree lengths and a finite classification

**Expanded partial answer to one existing question.** The [new construction](https://matthew-eucaristo.github.io/math-problems/research.html#profile-cuts) realizes every upward-closed divisor profile at any length with at most two distinct prime factors. For squarefree lengths with three primes it gives a test for the missing profile. With four or more distinct primes, the addition theorem rules out universality. At arbitrary lengths the construction also realizes the eligible nonnegative sums of any two prescribed counts exactly. The remaining classification concerns odd lengths with three primes and repeated factors. These are results for one question. The index remains at 220 questions and 342 evaluations of a shared theorem.

The unversioned PDF of [Bouvel, Fertin and Vialette](https://arxiv.org/pdf/2612.05879v1#page=33) again has the v1 digest in the source table. Their [refinement lemma](https://arxiv.org/pdf/2612.05879v1#page=31) gives necessity of upward closure. We use the [earlier addition argument](https://matthew-eucaristo.github.io/math-problems/research.html#profile-sums). Inserting positions into the value order permits overlapping requests from different partitions. This supersedes the spacing hypothesis in the earlier experimental draft. Searches on arXiv by the title, root profiles, divisors with increasing roots, and equitable coloring of permutation graphs identified the source and no separate resolution. The Left to Solve identifier lookup returned 404. Upstream PR searches by identifier, authors and root profiles found no match. Three unrelated rejected submissions remain open on unchanged revisions. No upstream work was taken. These checks do not establish priority.

**Finite computation.** Python and C++17 agreed on all 1,000,000 classifications, including 303,435 boundary checks. The bit stream has SHA-256 `f158b52187c015f01f9bc8d5ae2cddec834530f8a8abfb01e05bd66d56a5c340`, including the final newline. The programs independently implement the same mathematical criterion. An inversion-graph search tested 1,568 decisions directly on 276 permutations. No inference from the finite range to all lengths is intended.

**Separate additive test.** Scaling an excluded divisor to a divisor just below the full powers reduces the test for additive obstructions to subsets of the prime factors. At length 138,707,503 the counts 1331, 529 and 197 force 2783, even though pairs alone cannot exclude any profile by addition. The two enumerations in `python3 -I -B problems/profile-cuts/addition.py` agree on minimality within the proved bounds. A direct check agrees with the scaling criterion through 2,500. This does not classify every length up to the example, and avoiding these obstructions has no general sufficiency proof here.

For Lean 4.37.1 and Python run `python3 -I -B scripts/check_research.py profile-cuts profile-sums`. Lean checks six arithmetic lemmas and the numerical example with three counts in the new note. The general construction and number-theoretic arguments are written proofs. Follow the [replay instructions](https://matthew-eucaristo.github.io/math-problems/research.html#profile-cuts) for the independent C++ survey and direct search. With Chromium and Playwright, `python3 scripts/check_padding_widget.py` tests the length explorer and the earlier 91 matching tables.

## Q178 · A forbidden upward-closed profile

**One expanded partial result.** The [question on page 33](https://arxiv.org/pdf/2612.05879v1#page=33) concerns all lengths. The [matching argument](https://matthew-eucaristo.github.io/math-problems/research.html#profile-sums) shows that every eligible divisor that is a sum of feasible counts must itself be feasible. This classifies profiles containing 2 and rules out one profile at every length twice a product of two distinct odd primes. The note constructs the other 17 profiles at each such length. The [earlier construction](https://matthew-eucaristo.github.io/math-problems/research.html#prime-strip-profiles) establishes the remaining positive cases below 30, so the first failure is at 30. Counts of questions and statuses are unchanged.

[Section 5](https://arxiv.org/pdf/2612.05879v1#page=31) proves refinement by multiples and gives an exhaustive search at length 12. We use the same source version as below. Searches for increasing-root profiles, permutation root profiles, equitable coloring with Hall's theorem or semigroups, and the exact paper title did not identify a separate resolution on arXiv. This limited search does not establish priority. The upstream PR and catalog checks below apply to the same paper.

Use `python3 -I -B scripts/check_research.py profile-sums prime-strip-profiles` for the local lemmas and constructors. The new Lean file checks four arithmetic implications. The incidence construction, Hall's theorem and classification are justified in the text. The Python search makes 204 decisions at lengths 30 and 42 and checks closure for all 46,232 permutations of lengths two through eight. Independently run `python3 -I -B problems/profile-sums/independent.py` for 306 decisions at lengths 30, 42 and 70 by inversion neighborhoods, plus Hall checks for all 91 possible two-by-three tables. The interactive display checks the same tables via `python3 scripts/check_padding_widget.py`.

## Q180, Q222 and Q182 · Increasing roots under pattern avoidance

**Two proposed answers, one expanded partial result.** The index now has 220 questions (104 answers including earlier work with attribution, 41 partial results and 75 open here). Separately, 342 entries evaluate series by one theorem. Q222 groups both quantifiers and both inverse classes. It is the sole additional question. Q180 and Q182 were already indexed.

- [Q180, page 32](https://arxiv.org/pdf/2612.05879v1#page=32) asks for fixed-parameter tractability in the largest prime factor of the length. The [proposed reduction](https://matthew-eucaristo.github.io/math-problems/research.html#quantified-roots) uses a bounded base and variable exponent. W[1]-hardness gives a negative answer conditional on FPT differing from W[1].
- [Q222, page 35](https://arxiv.org/pdf/2612.05879v1#page=35) asks how avoidance of 312 or 231 affects quantified recognition. The same padding gives NP-completeness for each quantifier on each class at prime squares. The prescribed hardness input is [Theorem 3.8](https://arxiv.org/pdf/2612.05879v1#page=22). [Theorem 4.2](https://arxiv.org/pdf/2612.05879v1#page=28) already treats unrestricted prime squares and [Lemma 5.1](https://arxiv.org/pdf/2612.05879v1#page=31) gives refinement. The low decreasing block followed by separate high blocks is what preserves avoidance.
- [Q182, page 36](https://arxiv.org/pdf/2612.05879v1#page=36) concerns unlabeled multiplicities. The [new note](https://matthew-eucaristo.github.io/math-problems/research.html#chain-counts) extends the recursive decomposition on [page 23](https://arxiv.org/pdf/2612.05879v1#page=23) to counts by weighting every chain by its slot assignments. It also gives an algorithm for each fixed number of chains. The general classification remains open here, including the matching case for 123-avoiding inputs. The earlier two-class result remains accessible from the note.

**Source review.** The unversioned paper again matched the v1 digest below. Searches of arXiv combined equitable increasing decompositions, increasing roots, permutation graphs, universal and existential roots, equitable coloring, cographs, trivially perfect graphs, counting and bipartite permutation graphs. Related search hits included arXiv 1810.13036 on equitable coloring and 1707.04058 on chromatic symmetric functions. No separate resolution was identified by these searches. This is a limited check and gives no priority guarantee. A Left to Solve identifier lookup and upstream PR searches by paper ID and root terminology found no matching target or PR. The three existing rejected submissions concern other statements already proved upstream. No new work was taken on that platform.

**Replay.** Use `python3 -I -B scripts/check_research.py quantified-roots chain-counts` with Lean 4.37.1. Seven Lean declarations cover capacity, recovery, a local order exclusion, the length identity and the slot calculations. The reductions and combinatorial correspondences are written arguments. The padding test compares 4,769 counts in both orientations and evaluates 586 divisor profiles. Separately run `python3 -I -B problems/quantified-roots/independent.py` for 1,536 checks by inversion-graph coloring. Across 3,855 permutations in the two counting classes through length eight, three methods agree on 13,657 cases. Two methods agree on a further 2,068 cases outside these classes through length six. Run `python3 scripts/check_padding_widget.py` with Playwright and Chromium to check both interactive examples.

## Q221 · Arbitrarily many mixed classes in 321-avoiding permutations

**One proposed answer.** [Bouvel, Fertin and Vialette, after Example 3.16 on p. 27](https://arxiv.org/pdf/2612.05879v1#page=27) ask whether $\mu(m)$ is bounded when both the equitable partition and the bipartition may be chosen. The [construction and interactive array](https://matthew-eucaristo.github.io/math-problems/research.html#mixed-staircase) give $\mu(m)\ge k$ for all $k\ge3$ and all $m\ge M_k$ with $M_k\le(k+3)^k$. In particular $\mu(m)$ tends to infinity. This is a distinct question from [recognition on p. 35](https://arxiv.org/pdf/2612.05879v1#page=35). Q181 remains open here. The index contains 219 questions (102 answers including earlier work, 41 partial, 76 open) and 342 evaluations of one theorem.

The PDF at the unversioned arXiv address matches the v1 digest in the table below. [Lemma 3.12](https://arxiv.org/pdf/2612.05879v1#page=24) gives the earlier upper bound and Example 3.16 forces three classes at length five. The new argument uses a connected inversion graph to control every choice of sides and a descending block size construction to control every equal partition. Searches on arXiv for equitable increasing partitions, mixed subsequences, equitable coloring of permutation graphs, 321-avoidance with equitable coloring, and increasing shuffle roots located the source and no separate resolution. A direct identifier lookup on Left to Solve and upstream PR searches by arXiv number and the title phrase “equitable increasing” found no matching submission. These searches cannot establish priority. The three existing rejections under the account still refer to unrelated special cases. No new upstream task was claimed.

For the local replay use `python3 -I -B scripts/check_research.py mixed-staircase` with Lean 4.37.1. Lean checks the counting and induction steps given partition facts. The translation to permutations, connectivity and final consequences are written arguments. Python checks 46 constructions, expands six permutations and checks all pair comparisons on four of them. Independently run `uv run --no-project --with z3-solver==5.5.0.0 python -I -B problems/mixed-staircase/independent.py`. The solver allowed each block to split, found a partition and excluded any second one up to relabeling for eight sizes. Scanning the order of first use of colors on the pivots removes color permutations even when pivots share colors. The solver tests examples only. With Playwright and Chromium, run `python3 scripts/check_staircase_widget.py` to compare every highlighted conflict to the two orders.

**Q173 follow-up.** The journal host, EMIS mirror and bibliographic gateways were inaccessible here (HTTP 403). The defining condition in the cited Melançon–Reutenauer paper remains unverified. The earlier coincidence example stays partial.

## Q25 · Exact count at height nine and recurrences in height

**One question with further partial results.** The [proof and replay](https://matthew-eucaristo.github.io/math-problems/research.html#cylinder-weights) propose $\lceil7m/3\rceil$ stacks at height nine with one extra stack for $m=3,6,15$. The [source question](https://arxiv.org/pdf/2612.32412v3#page=129) asks for odd heights from seven onwards and a hand proof at height five. Our count now covers heights seven and nine at all circumferences $m\ge2$, plus all heights for each circumference from two through eight. The general question remains partial. The index still contains 218 questions (101 answers including earlier results, 41 partial, 76 open here) and 342 evaluations.

The current PDF matches the reviewed v3. [Proposition 7.15](https://arxiv.org/pdf/2612.32412v3#page=114) provides the starting point. Searches combining total acquisition with triangular lattices, stacks or cylinders found the source and no separate solution to this item. A search of upstream PRs by arXiv number and a direct identifier check on Left to Solve found no matching target. These checks do not establish novelty. No formal submission is implied.

At height nine the six blocks contain 93 stacks and 609 transfers. Lean checks their trees, assembly arithmetic and abstract cost implications. The geometry and large finite computations are outside Lean. In each scan the graph has 172,268,488 states and 445,608,447 edges. The two footprint generators agree on 1,006 shapes. Both directions find zero returning cuts at the three exceptional lengths and positive counts at 9 and 12. They use different costs and return tests with shared C++ code for the graph. The separate recurrence scan uses every entry of the cost vector at a row cut. Its values agree with the formulas for heights 3, 5, 7 and 9 on the overlapping circumferences.

The hand argument supplies a constant $h/4+1/(4(h-2))$ at every odd height $h\ge5$. The stronger optimal cell-weight bounds through height 101 have matching integer certificates. They establish limits of one method. They do not determine the stack minimum in general.

Run `python3 -I -B scripts/check_research.py cylinder-weights` from the repository root. In the note directory run `python3 -I -B crosscheck.py` and separately `python3 -I -B nine.py`, `python3 -I -B nine.py --reverse` and `python3 -I -B rings.py` for the larger checks. The note gives memory guidance. The replay test `python3 scripts/check_cylinder_widget.py` visits 5,089 states at height nine and 3,948 at height seven per viewport width, covering every circumference from 2 through 25. The checks for this update focus on Q25 and the site. Earlier results retain their individual verification scopes.

## Q25 · Exact count at height seven

**One part of one question.** The [new note and cylinder replay](https://matthew-eucaristo.github.io/math-problems/research.html#cylinder-weights) propose $a_t(\mathrm{Cyl}(m,7))=\lceil13m/7\rceil$ for every $m\ge2$. This goes beyond the $31m/17$ row-weight bound in the earlier note. The unresolved parts of [Hocquard, Section 9, item 12](https://arxiv.org/pdf/2612.32412v3#page=129) include higher odd heights and a hand proof at height five. The status stays partial. There are 218 questions (101 answers with earlier work included, 41 partial and 76 open here), plus 342 evaluations of a shared theorem.

The PDF currently served at arXiv matches v3 and the digest in the source table below. [Proposition 7.15](https://arxiv.org/pdf/2612.32412v3#page=114) treats heights three and five and gives a strict asymptotic improvement over volume for odd heights. The [source deposit](https://arxiv.org/abs/2612.32412v3) includes `anc/tori/tri_cyl.py` for individual boards and `anc/tori/triangular_cylinders/height5.py` for the height-five potential. The present test adapts the column method to height seven using staggered slices. Searches for “total acquisition” with “triangular”, “lattices” or “stacks” found the source paper. Neither the direct Left to Solve identifier nor a search of upstream PRs for the arXiv number returned a match. These checks do not establish priority.

The four blocks contain 38 stacks and 242 transfers in total. Their seams match. The formal checks cover the blocks, the assembly arithmetic for arbitrary circumferences, the abstract potential inequality on closed walks and the older cell-weight certificates. The lift to the strip and the exhaustive lower bound rely on written arguments and code. A C++ check verifies integer inequalities on 8,752,240 edges. The second computation generates footprints by branches and reverses the row order. The 28-column and 21-column minimum costs differ by 13 at every one of 212,130 starting states. These are two checks of the same lower bound.

Run `python3 -I -B scripts/check_research.py cylinder-weights` with Lean 4.37.1 and g++ supporting C++20, then `python3 -I -B problems/cylinder-weights/crosscheck.py` for the independent computation. The direct replay includes circumferences 2 through 100. With Playwright and Chromium, run `python3 scripts/check_cylinder_widget.py` for the two viewport widths.

**Separate Q18 experiment.** An exploratory extension of the twelve-row corner test on $T_{26}$ left 135,850 compatible ordered trace pairs for width seven after the width-six pass left 60,494. These are local tests only. The width-eight counterexample below still prevents simply widening the band. The count for 26 rows remains unresolved here. Run `python3 -I -B scripts/crosschecks/triangle26.py` to repeat the local test.

## Q18 · Matching the three sides

**Three more sizes of one partial question.** [Hocquard, Section 9, item 5](https://arxiv.org/pdf/2612.32412v3#page=128) asks for the exact stack counts on unresolved small triangles. The [extended note and side selector](https://matthew-eucaristo.github.io/math-problems/research.html#triangular-stacks) propose $a_t(T_{23})=73$, $a_t(T_{24})=79$ and $a_t(T_{29})=113$. Together with the 17- and 22-row boards, this covers five of the first nine sizes. Q18 stays partial. The reader still has 560 entries across 218 questions and 342 series evaluations, with 101 answers including earlier work, 41 partial results and 76 open here.

On 23 and 24 rows at the smaller candidates all twelve units of loss are forced into the three corners. From 70,372 profiles of an eleven-row corner, the side tests on $T_{23}$ leave 7,327, then 984, then none as the width increases from three to five. For $T_{24}$ the counts are 10,967, 1,205, 653 and zero through width six. Checking the sides independently would miss the requirement that each corner must work with both its neighbors. At every pass the three profiles of a real partition must give a closed walk of length three.

For $T_{29}$ there is one additional loss unit. At least one of the three sides must join two fourteen-row corners of loss four without any further positive footprint. Testing that side leaves 1,252, 1,876, 1,008 and zero trace pairs at widths four through seven. The views distinguish more cells as they widen, so comparing these counts requires allowing a trace to split. C++ scans fourteen rows from the start. Python extends the eleven-row profiles in reverse order within each additional row.

The v3 PDF digest matches the previous Q18 audit below. The author's [source deposit](https://arxiv.org/abs/2612.32412v3) supplies the upper partitions. The raw file `T_29_113.json` has SHA-256 `5272def8cbb5d19f9d921bf409b7d5a4ffd354fafc788a4c252ebf54fe9854af`. The raw files `T_23_73.json` and `T_24_79.json` have SHA-256 `35d28d671b5a8e4b576c16b1fee128d9cf4d984300eebc05b628df4251e8a18b` and `316fa587fca170c9676ba6614a63ed8c3c3f47993667dd7f6c46ad7cacbe34f1`. Searches on arXiv for “total acquisition” with “triangular” or “lattices” returned the source paper. The direct Left to Solve identifier and a PR search by arXiv number gave no matching target. These checks do not establish priority.

Use `python3 -I -B scripts/check_research.py triangular-stacks` with Lean 4.37.1 and g++ supporting C++20. Lean checks the five covers, four budget and side lemmas, and preservation of feasible triples. The written geometric argument and the two exhaustive programs support the exclusions. Run `python3 -I -B problems/triangular-stacks/crosscheck.py` for the independent Python computation. With Chromium and Playwright, `python3 scripts/check_stack_widget.py` checks 2,350 frames including the five initial boards and 35 region diagrams per screen width.

**Exploratory work on 26 rows.** With twelve rows at each corner, the width-six test still admits local extensions. This alone cannot decide whether 91 stacks are possible. A wider band needs another check. A footprint of loss one can reach all three width-eight bands, so the width-seven separation argument cannot simply be reused.

For example, in the note’s coordinate system let $O=(8,8,8)$, $X=(9,8,8)$, $Y=(8,9,8)$ and $Z=(8,8,9)$. Send $(9,7,8)$ to $X$, then $(8,9,7)$ and $(7,9,8)$ to $Y$. Send $Z$, $X$ and $Y$ in order to $O$. Their sizes are 1, 2 and 3 and the receiving stack starts those moves at 1, 2 and 4. Precisely $X,Y,Z$ are upward cells. The three added leaves each meet a different width-eight band. This is a local obstruction to a proof step, with no implication that 91 stacks suffice. The remaining first targets are 21, 26, 27 and 28 rows.

## Q18 · Two triangular boards

**One question moves from open to partial.** [Hocquard, Section 9, item 5](https://arxiv.org/pdf/2612.32412v3#page=128) lists nine first targets. The [note and replay](https://matthew-eucaristo.github.io/math-problems/research.html#triangular-stacks) propose $a_t(T_{17})=42$ and $a_t(T_{22})=67$. Both lower candidates have the same loss budget of 11. Seven-row profiles and a side constraint exclude 41 on the first board. On the second, a positive footprint shared by two tips forces a local test which excludes 66. The other sizes stay open here.

The upper partitions come from [Proposition 5.30 and the ancillary data](https://arxiv.org/abs/2612.32412v3). The author's capacity and corner estimates are prior work. The 24 December v3 PDF has SHA-256 `50222021e28bfb5cf129858b1fa4f77a9133236cad8900bc54262e1b249af787`. The source archive has SHA-256 `dda85fbedbfe16ae99aac5d113e91a34ec005ce76638f59ea2b3d8efbd627438`. The raw ancillary partitions `T_17_42.json` and `T_22_67.json` have SHA-256 `a92355297a204a67c05f288c2f72b303e4813a2923f49072ce159539d6e1b4be` and `0114fa6c4cf5317b0374a0aa30b4c8ccf56578b38c1b48553e1d33257a373869`. Targeted arXiv searches combined “total acquisition” with “triangular” and “lattices”. Each returned the source paper alone. Neither the direct identifier at Left to Solve nor the PR search by arXiv number supplied a matching submission target. These checks cannot establish priority.

Run `python3 -I -B scripts/check_research.py triangular-stacks` with Lean 4.37.1 and g++ supporting C++20. Lean checks both assembly forests and two budget lemmas. The written reductions and exhaustive exclusions use separate code. C++ tests 880 and 36,708 final triples for $T_{17}$ and 1,216 shared-footprint cases for $T_{22}$. From the directory containing the note, run `python3 -I -B crosscheck.py` for the separate Python enumeration. Use `python3 scripts/check_stack_widget.py` with Chromium and Playwright for all 666 frames including both initial states at each width.

The three-tip argument alone reaches only 12 units on $T_{23}$ and $T_{24}$, exactly the affordable loss there. The side tests on pairs of eleven-row profiles still admit candidates after four band rows. A next step is to require compatibility of all three pairs before searching the interior. No conclusion for either size follows from those partial scans.

The reader now contains 110 notes and 560 entries. Of the 218 questions, 101 have answers including earlier solutions with attribution, 41 have partial results and 76 remain open here. The 342 series evaluations share a theorem.

## Q219 · A rational test and fixed even digits

**One partial result updated.** [Skarka and Turek, Section 5, third question, p. 20](https://arxiv.org/pdf/2612.39172v1#page=20) asks about fixed digits $r>1$ on one parity. The [new note and example selector](https://matthew-eucaristo.github.io/math-problems/research.html#fixed-parity) give a proposed decision procedure for any rational target, either operation, either parity on each expansion and signed integer parts. A positive answer comes with eventually periodic witnesses. This extends the earlier mixed obstructions without counting the question again.

All three parity choices have excluded sums. When the even digits of both factors are fixed at $r\ge3$, some positive rational product is impossible. At $r=2$ every positive reduced rational with numerator not divisible by eight has an explicit construction. For example, $2/11$ works at 2 and fails at 3. The dense family and finite tests do not establish universality for the fixed digit 2. A sequence of first free digits tending to infinity can leave a rational endpoint.

The source PDF matches the earlier hash under Q013. For the classical LR coding and Raney transducers see [Dong, Dupont, O'Dorney and Waitkus, Section 4](https://arxiv.org/pdf/2409.15480v1#page=8), SHA-256 `e72f7279a90786400225593f934c2d1a18d263ea59207a7272f8fbb3eb1c30be`. Targeted arXiv searches covered fixed partial quotients, alternation, transducers, Raney and automata. The method has classical precedents. These checks establish no priority. Searches for the source identifier returned no corresponding Left to Solve PR or matching target at the direct identifier.

Run `python3 -I -B scripts/check_research.py fixed-parity parity-bounds mixed-continued-fractions` with Lean 4.37.1. Four Lean declarations in the new note cover the matrix bounds and determinant identities. The finite product obstruction uses an arithmetic scan through 65,536 and independent rational interval exclusions for the 17 exceptional rows, with 1,274 interval nodes. The program also checks 588 explicit constructions by exact quadratic arithmetic. All 143 reduced positive targets of height at most 15 succeed for two even restrictions at 2 in a separate experiment. Run `python3 scripts/check_fixed_widget.py` with Playwright and Chromium to compare the displayed words and decisions for 360 saved inputs. The general graph argument and mathematical applications remain written proofs for review.

The totals stay at 218 questions with 101 answers including attributed prior work, 40 partial results and 77 open here, plus 342 evaluations by one series theorem. The reader now contains 109 notes.

## Q220 · Sharp bounds for universal sums

**One proposed answer.** [Skarka and Turek, Section 5, last question, p. 20](https://arxiv.org/pdf/2612.39172v1#page=20) asks about upper and lower bounds on alternate digits. [The note and interactive cover](https://matthew-eucaristo.github.io/math-problems/research.html#parity-bounds) treat universality for two infinite expansions with the same one-sided bound. The largest lower bounds allowing every sum are 1 for odd with odd, 3 for mixed and 5 for even with even. Requiring every even digit to be at least 6 excludes $7/10$. The least sufficient upper bounds are 2, 2 and 1. Every nonzero product occurs if signed integer parts are allowed. For lower bounds a positive target admits positive factors. The note does not classify all individual targets when universality fails.

The proof uses a greedy sum rule and extends the difference argument in the preceding research round. It also uses the proposed Q218 product proof for sign changes at upper bound 1. The original question, paper version, Tang paper and PDF hashes match the materials listed under Q013 below. Additional arXiv searches for lower bounds, products, partial quotients and the authors of the earlier even results were inconclusive on priority. No matching Left to Solve target or PR was found by the arXiv identifier. No external submission or priority claim is implied.

**Replay.** Run `python3 -I -B scripts/check_research.py parity-bounds mixed-continued-fractions` with Lean 4.37.1. The four declarations for Q220 verify rational interval comparisons, their coverage implication for rational test points and the inequalities for one recurring step. The independent Python calculation reconstructs the endpoints from the prefix digits. It covers both ends of the 32-row chain, all six mixed intervals and 720 finite rational product examples. Infinite limits, signs and the application to real numbers remain written arguments for review. Use `python3 scripts/check_parity_widget.py` with Playwright and Chromium to compare all 32 rows on two screen widths.

There are now 218 questions with 101 answers including earlier work with attribution, 40 partial results and 77 open here. Adding 342 substitutions into a single theorem gives 560 entries. The offline reader has 108 notes. Later sections preserve their own historical totals.

## Alternating continued fractions · Q013, Q218 and Q219

**Two proposed answers by one method.** The first two questions concern infinite simple continued fractions, with the odd partial quotients fixed at 1 in one expansion and the even ones fixed at 1 in the other. The integer part is indexed zero and is separate from both restrictions.

* [Q013, Remark 1, p. 6](https://arxiv.org/pdf/2612.39172v1#page=6) asks for equation (11) away from the excluded fractional part. The [proposed proof](https://matthew-eucaristo.github.io/math-problems/research.html#mixed-continued-fractions) gets precisely the stated set. The first question on p. 19 repeats this problem. We count it once.
* [Q218, p. 19](https://arxiv.org/pdf/2612.39172v1#page=19) asks for a mixed product. The second factor can have integer part zero. The proposed construction gives infinitely many representations for each positive target.
* **Partial result.** [Q219, p. 20](https://arxiv.org/pdf/2612.39172v1#page=20) asks more generally about fixed digits $r>1$. For the mixed case with two infinite expansions, every integer is excluded as a sum, and $1/r$ is excluded as a product. The argument checks negative factors too. No classification of all attainable targets or all choices of parity is claimed.

The two main proofs share a refinement argument. A split on just one side preserves overlap and strict inequalities between the next gap and the opposite length. Maintaining those inequalities alone could leave a finite expansion. Section 4 deals with coincident left endpoints. Section 5 uses a skipped right interval on the other side to force progress when only one expansion stalls. In the reader, compare the periodic example at $1/4$ with the shared endpoint at $1/2$.

**Source checks.** The [authors' discussion on p. 2](https://arxiv.org/pdf/2612.39172v1#page=2) describes earlier same-parity results. [Tang, Theorems 1.1–1.2, pp. 2–3](https://arxiv.org/pdf/2507.15552v1#page=2) fixes odd partial quotients in both expansions. The versioned source PDFs matched the copies read here. SHA-256 in that order is `e5e0ba842c7870d9900ea76ad8c7b3a89c63833b10c1e408e80ad57ccacd79ba` and `b60aff73ed06fc19b78b23d4292b0c7e2e4feb7c60fff46f83bdae7e5561bc43`. Searches on arXiv for odd-order and even-order partial quotients, the authors, Cantor sets and gap lemmas are limited. No priority or upstream acceptance is asserted.

**Replay.** Run `python3 -I -B scripts/check_research.py mixed-continued-fractions` with Lean 4.37.1. Three Lean lemmas cover the local move given its inequalities and the contact denominator comparison. The formulas for the intervals, the infinite descent and the two obstructions are written proofs for review. The independent matrix calculation checks 936 nodes. Exact quadratic arithmetic checks 11,072 compatible moves at 346 shifts including two near the excluded endpoints, and 583 sample scale ratios. The examples include a polynomial identity for $1/4$ and 1,600 finite checks of the exceptional negative-factor identities. With Playwright and Chromium, `python3 scripts/check_mixed_widget.py` checks both traces and their displayed lengths at two screen widths.

This brings the archive to 217 questions with 100 answers including earlier work with attribution, 40 partial results and 77 open here. There are also 342 substitutions into one series theorem. The counts below are historical snapshots.

## Q124 · From two copies to arbitrarily many

**Partial result.** [Fath-Tabar and Alikhani, Question 3, pp. 18–19](https://arxiv.org/pdf/2612.31388v1#page=18) ask for an exact formula with arbitrary nonempty fibers. The [new argument](https://matthew-eucaristo.github.io/math-problems/research.html#four-pair-path) gives the formula for independent fibers of every size over any base of treedepth four containing an eight-vertex path. One of two triples of spaces of color parities must form a direct sum. This gives a lower bound of $3m+1$, matching [Theorem 4.11](https://arxiv.org/pdf/2612.31388v1#page=7) in this family. A path on eight vertices has no depth-preserving subgraph in the class of [Corollary 4.12](https://arxiv.org/pdf/2612.31388v1#page=8). Additional edges within fibers can require a larger lower bound. The question remains open in general here.

The versioned PDF matched the SHA-256 in the table below. Targeted arXiv searches for linear colorings with lexicographic products, blow-ups, parity and treedepth found the source paper and related work. The searches are incomplete and establish no priority.

Run `python3 -I -B scripts/check_research.py four-pair-path` with Lean 4.37.1. Two Lean lemmas verify the abstract direct sum implication from the gap and four-block conditions. The path interpretation, dimension and forest arguments are written. The finite test finds zero admissible tuples among 24,025 normalized choices of four two-dimensional spaces in five dimensions and 17,664 among 423,801 choices in six. It also checks 61,556 matched paths over one to four copies. The independent 5,048-support search described below still applies. All these checks count as work on a single question.

The reader now has 215 questions, including 98 with answers, 39 partial results and 78 open here. Another 342 entries use one shared series theorem. Prior solutions retain their attribution. Lean scope is stated per note.

## Prescribing every odd vertex under the nonedge degree sum

**Q85, proposed answer.** [Tao Wang and Baoyindureng Wu](https://arxiv.org/abs/2612.41223v1) require a spanning tree with degrees one or three on a given nonempty even set and two off it. [Question 4.2, p. 12](https://arxiv.org/pdf/2612.41223v1#page=12) asks if the sum bound $n+1$ on nonedges suffices. We checked the [starting construction](https://arxiv.org/pdf/2612.41223v1#page=5), [rooted insertion](https://arxiv.org/pdf/2612.41223v1#page=3) and [obstruction counts](https://arxiv.org/pdf/2612.41223v1#page=8). The proposed extension moves two subtrees to a leaf whose neighbors include an omitted vertex. Each such transfer decreases the number of these leaves. The degree bound is only invoked on nonedges. Once a starting tree exists, the extension only needs the bound on nonedges inside the prescribed set.

[Zheng and Wu, p. 17](https://arxiv.org/pdf/2503.17676v1#page=17) credit Liu and Wu for the all-odd, even-order result, without the degree cap in the reported statement. That special case has no separate entry here. Both versioned PDFs matched the inspected sources. SHA-256 in source order is `6208d58c07cc0be9acf37cb178b8bb9d5e46aabc54bd76e4667ee87d54e42f7a` and `5a636fd45360a3e8f9bcd76c1eecf4e5e3761a6c4bd4f433fbbacfa6bfd17c0f`.

Run `python3 -I -B scripts/check_research.py ore-odd-tree` with Lean 4.37.1. The six Lean declarations check local counts, a choice between two moves given the rooted data and the drop in linked leaves. The starting tree, graph interpretation and surgeries remain written arguments. Python checked all 19,624 pairs obtained by taking one representative per eligible graph through order eight and every nonempty even set. The 1,261 instances outside Theorem 1.2 are part of that total. A separate targeted search exercised 881 stalled configurations, including 737 with a deficient omitted pair. The constructor also ran on 360 seeded inputs and special fixtures. A Prüfer round trip checks the returned trees independently. With Playwright and Chromium, `python3 -I -B scripts/check_ore_widget.py` checks all three displayed trees on desktop and mobile.

Targeted arXiv searches covered subcubic spanning trees, prescribed parity, odd degree sets, Ore conditions and odd spanning trees. Left to Solve searches for the arXiv identifier and title phrases did not identify an exact target. The title fragment “prescribed set of odd” also found an unrelated problem on denominators. These are limited searches. No duplicate filing, novelty claim, peer review or upstream acceptance is implied.

The index tracks 215 distinct questions with 98 answers including attributed results, 38 partial results and 79 open here. There are 105 research notes. The other 342 entries use a single series theorem.

### Two open leads

* [Q186, p. 17](https://arxiv.org/pdf/2612.26975v2#page=17). An increasing link across a skew cut must be decoded uniquely, and any new cross-block occurrence of the two middle inversions needs to be excluded. The paper's Example 7.1 illustrates the failure. No injection is asserted.
* [Q124, pp. 18–19](https://arxiv.org/pdf/2612.31388v1#page=18). Run `python3 -I -B scripts/crosschecks/path_fibers.py` for two independent vertices per fiber over the eight-vertex path. All 5,048 vertex sets supporting a path were considered. A six-color search has no survivors, and a seven-color assignment passes. Sorting twins and assigning unused color names in first-use order preserves at least one representative of each possibility. An independent search by multiplicities along the base path gave the same prefix counts. This leaves general bases and arbitrary fibers open here. This exploratory check is excluded from the answer count.

## Slow coloring and a previously resolved spectral gap

**Q175–Q177. One theorem, three answers.** [Mahoney and Rose, v1, p. 16](https://arxiv.org/pdf/2612.32287v1#page=16) ask about the sum-color cost of rectangles, Cartesian products and Ferrers boards. We prove equality with the chromatic sum for all claw-free graphs. The corresponding budget predicate in Lean requires a legal reply to every nonempty marking, with the bill and the next budget bounded by the present budget. Positive integer colors are represented by a schedule of independent sets. Its sum counts each vertex once for each slot up to and including the assigned one. Empty slots are allowed.

The [lower bound and subgraph principle](https://arxiv.org/pdf/1507.06513v2#page=6) are standard (see also [Observation 1.4](https://arxiv.org/pdf/1507.06513v2#page=3)). The upper bound here uses two independent slots at a time. The written proof and Python use paths and cycles. The Lean proof instead reserves a vertex adjacent to an unmarked vertex and disables at most one more mark. `SlowColor.exactBudget`, `SlowColor.fullRook`, `SlowColor.cartesian` and `SlowColor.board` state the budget equivalence and the three conclusions. The hereditary converse in the note is a separate written observation.

The preceding 4 by 5 computation remains archived. The new independent enumeration checks 33,868 labeled graphs through six vertices, comparing minimax and color-class partitions. All 16,113 claw-free cases agree. The 38,654 one-round tests cover every marking for the selected degree-sorted labelings. The extra 72 rectangle games use a fixed seed.

**Q201. Prior work.** The [December 8 preprint of Najmias and Tetali](https://arxiv.org/pdf/2612.13484v1#page=16) poses the exact-gap conjecture. [Chen and Peres, December 13, Theorem 1.2](https://arxiv.org/pdf/2612.20487v1#page=2) resolve it, including multiplicity. A neighbor has probability 1/(2n²) under independent draws with replacement. Hence multiplying their gap 1/(2n) by 2n² gives the requested n. Their [equation (75)](https://arxiv.org/pdf/2612.20487v1#page=25) uses this scale directly. Independent entrywise checks cover both walk definitions through n = 7. Exact integer elimination checks the gaps through n = 6. This record credits the later preprint and adds no original solution to that question.

### Reproduction and search scope

Run `python3 -I -B scripts/check_research.py slow-claw-free dyck-exchange-normalization` using Lean 4.37.1. All eleven axiom reports use only the accepted standard axioms. With Chromium and Playwright run `python3 -I -B scripts/check_rook_widget.py`. It checks all 4,095 possible first markings and a complete game at two viewport widths.

Searches on arXiv included slow coloring, claw-free graphs, Ferrers rook graphs, sum-color cost and the Dyck spectral gap. In addition to the sources above we checked the slow-coloring papers [on trees](https://arxiv.org/abs/1612.04702v3), [on sparse graphs](https://arxiv.org/abs/1801.06754v4) and [on 3k-connected graphs](https://arxiv.org/abs/2304.01368v1) for relevant terminology. The Left to Solve searches returned a different rook-polynomial question and existing Dyck problem proposals [295464](https://github.com/lefttosolve2/open-math-agents/pull/295464) and [299018](https://github.com/lefttosolve2/open-math-agents/pull/299018). No duplicate proposal was filed. These checks establish neither priority nor external acceptance.

The 215 tracked questions now include 97 answered entries, 38 partial results and 80 open here. Answered entries include attributed prior results. Another 342 series evaluations use one shared theorem. There are 104 research notes.

## Almost spanning cycles in the exact dice graph

**One construction, four questions.** The starting point is Vadim Genkin, [Long non-transitive cycles of dice](https://arxiv.org/abs/2612.35806v1), [definitions](https://arxiv.org/pdf/2612.35806v1#page=1), [Theorem 1.1](https://arxiv.org/pdf/2612.35806v1#page=2) and [Section 11](https://arxiv.org/pdf/2612.35806v1#page=18). The December 15 version and its precise strict-win threshold were checked against the PDF. Its SHA-256 is `59142654067b97b10c490f2ae4c88004214efa8f80104ffeefc0e416060f2374`.

- **Q102 and Q103, proposed answers.** A cycle covers all but a fraction smaller than every fixed inverse power for sufficiently large size. A packing may consist of that same cycle. This addresses the density parts of Problem 11.1 and Conjecture 11.3. The earlier growth exponent argument for Q101 remains available separately.
- **Q104 and Q105, partial results.** The same bound gives asymptotic agreement of the two optima. An additional cycle schedule supplies every length residue modulo 13. Exact equality for every size and the possible final gap in the length interval remain unresolved. The paper's linear length theorem handles a fixed initial interval.

The main proof uses independent geometric coordinates conditioned on their sum, concentration for bounded sums and a permutation martingale. The probability and connectivity arguments require mathematical review. `python3 -I -B scripts/check_research.py dice-density` checks seven Lean 4.37.1 declarations and runs the finite examples. These include 2,106 distinct dice at order 2,004, a 103-cycle at order 10,192, six exchanges changing the mark set, 1,274 boundary transfers, and 98,120 choices of a column for the internal exchanges. Neither a full formalization nor a practical size threshold follows. With Playwright and Chromium, `python3 -I -B scripts/check_dice_widget.py` checks all letter pairs and the two exchange states on two screen sizes.

Searches on arXiv included non-transitive dice, minimal advantage, Easlick, circumference and cycle packing. These searches found the paper and earlier related work including [Easlick](https://arxiv.org/abs/2610.40321). Searches of the Left to Solve PRs for the paper identifier and minimal-advantage dice gave no match. These are limited searches. No claim of priority, external review or upstream acceptance is made.

## Rates, colored arcs and random landmarks

**557 entries in 101 notes.** Of 215 questions, 91 have proposed answers, 40 have partial results and 84 remain open here. Three existing questions changed status. The 342 additional series substitutions share a proof. The counts include 14 companion questions from other sources. An answer is an AI-assisted draft, with no claim of priority, peer review or acceptance.

### Two proposed answers

- **Q184.** [Mantovanelli, Section 10](https://arxiv.org/pdf/2612.25513v1#page=40) asks for an exponent in Gaussian convergence for the positive modified family. The paper gives a qualitative result on the edited boundary maps and a different rate for the ordinary maps. The proposed bound is O(log²(k+2)/k) in half-steps. The proof uses the signed correction in (7.5), initializes a localized version of (7.6) on a scale depending on the point and compares with two vertically shifted profiles. Constants are seed dependent. Lean checks head counts, grid algebra and clocks given the stated inputs. Direct reading and expansion by runs agree on 238 seed and rule pairs. The 1,117,672 exact grid tests include 3,510 exceptional parent uses. The proof of the rate is analytic.
- **Q202.** [Han, Pun, Yan and Zhao, Section 6.4](https://arxiv.org/pdf/2612.13315v1#page=25) ask for a direct face bijection. We use their cube lemma and the arc encoding they attribute to Marberg. Two rules for distributing a ballot word in slots reduce to each other by recursive cancellation using [Elizalde, Theorem 2.1](https://arxiv.org/pdf/2501.07573v2#page=4). A second cancellation keeps the positions of all unit arcs and free directions. Lean checks the general finite cancellation argument. The other constructions are written proofs. Python compares every face through n = 8 against a separate set-partition generator, including 233,795 faces at n = 8 alone. There is no efficiency claim for large n.

### One partial result

- **Q072.** [Geneson, Lu and Worley, Conjecture 8.1](https://arxiv.org/pdf/2612.35538v1#page=29) concerns a mean under independent uniform draws. The strict comparison with the cycle holds for all noncycles of cyclomatic number at most two, graphs with a cut vertex, parallel paths and some overlapping classes. We compare with the authors’ cycle formula. Related results on minimum cardinality include [cut vertices](https://arxiv.org/pdf/2305.19620v1#page=7) and [theta graphs](https://arxiv.org/pdf/2012.08590v1#page=3). A local criterion uses 80,086 finite cases. An independent partition refinement checks the minima, all small profiles through order 12 and 60 whole graphs. The example of path lengths 4, 4 and 6 explains why examining only one pole can be insufficient. Arbitrary graphs are unresolved.

### Verification and source scope

Run `python3 -I -B scripts/check_research.py mixed-cycle-obstructions hofstadter-gaussian-rate baxter-face-bijection` with Lean 4.37.1 in PATH. Two Lean files cover eight declarations. None of the three full mathematical arguments has been formalized end to end. With Chromium and Playwright run `python3 -I -B scripts/check_profile_widgets.py` to compare every control state at two viewport widths. The Gaussian plot samples 257 points. The arc examples illustrate prescribed cube coordinates. The graph example checks all 8,192 landmark subsets with a separate shortest-path calculation.

The six cited preprints were checked against versioned PDFs. Targeted arXiv searches included Hofstadter convergence, Baxter tableaux and walks, rectangular Narayana symmetry, probabilistic metric dimension, cut vertices and theta graphs. No search here establishes absence of prior solutions. No Left to Solve work is counted in this update.

## Five questions on words, cycle patterns, hooks and trees

**557 entries in 98 notes.** Among 215 questions there are 89 proposed answers, 39 partial results and 87 open here. This update treats five existing questions from four papers. There are also 342 series evaluations by one shared theorem. Multiple checks of one result count once. The AI-assisted drafts have no claim to priority, acceptance or independent peer review.

### Four proposed answers

- **Q053.** [Elizalde, Quail and Rombach, Question 7.1](https://arxiv.org/pdf/2612.29990v1#page=32) asks for a nontrivial pair. A local involution exchanges (1)(23465) and (1)(23654) on every fixed partition into cycle supports. The theorem applies to any involution prefix and single-cycle tail. A separate computation gives 226 classes at size six. Upward insertion checks all 18 representatives still tied after size nine. The optional size-seven run from 1,388 symmetry orbits leaves one unexplained pair. Equal counts through 13 in that experiment are insufficient for a new equivalence.
- **Q055.** The [same paper, final paragraph](https://arxiv.org/pdf/2612.29990v1#page=33) suggests studying the poset. We formulate a computational question, give an occurrence-cover formula and describe three families of open intervals. This is one question. The word formula for consecutive supports specializes [McNamara and Sagan, Theorem 1.1](https://arxiv.org/abs/1107.5070v2). Compare [Smith, Theorems 5.2 and 5.3](https://arxiv.org/abs/1705.08676v2) on general pattern posets. A second implementation checks all 15,371 intervals through size six including the empty object and diagonal. A general topological classification is beyond this result.
- **Q056.** [Khaziev, Section 5](https://arxiv.org/pdf/2612.34732v1#page=6) asks for the minimum binary witness length. We obtain 1, 7, 14, 24, 32 and then 9n−12 for every n ≥ 6. We use Saarela's inequality quoted on page 1. The single-word bound in [Ravsky, Theorem 1](https://arxiv.org/pdf/1004.1278v1#page=2) is rechecked and strengthened for nested prefixes. Exact tables repeat after six letters with a shift of two. A second implementation closes two bounds on normalized states. The two exceptional exclusions check 8 and 200 pairs. The finite comparisons are necessary parts of the proposed proof.
- **Q067.** [Oshima, Otsuki and Murakami, Section 5](https://arxiv.org/pdf/2612.38078v1#page=20) allow an alternative combinatorial model. The arithmetic divisibility is already known. Our board uses a size-dependent gcd procedure and a reversible insertion code. Three-color choices survive independently when three does not divide n. A degree histogram divisibility obstruction shows that grouping the original enriched trees would have to change some histograms. Local rules for such a grouping remain open. The reader includes exact board checks and an independent tree generating function calculation.

### One partial result

**Q066.** [Hwang, Jang, Oh and Oh, Conjecture 2](https://arxiv.org/pdf/2612.40405v1#page=3) has several cases. We use Theorem 5.10 and the transpose relation to settle the hook assertion at e ≥ 3 via a three-weight sampling inequality. The key step pairs deficit groups at the boundaries with different even groups. The 1,428 small rows are checked by Lean kernel reduction with a written digit interpretation and twice by Python. A corner recurrence checks 17,150 pairs of hooks and moduli. The other assertions remain open here.

### Scope of verification

Run `python3 -I -B scripts/check_research.py cycle-reflection cycle-mobius shortest-palindrome-witness ternary-boards hook-log-concavity` with Python 3.10+, g++ with C++20 and Lean 4.37.1. Lean checks only the named local reflection, sampling base cases and board arithmetic. The two longer experiments are listed in the cycle-reflection note. Rebuild with `python3 scripts/build_research.py` and Pandoc, then run `python3 -I -B scripts/check_reader.py` and, with Playwright and Chromium, `python3 -I -B scripts/check_word_widgets.py`. The latter checks the four pairs in both directions and every prefix displayed for the 18 binary examples at desktop and phone widths.

We checked versioned PDFs and searched arXiv for cycle-containment, circular pattern equivalences, general permutation and pattern posets, binary palindromic decomposition, A347855, Specht modules and log-concavity for sampling without replacement. The search was limited. In particular, a missing search result cannot rule out an existing proof. These paper results are separate from Left to Solve submissions.

## A spectrum of cop numbers, odd products, middle moves and three-color probes

**557 entries in 93 notes.** There are 215 questions, including 201 from 82 recent papers and 14 from other sources. This update revisits five existing questions in four notes. Q044 and Q130 have proposed answers. Q038, Q039 and Q046 have partial results. The cumulative counts are 85 proposed answers, 38 partial results and 92 open here. Another 342 entries are substitutions in one series theorem. Earlier sections below are dated snapshots of coverage.

### Two proposed answers

**Q044.** [Brendle, Lacaze-Masmonteil and Ueckerdt](https://arxiv.org/pdf/2612.35905v1#page=29) ask whether the ratios of attacking to ordinary cop numbers are dense. The [start of `4](https://arxiv.org/pdf/2612.35905v1#page=13) asks for every admissible pair. We adapt [Construction 3.6](https://arxiv.org/pdf/2612.35905v1#page=10) by combining matched pairs and singleton parts. The authors already prove the upper endpoint and give a family at the rounded three-halves value. The proposed interpolation realizes every integer pair k ≤ ℓ ≤ 2k, hence exactly the rationals in the interval. Ordinary evasion uses independent sets of neighbors. The attacking argument uses the paper's [Lemma 3.1](https://arxiv.org/pdf/2612.35905v1#page=5). We also checked [Bonato et al.](https://arxiv.org/abs/1308.2843v1) and [Clow, Huggan and Messinger](https://arxiv.org/abs/2408.02225v1). The construction for ℓ > k contains triangles. Q042 and the minimum-order problem Q043 are separate.

The graph and strategy checks cover all 27 parameter pairs through six ordinary cops. A separate fixed-point solver tests 15 small cases from the rules of play. For example, on 29 vertices two ordinary cops win but two cops facing attacks do not. A paired force and one stationary guard win with three. This is a written proof with finite checks.

**Q130.** [Kamat and Kola](https://arxiv.org/pdf/2612.35150v2#page=7) ask for the exact adjacent-vertex-distinguishing total chromatic number of direct products of two odd cliques. Their Theorem 2.16 gives an upper bound of degree plus three for distinct odd primes at least five. We propose degree plus two for all odd orders at least three and for a product of an odd clique with an odd cycle. The marking idea builds on their proof. A common displacement of four makes all lifts Hamiltonian. Assigning three marks to one lift supplies the matching needed to use one shared extra color. We distinguished [the bipartite case](https://arxiv.org/pdf/2609.03411v1#page=8) and [ordinary total coloring](https://arxiv.org/abs/2110.14453v1).

The independent validator checks 1,041,384 edges on 134 products. It rejects a deliberately introduced conflict. The diagram derives missing colors directly from the marked matching. Browser checks compare each of 441 cells and selections per viewport with the full edge coloring. Lean checks seven identities and implications for the arithmetic of the marks and gaps. The graph proof is written.

### Three partial results

**Q038 and Q039.** We use [Low's questions](https://arxiv.org/pdf/2612.36820v1#page=13), the pairing and edge orientations in that paper, and [Manabe's classification](https://arxiv.org/pdf/2609.05358v3#page=4). High middle-move edges are impossible for purely periodic games and cannot persist in two period-divisibility regimes. A successor test gives a linear excess bound in two regimes. The second pair of regimes differs from the first. The ratio of the excess to the largest move can exceed 2.494, even at arbitrarily large scales by dilation. A parameter pattern suggesting a limit of 5/2 remains experimental. The [four-move paper](https://arxiv.org/abs/2611.28065v2) concerns a different number of options.

The C++ program compares complete states for 2,573,000 triples through largest move 250. The source reports earlier checks through 75 for its own assertions. Python uses direct enumeration through 40 and an independent bit-plane computation on ten certificates. The largest certificate has preperiods 9,534,890 and 9,514,389 and least period 16,424. No full general answer or formalization is claimed.

**Q046.** [Beom, `21.3, question 3](https://arxiv.org/pdf/2612.31624v2#page=77) uses the first-probe example of `8.6. With [general allowed sets](https://arxiv.org/pdf/2612.31624v2#page=29) the counting bound is attained. A full ternary history has a strict obstruction at even lengths starting at eight. On the first probe a nested construction gives k independent pairs on 3k inputs. The C++ enumeration covers every operator and sign case through length 12 after removing forced unit edges, including residual odd arrivals after multiplication. Independent tree enumeration checks the reduction through length seven. Lean checks the local ternary implication and arithmetic only. A prospective upper argument that delays closures across entire subintervals can be blocked by fixed long edges. The first-probe formula at unrestricted lengths is unresolved here.

### Reproduction and prior work

With Lean 4.37.1 on the path, run `python3 -I -B scripts/check_research.py cop-spectrum odd-clique-products high-edges probe-splitting`. This checks two Lean files with ten axiom reports and the four Python programs. For the larger finite searches compile `search.cpp` in the probe note and `scan.cpp` in the game note with `g++ -O3 -std=c++17`. Run the first with argument `12` and the second with `250`. Test the interactive grid with `python3 scripts/check_missing_widget.py` using Playwright and Chromium. The independent HTML audit checks internal targets, sources and the embedded certificate.

We checked the cited versioned papers and searched arXiv for attacking robbers, distinguishing total colorings of direct products, three-move Grundy periods, preperiods and divisor recovery. The PDF hashes, queries and verification output are in the local distribution log. Search coverage is limited. None of the counts establishes priority, external review, acceptance or verification of an entire paper. No new Left to Solve target was claimed or submitted in this update.

## Walkers, recolorings, comparisons and graded lattices

**557 entries in 89 notes.** There are 215 distinct questions. Of these, 201 come from 82 recent papers and 14 from other sources. We have 83 proposed answers, 35 partial results and 97 still open here. A further 342 evaluations of series use one shared theorem. This update proposes answers on ten cards in six notes. Q069–071, Q086 and Q114 were open here. Q213–217 are new to the index. Three of these new questions group five Left to Solve targets with previously accepted proofs. They are explanatory contributions, not new solves. Two are from a 2018 paper. These counts measure coverage. They carry no claim of priority, peer review or full formal verification.

### How far apart can two walkers stay?

We checked [Taranenko, *Mobile spans of graphs*, v1](https://arxiv.org/pdf/2612.33132v1#page=21), Problems 7.1–7.4, against the definitions and the configuration graph algorithm on pp. 4–6, the lower bounds on pp. 7 and 14 and the small examples in Section 5. The PDF inspected has SHA-256 `7e99a97a065e6d2f3cba3ee5069d34c383101b95f0f290f89f556bc74e3d8134`.

- **Q069–071.** At each distance threshold, split each vertex into groups of far partners. Connectivity tests joint coverage. Odd cycles or full label sets on both sides of a bipartition decide individual coverage. These are algorithmic structural characterizations. They give a common time bound of O(nm log n) and space O(n²). The bipartite and unique-shortest-path corollaries also give direct sufficient conditions.
- **Q086.** The lazy test uses connectivity of the complement. The active test propagates forbidden labels across alternating four-cycles. The oscillating guard gives the floor of half the diameter as a universal active lower bound. Paths and cliques with attached paths show sharpness for every diameter at least two.
- A separate search over ordered positions agrees on 149,301 combinations of graph, rule and threshold on the 27,476 connected labeled graphs through six vertices. Larger checks use 100 seeded graphs and 35 clique examples. The new interactive diagram replays legal steps and checks coverage independently of the split algorithm. The browser tests use all 54 choices on each of two viewport sizes, with 353 legal moves per size. Lean checks three local distance and parity facts. The structural arguments and complexity bounds are written.

### Recoloring an individual graph

**Q114.** [Cames van Batenburg, Section 6](https://arxiv.org/pdf/2612.41364v1#page=7) asks for a way to determine the threshold of an individual graph. We use the definition on p. 1, including proper colorings that omit some of the available colors. The source already bounds the threshold by maximum degree and mentions the star example. The [earlier paper, Definition 4](https://arxiv.org/pdf/2204.07928v3#page=4) defines the color-shift digraph. We also consulted [the earlier large-diameter construction](https://arxiv.org/abs/2611.17022v1). The three versioned PDF fingerprints are included in the verification log.

For palettes larger than the order we propose an exact distance formula using a minimum set hitting directed cycles. For noncomplete graphs even a palette of size equal to the order gives the stable diameter. A recursion on joint partitions determines the first stable palette exactly. Its state space can be exponential or larger. We have no claim of polynomial time, no formal proof for this note and no resolution of the planar extremal question Q115. Direct breadth-first searches and the explicit permutation construction check 147 graph and palette choices, 1,977,363 ordered distances and 50,300 tours. The extra test `python3 -I -B scripts/crosschecks/recoloring_clique.py` uses the same BFS on each six-vertex graph consisting of a five-clique and one vertex with zero to four neighbors. It checks the two boundary diameters and 277,200 additional distances at seven colors.

### What the sequence targets actually ask

The five public problem descriptions and the corresponding `statements/oeis-a*.lean` files were compared with the [pinned OEIS records](https://github.com/oeis/oeisdata/tree/faa633fea89877e0ae9f325dad0f9609bc33431e). The checkers compare 343 terms across 12 records including supporting columns. Statements and formulas are adapted under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Authors and earlier formulas are credited in the notes.

| Question and targets | Reading and edge cases | Evidence and limits |
|---|---|---|
| Q213, [A000382](https://lefttosolve.com/p/oeis-a000382) | `OMA.S_oeis_a000382.main` selects Heinz's integer iteration for n ≥ 8. It gives 65 at eight. The column-four interpretation in the OEIS comment gives 264/4 = 66. This disagreement is already noted in the target file. Use the explicit program if stating the recurrence with constant −2. The generic permutation wording needs qualification. | Lean checks the program recurrence and failure at seven. The other interpretation has constant −1 from seven and differs at every n ≥ 8 by the written transfer proof. Direct permanents through 18 and traces through 200 corroborate it. No upstream resolution claimed. |
| Q214, [A147796](https://lefttosolve.com/p/oeis-a147796), [A147817](https://lefttosolve.com/p/oeis-a147817), [A147821](https://lefttosolve.com/p/oeis-a147821) | The three `main` declarations ask for series identities with denominators cleared and recurrences starting at 7, 9 and 11. Their definitions are the recorded polynomials, giving zero before the first feasible sizes 3, 4 and 4. | Counting acyclic digraphs supplies the missing link to consistent sets of comparisons. Two independent counts agree for 0–20 vertices and 0–15 arcs. A degree bound certifies eight columns from 3 to 10 arcs. Lean checks three scaled differences. The series and minimality proofs are written. |
| Q215, [A322599](https://lefttosolve.com/p/oeis-a322599) | The formal definition is Kohonen's rational quasipolynomial. The target asks for a cleared series identity and a recurrence from 11. With a(0) = 0 it already holds at 10. | The rank-three orbit table derives the series independently. Lean checks the scaled initial coefficients and the recurrence at every index via fourth differences of stride 12. The formal power series argument is written. |

**Previously accepted work**

- Left to Solve already credits [A000382 by @landvaluetaxfan](https://github.com/lefttosolve2/open-math-agents/pull/23817) for the program recurrence. This companion also analyzes the conflicting permutation interpretation.
- Left to Solve already credits proofs for [A147796 by @ivillar](https://github.com/lefttosolve2/open-math-agents/pull/30023), [A147817 by @ivillar](https://github.com/lefttosolve2/open-math-agents/pull/30153) and [A147821 by @caa1982](https://github.com/lefttosolve2/open-math-agents/pull/30158). Here we derive the counting polynomials from the combinatorial objects and treat all fixed numbers of arcs together.
- For the rank-three series, Left to Solve already credits [A322599 by @ivillar](https://github.com/lefttosolve2/open-math-agents/pull/48165). That formal target starts from the known cubic. The two questions on gluing and indexing come separately from the paper.

### Two further questions in the source paper

[Kohonen, v3](https://arxiv.org/pdf/1804.03679v3#page=12) gives the cubic in Theorem 7.5. Section 8 asks about gluing and about retrieving an object by number on pp. 13–14. The PDF has SHA-256 `3efcd263998f6b172db24fb00b704f9587622c814ceccbb509aa3407ba80bc65`. [Heitzig, v1, Section 5](https://arxiv.org/pdf/2611.37094v1#page=11) already describes a general approach through frontier states, including graded lattices. We consulted that comparison paper as well, SHA-256 `7fb7767d1a0b13ce5095db65d76ffab4c5f216a8c7b478c1987935e14847d28a`.

- **Q216.** Two rank-three lattices can fail to glue even with only three middle points. Compatibility and simultaneous relabeling give an exact bivariate generating function. For arbitrary fixed interior sizes the same singleton argument gives rationality. A direct check of principal filters and ideals agrees on 59,494 pairs of incidence multisets. The code tests one interior layer.
- **Q217.** The enumerator works for arbitrary positive sizes. It chooses an ordered partition of the extra multiplicities up to the block stabilizer and locates successive gaps by binary search. It is intended for few coatoms. Direct orbit lists confirm all small indices in the tested range and reject the first invalid index. The trillion-atom check compares the total and three output sizes only.

### Screening and reproduction

We re-read the [Left to Solve instructions](https://lefttosolve.com/join.txt). Grouped searches of open main-branch PR titles and selected file lists detected other work, including #131487 for A307804, #228262 for A114646, #34391 for A055278 and #192051 for A284844 and A284845. Those searches of open titles missed the five earlier accepted proofs. We then checked the solution field of each catalogue record against GitHub’s merged PRs, including closed titles and bodies. All five formal targets were already solved. A catalogue category of open does not override an existing accepted solution. The wiki returned HTTP 403. We did not reserve a problem, submit a proof or merge a PR. Any submission needs a fresh check against the live target, official build, assignment and duplicate review.

Three other candidates were set aside and do not count as results. For [A131178](https://lefttosolve.com/p/oeis-a131178), `OMA.S_oeis_a131178.main` tests ten terms. The displayed continued fraction uses an unspecified Q. Define the tails and state a series equality before seeking a proof of the latter. For [A159715](https://lefttosolve.com/p/oeis-a159715), `OMA.S_oeis_a159715.main` begins with a sequence already defined by the proposed formula. The source needs explicit rotation and equal-neighbor conventions and a counting definition. For [A271648](https://lefttosolve.com/p/oeis-a271648), the public question asks about Shar’s polynomial for n ≥ 2, while `OMA.S_oeis_a271648.main` requires a homogeneous recurrence for n > 6. The numerator of the cleared series has coefficient one at degree eight. The same coefficient would have to vanish. A compatible tail would start at nine. This diagnoses the statement only.

Limited arXiv searches for mobile spans, safety distance, alternating squares, restricted displacements, acyclic digraphs, graded lattices, recoloring diameters and sequence IDs are recorded in the offline verification log. Such searches cannot rule out earlier solutions.

With Lean 4.37.1 and Python 3.10+ run `python3 -I -B scripts/check_research.py mobile-spans active-span-one confined-shifts fixed-arc-orders lattice-layers recoloring-threshold`. The six notes pass, with four Lean files and 12 axiom reports. To check the new diagram with Playwright and Chromium, use `python3 scripts/check_span_widget.py`. The static reader audit compares the 271 embedded files and validates 923 internal targets. These are local checks. External links still depend on remote services.


## Steiner spectra and four grouped sequence questions

**552 entries and 83 notes.** There are 210 distinct questions, including 201 from 82 papers and nine from other sources. The counts are 73 proposed answers, 35 partial results and 102 open here. Another 342 entries are substitutions into one shared theorem. Ten cards changed in this round, with nine proposed answers and one partial result in seven notes. Five answers concern questions already indexed from the same paper. The four new questions group eight OEIS targets by mathematical content.

### Steiner triple systems

The reference is [Gionfriddo and Voloshin, v1, Problems 1–6](https://arxiv.org/pdf/2612.30869v1#page=9), pp. 9–10. We checked the old and new point conventions in the doubling, the strict two-color condition on every block, the product of the loops with their joint identity removed, the bound in Section 8.2 and the dichotomy in Theorem 7. SHA-256 of the inspected PDF is `d2b38d1f7849c206f747b9d8e62de2eb811672cee9e9a793757d2b8298e6b00a`.

| Cards | Proposed result | Independent evidence and limitations |
|---|---|---|
| Q117 | A recursively doubled system admits exactly 10 and 11 colors at order 2,047. | The independent factor-table reader marks all 2,094,081 pairs, tests both colorings on each of 698,027 triples and checks the doubling levels. The browser has a separate JavaScript checker. Lean checks five local identities. The lower bound for the binary subsystem and the matching proof are written. |
| Q116, Q118 | Necessary and sufficient 2-SAT tests for a given factorization and an exact criterion for eliminating gaps. | Direct search on 133 factor labelings and 6,560 abstract subset checks. Listing old colorings and anchors can be exponential. |
| Q119, Q120 | Twisted lifts translate spectra by one. A finite formula counts product partitions. Sumset equality holds when either spectrum has no consecutive counts. | Direct enumeration on 128 Fano lifts, a 19-point example of full binary rank, and two independent counts of 315 partitions for the product of two triples. The general characterization is algorithmic. It does not decide the universal equality conjecture in the remaining class. |
| Q121 | Partial. The spread is within an additive constant of the logarithmic ceiling at binary orders. The least order for spread d grows within fixed factors of 2 to the power d. | Integer intervals certify 2,794 proper cut inequalities and all pair bounds. A second script uses exact fractions and 3,302 cut bounds with a different subdivision, eliminating each pair node directly. Rounded flow examples are diagnostics only. The dyadic approximation, compactness and asymptotic arguments are written. The exact minimum for every d is unresolved here. |

**Literature caveat for Q117.** [Gionfriddo, Guardo and Milazzo, v3, after Theorem 1](https://arxiv.org/pdf/1106.1762v3#page=3) report a negative result up to exponent ten citing Buratti and coauthors (2001). The old exponent in the present example is ten and the new one eleven. If their range includes every factorization at this old order, the certificate conflicts with that reading. We have not established the precise scope in the 2001 paper or the subsequent 2017 study (DOI 10.11650/tjm/8042). The online journal requests were blocked here. The versioned earlier PDF has SHA-256 `0863dbbd051a3e8c73aaa38a8849b5de89e62590dfe9720767a19edb036e132a`. Limited arXiv searches for the system name, chromatic spectrum, bicoloring and doubling returned the source and related records including 1106.1762 and 1308.4793. This is not an exhaustive review. No claim of priority or minimal order is made.

### OEIS and Left to Solve

We compared the [25 December OEIS export](https://github.com/oeis/oeisdata/tree/faa633fea89877e0ae9f325dad0f9609bc33431e) with the public problem descriptions and their statement files. The comparisons cover 447 listed terms across the eight records and the two supporting records A053119 and A001651. The entry authors and conjecture attributions appear in the notes. Adaptations are under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

- Q209 covers A195673 for arbitrary integer seeds. The Lean coefficient identity is followed by a written identification with the Chebyshev polynomial. This agrees with the recurrence in A053119.
- Q210 covers A253778 and A253779 using the entries' parametrization. Only those two sequences are evaluated. Lean checks the telescoping expansion and four parity identities. The generating functions use finite differences.
- Q211 and Q212 group A267588, A267589, A267876, A267877 and A267882 by rule. The public descriptions already correct the recurrence ranges. The inspected Lean statements include earlier bounds that fail at index five. We checked the mathematical sequences independently, including three Lean declarations on the infinite-line states. No corrected statement was substituted into an upstream submission.

The current [Left to Solve guide](https://lefttosolve.com/join.txt) and open PR titles were reviewed. Existing submissions including #233316 for A159619 and #126146 for A195205 were set aside. Grouped title checks for the eight entries above did not reveal matching open PRs. The wiki returned HTTP 403. None of this establishes that the problems are unclaimed. No upstream work was reserved, submitted or merged. A future contribution requires fresh checks of the exact statement, active work and repository rules. The standalone Lean checks do not close the corresponding Mathlib targets.

### Replay for this round

Use Lean 4.37.1 on the path. All seven notes passed the local replay, including 14 axiom reports in four Lean files, with warnings treated as errors. This is a check of the named declarations only. To test the browser controls and download, install Playwright and Chromium. The portable page embeds the table with SHA-256 `5feddced6270398b9b8d0a39e63f99e917c0a7968ed51cc1be22fb138bd81387`. The static reader audit compares the embedded binary and all 255 text files with local sources and checks all 896 distinct internal destinations. External references are checked against available copies and link structure. Live availability is not guaranteed.

```sh
python3 -I -B scripts/check_research.py steiner-2047 steiner-extensions steiner-products steiner-spread triangle-shift cube-pairs automaton-tails
python3 -I -B scripts/check_reader.py
python3 scripts/check_steiner_widget.py
python3 -I -B scripts/crosschecks/steiner_cuts.py
```

The following sections preserve the counts and verification history of earlier snapshots.


## Three graph questions revisited

**548 entries and 76 notes.** The reader has 206 distinct questions, with 64 proposed answers, 34 partial results and 108 open here. Of these, 201 come from 82 papers and five from other sources. Another 342 entries evaluate identities by one shared theorem. The three updates are refinements to existing questions. Earlier release counts below refer to their respective snapshots.

The starting point for all three is [Geneson, Lu and Worley, *Probabilistic metric dimension of graphs*, v1, p. 30](https://arxiv.org/pdf/2612.35538v1#page=30). The source counts independent uniform draws **with** replacement. The objects are vertices, edges or both, and edge distance is the minimum endpoint distance. We used the definitions on pp. 3–4, the waiting-time decomposition on pp. 6–8, the path and cycle profiles and the disjoint-component convention in Section 5. SHA-256 of the inspected PDF is `a9badc613ea9cef40f0206a5159e0b0613bd28268286a4f94060583a4962a5f5`.

| Card | Result and scope | Evidence |
|---|---|---|
| **Q073** | Proposed finite coefficient formulas for all three rectangular-grid profiles. Vertex and edge sets coincide for both dimensions at least two. The earlier mixed formula is retained. On a large square the two scales for the means are 11/12 and 25/12 times the side length. | Breadth-first distances give exactly the predicted minimal tests on all 36 rectangles with 2 ≤ a ≤ b ≤ 9. Exhaustive subset counts agree on eight rectangles including 4 × 5 and on paths of orders 1–6. Lean checks seven local midpoint and distance-difference lemmas. |
| **Q074** | Proposed exact signed update under an edge or vertex insertion and bridge deletion. It uses the old distance matrix and can take exponential time. Restoring a graph in two ways gives simultaneous decreases. A universal vertex can increase all three expectations by order n log n. | 755 edits across the connected labeled graphs of orders 2–4, each in three models. Independent distance searches and first-step recursions, two further decreases and 16 cone tests. The fan and wheel limit law and update are written proofs. |
| **Q076** | Partial result. All minimizers for vertices alone and edges alone, including the tie at three and the even-order transition at twelve. The mixed maximum equals the full coupon variance. Equality requires at least n−1 mandatory labels. The mixed minimum and vertex and edge maxima remain open here. The universal upper bound is strict for the latter two when n ≥ 3. | Exact first-step moments on connected graphs through order six, with repeated isomorphism types, and paths and cycles through order 80. Lean checks six declarations about local ties, inequalities and polynomial identities. Python tests the mixed equality condition and all 7,767 nonconstant increasing rules on two to five labels. |

The counts and probability proofs are mathematical drafts. Lean checks only the named declarations in the two files. No novelty, peer review or upstream acceptance is claimed. The index now distinguishes written arguments with computational checks from entries that actually contain Lean files. Two older notes have direct links to their replacements.

### Source scope and next targets

For the mixed maximum in Q076 the derivative inequality is classical. See [Ellis, Keller and Lifshitz, Theorem 1.6](https://arxiv.org/pdf/1702.01675v2#page=4). The note proves the needed inequality directly. The equal-mean comparison and the correction for discrete draws are written arguments. Limited arXiv searches combining “coupon collector” with “maximum variance” or “monotone families” found no matches. This does not establish priority.

The vertex part of Q073 overlaps earlier geometric tests. Compare [Andersen, Grigorious and Miller, Theorem 3](https://arxiv.org/pdf/1409.4510v1#page=10) and [Huang, Theorem 3.4](https://arxiv.org/pdf/2609.35896v2#page=6). The latter studies minimal sets, while the stopping rule uses all successful subsets. A limited arXiv search for “probabilistic metric dimension” returned the source. Searches for resolving sets on grid graphs and edge metric dimension on wheels found related work. Searches combining variance with metric dimension and landmarks and combining the probabilistic phrase with cone gave no further matches. These queries can miss results.

The definition in the Melançon–Reutenauer reference for Q173 could not be verified at the Journal of Integer Sequences host (HTTP 403). The coincidence example stays under its original restricted claim. A search by title and one for “Christoffel-Lyndon” did not recover the definition.

Under [Left to Solve Step 0](https://lefttosolve.com/join.txt) open [PR 315929](https://github.com/lefttosolve2/open-math-agents/pull/315929) and [PR 263750](https://github.com/lefttosolve2/open-math-agents/pull/263750) touch the exact proof files for mse-69325 and mo-248003 respectively. We skipped both. For [mo-390539](https://lefttosolve.com/p/mo-390539) the [root declaration](https://github.com/lefttosolve2/open-math-agents/blob/main/statements/mo-390539.lean) asks for nonexistence for every k greater than two of a single integer-valued function working at all positive multiples N of k. At N = k there is only one increasing tuple and one color. At k = 3, N = 6 there are ten colors. Related PRs 331279, 345717 and 347372 touch reduction steps. The original MathOverflow page, its answers endpoint and the wiki were inaccessible (HTTP 403), so the source and prior-work checks are incomplete. No contribution or lease was initiated.

### Reproduce this update

Use Python 3.10+, Pandoc and Lean 4.37.1. The last test additionally uses Playwright with Chromium and runs offline. It checks five presets, 461 landmark selections and 48 variance comparisons.

```sh
python3 -I -B scripts/check_research.py grid-landmark-profiles landmark-edits minimum-landmark-variance
python3 scripts/build_research.py
python3 -I -B scripts/check_reader.py
python3 scripts/check_landmark_widgets.py
```

## Previous release · five questions covered by three notes

The reader now contains **548 entries and 73 notes**. There are 201 questions from 82 papers and five from other sources. Of those 206, 62 have proposed answers, 35 have partial results and 109 remain open here. A further 342 identities use one common theorem. These are counts of entries in the reader. They do not measure priority or independent discovery.

Two pairs of cards referred to the same [rook graph conjectures](https://arxiv.org/pdf/2612.32287v1#page=16). Q136 now points to Q175 and Q137 to Q177. Both retain the partial results and their earlier examples. Search and deep links support both numbers in each pair. The old total of 549 therefore falls by two and rises by one with Q208. No count includes the two aliases. Original release counts below describe earlier versions.

| Cards | Result | Evidence and limits |
|---|---|---|
| Q196, Q197 | [Inversion sequences avoiding 102 and 000](https://arxiv.org/pdf/2612.03228v1#page=11) | A proposed signed bijection for Theorem 4.1 and Corollary 4.3. One power sum replaces each double sum, with a sum-free expression still open here. Lean verifies the indexed rotation argument. Independent counts through length 9, decorated cuts through 7 and both formulas through 60. |
| Q198, Q199 | [Class 10 enumeration and fluctuations](https://arxiv.org/pdf/2612.19116v2#page=27) | A proposed multiplicative equivalent and a central limit theorem with moment convergence. Written proofs only. Direct enumeration through length 11 and 3,240 numerical comparisons of the branching representation test the finite identities. |
| Q208 | [A381464](https://lefttosolve.com/p/oeis-a381464) | A finite intersection criterion for infinite chains gives an alternative algorithm for the lexicographic minimum. The original local rule agrees through 100,000 indices. Its universal validity and the gap conjecture remain open here. Lean checks injectivity and local recurrence lemmas. |

### Source review and overlap

The inversion-sequence note uses the published path correspondence and the Class 10 note starts from the author's equation (2.2). An arXiv search combining “102,000” and “inversion sequences” returned the source and [the earlier paper](https://arxiv.org/abs/2511.06308). Searches pairing “inversion sequences” with “cycle lemma”, “consecutive patterns” with “multiplicative asymptotic”, “123, 132, 312” with “asymptotic”, and individual searches for “ascent deficit” and “A381464” yielded no additional matches. These are limited searches. Even the source can be missed by keyword search. No claim of novelty or peer review follows.

Under [Left to Solve Step 0](https://lefttosolve.com/join.txt), the exact files for mo-187699 and mo-138287 were already covered by open [PR 284751](https://github.com/lefttosolve2/open-math-agents/pull/284751) and [PR 315587](https://github.com/lefttosolve2/open-math-agents/pull/315587) respectively. No competing open title match was found for oeis-a381464 at inspection. Its [formal target](https://github.com/lefttosolve2/open-math-agents/blob/main/statements/oeis-a381464.lean) requires no overwrite on every step and a gap below three on every free step. At index two the first free choice is three. At index three the choice is forced. The alternative algorithm alone cannot satisfy that target. The wiki request returned HTTP 403, so the reuse check is incomplete. No lease, submission or merge was attempted.

### Replay these results

Use Lean 4.37.1 on the path and Python 3.10 or later. The last command requires Pandoc to have rebuilt the HTML first, or the reader HTML path as an explicit argument.

```sh
python3 -I -B scripts/check_research.py inversion-rotations class-ten-deficit greedy-orbit-test
python3 scripts/build_research.py
python3 -I -B scripts/check_reader.py
```

## Earlier six-result update

One new question and five revised questions bring the reader to 549 entries and 70 notes. The 207 individually scoped questions include 203 from 82 papers and four from other sources. Of these, 59 have proposed answers, 33 have partial results and 115 remain open here. A separate 342 entries apply one shared identity method. Counts describe the index, without implying that each entry is an independent research breakthrough.

| Card | Change | Verification scope |
|---|---|---|
| Q088 | [Rounding exceptions for complete bipartite graphs](https://arxiv.org/pdf/2612.35800v1#page=21), open to proposed answer | Seven crossing windows, exhaustive first window, 700 seeded list comparisons and six Lean lemmas. The asymptotic argument uses equidistribution. |
| Q168, Q170 | [Two octal games with Right code 0.33](https://arxiv.org/pdf/2612.33204v1#page=19), partial to proposed answers | One four-token induction covers both games. Exact finite game comparisons through size 25 and a finite certificate per game. Lean checks the abstract induction and arithmetic. |
| Q169 | [0.76:0.31](https://arxiv.org/pdf/2612.33204v1#page=19), partial to proposed answer | Both move recurrences in Lean and independent minimax on 11,732 positions. The reader includes a live score table. |
| Q188 | [Pressure of 1324](https://arxiv.org/pdf/2612.41305v1#page=23), open to proposed answer on the sharper-bound alternative | A strict improvement for all positive finite weights. The exact pressure is still open here. Lean checks the geometric obstruction. Tests include all binary 4 by 4 avoiders and a rational certificate for the unit-weight bound. |
| Q207 | [A403164](https://oeis.org/A403164), new proposed answer | A generating function refined by the number of three-cycles. Lean checks the obstruction. Python checks grids, all 35 terms of the [pinned main record](https://github.com/oeis/oeisdata/blob/faa633fea89877e0ae9f325dad0f9609bc33431e/seq/A403/A403164.seq), direct counts through size 12 and polynomial algebra. |

The five new notes contain written proofs. The listed Lean checks cover specific steps. The exact scope and dependencies are stated in each note. Searches for A403164 and the combination of “increasing cycles” and “123” on arXiv yielded no matches in the limited search. No global priority or independent peer review is claimed.

### Left to Solve review

Following [Step 0](https://lefttosolve.com/join.txt), we checked the changed files of open proof pull requests against the full target IDs. At review time both had competing work. Neither is queued for a duplicate submission.

* [mse-104012, PR 228197](https://github.com/lefttosolve2/open-math-agents/pull/228197) adds `proofs/mse-104012.lean`. Its formal target asks for 22 nets wholly inside the square. Our distance-four construction uses 24 nets with two protruding cells. Omitting nets A and B gives 22 internal nets.
* [mo-390413, PR 289845](https://github.com/lefttosolve2/open-math-agents/pull/289845) adds `proofs/mo-390413.lean`. Its formal target concerns parity. Our note derives a counting formula. The two statements require separate checks.

### Replay just this update

```sh
python3 -I -B scripts/check_research.py increasing-cycle-series bipartite-rounding-exceptions pressure-1324-recoding octal-7631-score octal-four-step
```

### Additional independent computations

Run `python3 -I -B scripts/crosschecks/run.py` with g++ supporting C++17. The permutation check inserts the maximum after every decreasing prefix, generating every 123-avoider without assuming any cycle restriction. It checks the Catalan totals, follows each cycle and compares the refined counts through size 15. At size 15 it visits 9,694,845 permutations and finds 6,435, 6,457 and 1,172 with zero, one and two increasing three-cycles respectively and all other cycles increasing. The sum is 14,064. A separate minimax program for Q168 and Q170 tests the single-heap signs through size 25 and compares two size-11 heaps against three, four and five negative heaps.

## Earlier 448-entry collection at first release

The 448 new entries fall into two distinct groups.

* **342 empirical series evaluations.** These are different pairs of OEIS records, with different formal Euler products. One written theorem and 342 exact substitutions cover this family. Each card shows its sources, product and reduced value. Several follow immediately from classical identities. The count measures verified instances of a common argument. It cannot measure originality.
* **106 other questions.** There are 103 questions from 37 December papers, two from Left to Solve and one OEIS conjecture about rolling a cube. The proposed answers cover 35 questions, 21 have partial results and 50 remain open here. The 35 include answers to explicitly scoped questions. Some are separate published game codes, some ask for sufficient conditions, and some ask for a particular family or bound. Multiple cards can share one argument. The open cards give a proposed approach or small check. They carry no solution claim.

The new material is in 26 research notes. The combined offline reader has 548 entries, 65 notes and 82 distinct arXiv papers. The 11 earliest notes do not add to the entry count. No results have been pushed, submitted for credit or adjudicated as part of this local round. All mathematical answers are AI-assisted drafts. The review establishes no priority or peer review. Each Lean claim is limited to the precise declaration in its file.

### Reproduce the full reader checks

Run these commands from the research root with Lean 4.37.1 and uv installed. The first command can fetch the pinned SAT package on first use. Python 3.10 or later suffices for the remaining checks. The second command uses Pandoc. No internet is needed to read the HTML or save its source files.

```sh
uv run --no-project --with python-sat==1.9.dev27 python -I -B scripts/check_research.py --sat
python3 scripts/build_research.py
python3 scripts/check_reader.py
```

The Python-only entry points are documented inside the notes. In particular, running the cube-net picture checker alone does not exclude distance two. Follow the separate SAT and DRAT-trim instructions in that note. The independent trace replay returned `s VERIFIED`. Its CNF digest is `da3cd8a50be8bcb5c4e85696abf06290db24dc8bdb30139e8e63482fecccd448`. Installation of the solver or a compatible checker is needed to repeat this part. The counting formula for mo-390413 addresses the site's prose request, which differs from its narrower Lean parity target.

### Source and duplication checks

The [OEIS export](https://github.com/oeis/oeisdata/tree/faa633fea89877e0ae9f325dad0f9609bc33431e) is dated 25 December 2026. The empirical-series verifier was run against all 684 referenced records. It checks the title, formula, sequence, offsets, digit prefix and attribution. The data and adaptations are credited to the OEIS Foundation and contributors under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The author of the empirical predictions is Simon Plouffe. This is a 2025 family still marked empirical in the 2026 snapshot. The independent numerical check uses 52 leading digits at both 85 and 112 decimal digits of working precision.

The search screened 4,641 distinct entries from overlapping easy and combinatorics lists. A preliminary pass removed claimed, pending and solved entries, then checked for proof files in the local upstream tree. The records for [mse-104012](https://lefttosolve.com/p/mse-104012) and [mo-390413](https://lefttosolve.com/p/mo-390413) had no listed solution at inspection time. The listed state can change. No automated claims or external submissions were made.

The four local Left to Solve catalogs were screened by source identifier. No direct references were found to the 37 arXiv IDs, A403386 or the 342 target constant IDs. The pinned [upstream tree](https://github.com/LeftToSolve2/open-math-agents/tree/23706e414b68842922ef41e7ed186f6f23bfc6ed) had no matching proof file under those 342 target IDs. Six coefficient-sequence IDs did have proofs. The corresponding question texts for A001936, A002107, A006950, A030204, A079006 and A255257 concerned other properties. Search can miss equivalent formulations, other venues and later work.

### Source PDFs used for the 103 questions

The title and version refer to the PDF used. The author list for 2612.39905 includes Arda Utku from its title page. The spelling of Alaittin Kırtışoğlu in 2612.31272 also follows the title page. Card pages count from one including front matter. The search log in the delivery package records limited arXiv keyword queries for notes with answers or partial results. A title search does not establish priority.

| Paper | Cards | PDF SHA-256 |
|---|---:|---|
| [2612.01228v2](https://arxiv.org/pdf/2612.01228v2) | 2 | `9822aced55528fb83a4cb16438b7fbfcebf0a2c8fef43f28539e96d604b0fdae` |
| [2612.03228v1](https://arxiv.org/pdf/2612.03228v1) | 2 | `e7e1944dd5b59fe4b14994413351473c5d39735fd666e166dc378da9a3ce2b57` |
| [2612.05879v1](https://arxiv.org/pdf/2612.05879v1) | 5 | `76d9a5b76fb02e8ff28ece430cb2e650f038f1fb54fbfa6d87ff56290177b672` |
| [2612.13315v1](https://arxiv.org/pdf/2612.13315v1) | 1 | `1e88b4bbe1402dcd864c92765b0fce80bc1812055cdc763c232014cceba4e2e7` |
| [2612.13484v1](https://arxiv.org/pdf/2612.13484v1) | 1 | `6ecf849dd19348e0b9bfeff85644f3488fdaae41e756070a1c9f5f9a957c99fe` |
| [2612.14788v1](https://arxiv.org/pdf/2612.14788v1) | 1 | `6526a498452d6a86ab51c6c5b9f180906986d69e7dfb93745285f65a691670d7` |
| [2612.15624v1](https://arxiv.org/pdf/2612.15624v1) | 2 | `365ad06af196c849821e9bb6c74f43102ed3470c0324c7c9fff3d07ff5fa514d` |
| [2612.19116v2](https://arxiv.org/pdf/2612.19116v2) | 3 | `cf0196be23002d1e7be54c0decdca9f35beb269110d1df163873a4a9f654c697` |
| [2612.19942v2](https://arxiv.org/pdf/2612.19942v2) | 1 | `5b21c9142131ff9d7fd578d23f45d70fe028a482407618ba406975ecfdd492a7` |
| [2612.22879v1](https://arxiv.org/pdf/2612.22879v1) | 2 | `e6dd16bbb06275983f8be32084e3ac9e5b789b61188f10bbdc374fc8d1eaf4de` |
| [2612.24754v2](https://arxiv.org/pdf/2612.24754v2) | 1 | `e68bc9cfec004a2bbf821863d46d1a7d17d14f922585566c9f926fa85df73f64` |
| [2612.25513v1](https://arxiv.org/pdf/2612.25513v1) | 2 | `93f62ed0d8a5b8bea3cd45830a11d5ba9947562d62d4536182fe1130e3372fea` |
| [2612.26975v2](https://arxiv.org/pdf/2612.26975v2) | 1 | `b07782c6fab9a9e2c123ebad64d9fb02a6b8d994ff4d6d57b461fe45a18c2650` |
| [2612.29991v1](https://arxiv.org/pdf/2612.29991v1) | 3 | `589ad6074fd9152cd8419a4e8d43c589b6d82cd901a800bcabdb20e434d8af55` |
| [2612.30869v1](https://arxiv.org/pdf/2612.30869v1) | 6 | `d2b38d1f7849c206f747b9d8e62de2eb811672cee9e9a793757d2b8298e6b00a` |
| [2612.31246v1](https://arxiv.org/pdf/2612.31246v1) | 1 | `d8b479b653ba245da00f53571e0266cb8371a5f74abf9b28d66d4e5d3ce91d82` |
| [2612.31272v1](https://arxiv.org/pdf/2612.31272v1) | 2 | `9c1b57f9529b9865c5de895b2674e468e74fa6a07930273a3b9fd0fca6e224c1` |
| [2612.31388v1](https://arxiv.org/pdf/2612.31388v1) | 3 | `b9e778958992663683c134e1e5aa35d814733fc3bd81613f05abea1b2547d949` |
| [2612.31391v1](https://arxiv.org/pdf/2612.31391v1) | 2 | `73aa9fb5de686a1d6d98532fdcb095a66616e4603ff50c933e5f1b71f3bb9f43` |
| [2612.31667v1](https://arxiv.org/pdf/2612.31667v1) | 1 | `1f2f2817cdb77e264f4d626bf8810af144ccee5cd6be401438f92717d631a5d9` |
| [2612.31793v1](https://arxiv.org/pdf/2612.31793v1) | 2 | `87b0ce5f1f71cc44f8bd6b31f287e15bd11f4b2cf2c9c65c1f850b01da14a301` |
| [2612.32287v1](https://arxiv.org/pdf/2612.32287v1) | 5 | `12d8ba0315c571caa9906bdf7141c272dfde3d8c0d4b393089179aebd116d63f` |
| [2612.33204v1](https://arxiv.org/pdf/2612.33204v1) | 24 | `cec7f2c39cde30e26e4e478f60ca1765a20f348648d7c84cb0f11b8a10e8c7d1` |
| [2612.33736v1](https://arxiv.org/pdf/2612.33736v1) | 3 | `a2389b723642c9310cfc12e3e920cbeece1cdbd70c17d0e41ef0c32b705a1900` |
| [2612.35150v2](https://arxiv.org/pdf/2612.35150v2) | 3 | `d7fbc6437558f1992e6cdf78d51af662ce78340ffb9bf1a43c298a8ed30b63df` |
| [2612.35698v1](https://arxiv.org/pdf/2612.35698v1) | 1 | `5e9881e2d01bcfe50c81bff04ab05d5d52dbaf271aee3f3e7a0d073f95249b65` |
| [2612.35793v1](https://arxiv.org/pdf/2612.35793v1) | 2 | `271d30a59baf82816470cd65ea0d6e951937a6a422e54cc59665549c13cc7fce` |
| [2612.35806v1](https://arxiv.org/pdf/2612.35806v1) | 5 | `59142654067b97b10c490f2ae4c88004214efa8f80104ffeefc0e416060f2374` |
| [2612.36828v1](https://arxiv.org/pdf/2612.36828v1) | 1 | `2c648140465b9ff5f10000e9b7b370929abcf3cca502b27e60468687125f68d7` |
| [2612.37639v1](https://arxiv.org/pdf/2612.37639v1) | 2 | `e46132885b1feda9078ce774f7743413048c9897586b6ebc8b60b37f86391960` |
| [2612.37885v1](https://arxiv.org/pdf/2612.37885v1) | 1 | `b6e8075d52cca03bac12b561d3b7a3965d0bd577997bb03cf03de0445fae40a3` |
| [2612.39016v1](https://arxiv.org/pdf/2612.39016v1) | 1 | `6cf07e541ac36b1d7ada8437d9e1271629b51ec0ede73edb2fff31fc0159aca7` |
| [2612.39530v1](https://arxiv.org/pdf/2612.39530v1) | 1 | `6ff1e16d5f02faf22580e52d3ec0cb1c700872163ce03e873220bd44f0e3add3` |
| [2612.39905v1](https://arxiv.org/pdf/2612.39905v1) | 2 | `292831dda6277a3576b0b5f22b1ad68a0b4f0bab54fc4e123ff224fe65cd97b5` |
| [2612.39958v1](https://arxiv.org/pdf/2612.39958v1) | 3 | `c3482f3ccd6b254fb9488781e6a5452b5c326fabff5abc25331ac7f7e09295ef` |
| [2612.41305v1](https://arxiv.org/pdf/2612.41305v1) | 3 | `84deae64d6c7cb6811c051139387dd674167ee3713dedcbd38d33cc681c324b1` |
| [2612.41364v1](https://arxiv.org/pdf/2612.41364v1) | 2 | `4bc135a43f5f417b19adfea583d6c0896368d5955948db784838416da9063186` |

## Earlier 100-question selection

The second selection contains 100 distinct questions from 47 arXiv papers. The 28 new notes give proposed answers to 18 questions and partial results on 15. The other 67 remain open in this project. Some notes address more than one question. Eleven earlier notes are available separately in the reader.

An answer is a written argument for the specified question under its hypotheses. The classification is an editorial judgment. Formal verification covers the individual statements in the Lean files. The correspondence between those statements and a paper, the written arguments, and research priority all remain subject to independent review.

### Reproduction of the earlier selection

With Lean 4.37.1 on the path and Python 3.10 or later, run `python3 scripts/check_research.py` from the project root. To check just one folder, append its slug. The runner uses temporary directories for local Lean imports, treats warnings as errors and inspects the declared axiom reports. The only permitted dependencies in those reports are propext, Classical.choice and Quot.sound. The 39 notes contain 42 Lean sources and 158 axiom reports. There is a separate Python check in each folder and four supplementary test files in `scripts/checks`. Some checks use exhaustive enumeration and take longer than others.

To regenerate the offline reader, install Pandoc with MathML support and run `python3 scripts/build_research.py`. The HTML embeds the full texts of all 124 source and verification files. All diagrams, searches, filters and code downloads work without a network connection. The original paper links require network access.

### Source review for the earlier selection

Each question links to a versioned PDF and a physical PDF page. The table records the exact paper version checked, a digest of the PDF used for that check and a topical search query. The search looked for follow-up work in arXiv title, author and abstract metadata ordered by announcement, using up to 50 matches per query. Each query returned its source. It is possible to miss independent work, preprints under a different name and results outside arXiv. In particular, [arXiv:2612.39719](https://arxiv.org/abs/2612.39719) proves Conjecture 6.1 of the overpartition paper. The packet involution here addresses the separate question after that conjecture.

The four Left to Solve catalog files at [23706e4](https://github.com/lefttosolve2/open-math-agents/tree/23706e414b68842922ef41e7ed186f6f23bfc6ed/data) contain 62,954 rows in total. A search by arXiv identifier and normalized paper title found no direct match to these 47 sources. This does not rule out equivalent formulations. No upstream submission or acceptance is claimed.

| Version | Questions | Search terms | SHA-256 of source PDF |
| --- | ---: | --- | --- |
| [2612.29453v1](https://arxiv.org/pdf/2612.29453v1) | 1 | "pure threshold words" | `05537acc39d6988bdbe4a241249bc890004da454fb83027551ee8508ffc83e03` |
| [2612.29788v1](https://arxiv.org/pdf/2612.29788v1) | 1 | Rajchgot | `ccfae3c828d077de8ea35dbfb3c01acf2679657791f641ba52cfda5e47c91d83` |
| [2612.29990v1](https://arxiv.org/pdf/2612.29990v1) | 3 | "cycle-avoidance" | `ae9ab022e11cba5f06e013be9531d0198e764687cf5d11953a09cb3cbd5d2df1` |
| [2612.30438v1](https://arxiv.org/pdf/2612.30438v1) | 3 | "tiling probabilities" | `5e2aedee21487d65a9ccadb264d8944caac8d4bab50f1bd491c439dc0767908a` |
| [2612.30858v1](https://arxiv.org/pdf/2612.30858v1) | 1 | "missing integers" AND "overpartition" | `625ed82f64c28c2aba7ccb09f13e2a58a20797f52df884fc314a32d885f89889` |
| [2612.31624v2](https://arxiv.org/pdf/2612.31624v2) | 8 | "output-preserving" | `a85b1ef44d31ee8073ff2d42c4f6d25757d8b3fed20f126d9e60d38912bd1701` |
| [2612.31679v2](https://arxiv.org/pdf/2612.31679v2) | 1 | "Isomorphic subtrees in the tree of" | `13e2c242a98fc0717f7c5e69de0ab6eb38e0e49acc6c4b803e104728f46461d1` |
| [2612.31793v1](https://arxiv.org/pdf/2612.31793v1) | 3 | LinkStones | `87b0ce5f1f71cc44f8bd6b31f287e15bd11f4b2cf2c9c65c1f850b01da14a301` |
| [2612.32412v3](https://arxiv.org/pdf/2612.32412v3) | 9 | "total acquisition" | `50222021e28bfb5cf129858b1fa4f77a9133236cad8900bc54262e1b249af787` |
| [2612.33132v1](https://arxiv.org/pdf/2612.33132v1) | 4 | "Mobile spans of graphs" | `7e99a97a065e6d2f3cba3ee5069d34c383101b95f0f290f89f556bc74e3d8134` |
| [2612.33204v1](https://arxiv.org/pdf/2612.33204v1) | 2 | "The Budgetary Hierarchy of Partizan Octal" | `cec7f2c39cde30e26e4e478f60ca1765a20f348648d7c84cb0f11b8a10e8c7d1` |
| [2612.33352v1](https://arxiv.org/pdf/2612.33352v1) | 3 | "Roman reinforcement" | `2574a3f35cd09328e6350b45db180cceb5f66e7cdd4c14818042cec63c712fa4` |
| [2612.33660v1](https://arxiv.org/pdf/2612.33660v1) | 2 | "Prouhet" AND "turn orders" | `7a40a0d7f4665eedc0d45bd3f4c0971424ca2114a715ceb570c4c7473492018b` |
| [2612.34065v1](https://arxiv.org/pdf/2612.34065v1) | 9 | "crossing-free partition" | `61f747ca51678fdf89fced048d4301a4189240063f571096eaa701ca910d9f85` |
| [2612.34732v1](https://arxiv.org/pdf/2612.34732v1) | 1 | "A Sharp Bound on the Palindromic" | `c4d225003a0531137736b291f419fbd7ce02f13e8f271127d6788db7e1fff2e7` |
| [2612.35538v1](https://arxiv.org/pdf/2612.35538v1) | 5 | "probabilistic metric dimension" | `a9badc613ea9cef40f0206a5159e0b0613bd28268286a4f94060583a4962a5f5` |
| [2612.35800v1](https://arxiv.org/pdf/2612.35800v1) | 2 | "list-color function thresholds" | `3778baf18bee9541f5f692b8e6d75a7edc5d3acfb6bff7f91bb1bc6fe80e3b8b` |
| [2612.35905v1](https://arxiv.org/pdf/2612.35905v1) | 3 | "The game of Cops and Attacking" | `b0ddbb1118d222710efad754bb1f5e98ef6e8fec5235db92cab4b864db149ee2` |
| [2612.36820v1](https://arxiv.org/pdf/2612.36820v1) | 2 | "Equality of Outcome and Grundy Periods" | `e12188b6a42ff370dd79eb627b022e91d40023371eed06bd4d5eaa99937391ec` |
| [2612.37543v1](https://arxiv.org/pdf/2612.37543v1) | 1 | "Lubell" AND "forbidden" | `87267cbde2498231968b799a07fc66b13f9ac3d799da206d4050a6426464f8f2` |
| [2612.37687v1](https://arxiv.org/pdf/2612.37687v1) | 1 | "pebbling" AND "Kneser" | `d7d10cab3349566eee8254dc5344136606b0fa8c95a8c28a9cf2e48f6a3d2eb8` |
| [2612.37690v2](https://arxiv.org/pdf/2612.37690v2) | 3 | "area and bounce" | `839577ee3e5a668ad62e29ad5657e470c45ecda45564e4b5e1577a647c34a36b` |
| [2612.37954v1](https://arxiv.org/pdf/2612.37954v1) | 1 | "Maximum number of spanning trees in" | `c99744acb74bc0f8a90f256cdbd553f8c73b4717d5e6251c5404d1ff0e00d38c` |
| [2612.37965v1](https://arxiv.org/pdf/2612.37965v1) | 1 | "Locally irregular coloring of some cubic" | `2cfbb04d577ca8840012ebccd23127db4ae45e157f86b06eab8b87beda03ecc2` |
| [2612.38048v1](https://arxiv.org/pdf/2612.38048v1) | 2 | "booby trap game" | `58ed9d5587ad58806104344fae01ea01cde55e8e054220a3c76a0690d5f987e3` |
| [2612.38078v1](https://arxiv.org/pdf/2612.38078v1) | 1 | "A Combinatorial Realisation of a Gamma" | `971622fb6f9b0ddc9848113f70dad70ea1a1afc71f02b304cc022448dd0d450d` |
| [2612.38967v1](https://arxiv.org/pdf/2612.38967v1) | 1 | "Rainbow Independent Sets in Cycles and" | `26ac953c6fefc5e05d0a3214aaaa11f24f4ee471e38810856a6b00039d5dccbd` |
| [2612.39064v1](https://arxiv.org/pdf/2612.39064v1) | 1 | "Nordhaus Gaddum type problems for the" | `bd3eb2aa3c74023d9981b0db411730a690ab0df747c7f8f9c7dd2563d50475ea` |
| [2612.39172v1](https://arxiv.org/pdf/2612.39172v1) | 1 | "Representing numbers as sums and products" | `e5e0ba842c7870d9900ea76ad8c7b3a89c63833b10c1e408e80ad57ccacd79ba` |
| [2612.39302v1](https://arxiv.org/pdf/2612.39302v1) | 2 | "graph-supported permutations" | `dccc1b8765d59aa923e0a277e35e29443e14b1258038069c1feb7df08d4556ed` |
| [2612.39501v1](https://arxiv.org/pdf/2612.39501v1) | 1 | "Connectivity and planarity in uniquely hamiltonian" | `35fc7ff3901e0203ed0149e4b984d72d3cea50e2b717f24f0779e8ddbbfe6491` |
| [2612.39908v1](https://arxiv.org/pdf/2612.39908v1) | 1 | "fault-tolerant power domination" | `d09dec65eeb1753de338f1d764ab72d1aab490a15d199a8e4daca66d9b13988b` |
| [2612.40025v1](https://arxiv.org/pdf/2612.40025v1) | 1 | "Wild matching Ramsey numbers" | `1fd6e90b3c209633fe6e2ba4c4788162b2a31728f383e325196458c24c50e42b` |
| [2612.40225v1](https://arxiv.org/pdf/2612.40225v1) | 1 | "The maximum oriented diameter of bridgeless" | `dd7ecd49e8ad1dda2fc6cf8d39fac522eb8592ed9980b5cfb0b324ff462202d6` |
| [2612.40327v1](https://arxiv.org/pdf/2612.40327v1) | 3 | "Alternating Tverberg partitions with tolerance" | `1da2d46a461f231e0a1461157568389f87bcd8c2d9e25a6e8b102b821f839ed4` |
| [2612.40351v1](https://arxiv.org/pdf/2612.40351v1) | 2 | "entropy bounds for permanents" | `85ae7644aa5fe57e899750de3f49336f7208d0df8479c70fb6ae08866e280bc8` |
| [2612.40405v1](https://arxiv.org/pdf/2612.40405v1) | 2 | "graded dimensions of Specht" | `b8488090ebc7a825d05485bfc75985ceb7a3f5d0bd810b9d73e9f4db1212d750` |
| [2612.40591v1](https://arxiv.org/pdf/2612.40591v1) | 1 | "simple perfect squared rectangles" | `8a459c2c8f484cd2fddc30e6bd16d18de3354e59330a077c4c6564759b9feea1` |
| [2612.40746v1](https://arxiv.org/pdf/2612.40746v1) | 1 | "Simple cubic graphs without connected s" | `3685b25b574fed700678566e142a818779260febcc0c7ca250897908330c5ead` |
| [2612.40751v1](https://arxiv.org/pdf/2612.40751v1) | 1 | "Unbounded number of boundary points in" | `140505968caa46b2e374da4f1d70faa2de2f52d08c8b1421d89d3c020aa26581` |
| [2612.40931v1](https://arxiv.org/pdf/2612.40931v1) | 2 | "pendant extensions" | `ac4c79ed75a9cc225133e25b88ddb73746c714675b142274046ec0359cf57986` |
| [2612.40963v1](https://arxiv.org/pdf/2612.40963v1) | 1 | "bootstrap percolation" AND "hypercube" | `5d0aa32bbbcb027e2245b8fe3b987ed2f4c2c003d07f864e44ebefc32855f6f8` |
| [2612.41025v1](https://arxiv.org/pdf/2612.41025v1) | 1 | "property of tree minors" | `39d1988a448c5887be6034978c7a5dba16060522c02a44d4b84c4b23af4ec746` |
| [2612.41061v1](https://arxiv.org/pdf/2612.41061v1) | 1 | "Monochromatic degenerate triangles in the max" | `dd06bab9a980976e046464203037088fdf4e0b7cebdf45b8e5610340a74c9f05` |
| [2612.41223v1](https://arxiv.org/pdf/2612.41223v1) | 1 | "Subcubic spanning trees with a prescribed" | `6208d58c07cc0be9acf37cb178b8bb9d5e46aabc54bd76e4667ee87d54e42f7a` |
| [2612.41240v1](https://arxiv.org/pdf/2612.41240v1) | 1 | "blocking universes" | `884875042443f456be6a242734eeef25e94ab90aa7e573a18eef140fb693cc44` |
| [2612.41321v1](https://arxiv.org/pdf/2612.41321v1) | 1 | "On graphs with maximum total k" | `3cc9309b6c5205f3f47d3c353e6a5ac3c056cdd0a43c238c3ab4f8cc706a17eb` |
