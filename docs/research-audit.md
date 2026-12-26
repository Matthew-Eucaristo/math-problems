# Research audit · 26 December 2026

The second selection contains 100 distinct questions from 47 arXiv papers. The 28 new notes give proposed answers to 18 questions and partial results on 15. The other 67 remain open in this project. Some notes address more than one question. Eleven earlier notes are available separately in the reader.

An answer is a written argument for the specified question under its hypotheses. The classification is an editorial judgment. Formal verification covers the individual statements in the Lean files. The correspondence between those statements and a paper, the written arguments, and research priority all remain subject to independent review.

## Reproduction

With Lean 4.37.1 on the path and Python 3.10 or later, run `python3 scripts/check_research.py` from the project root. To check just one folder, append its slug. The runner uses temporary directories for local Lean imports, treats warnings as errors and inspects the declared axiom reports. The only permitted dependencies in those reports are propext, Classical.choice and Quot.sound. The 39 notes contain 42 Lean sources and 158 axiom reports. There is a separate Python check in each folder and four supplementary test files in `scripts/checks`. Some checks use exhaustive enumeration and take longer than others.

To regenerate the offline reader, install Pandoc with MathML support and run `python3 scripts/build_research.py`. The HTML embeds the full texts of all 124 source and verification files. All diagrams, searches, filters and code downloads work without a network connection. The original paper links require network access.

## Source review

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
