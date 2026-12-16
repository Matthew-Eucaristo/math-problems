# Nontrivially and Strongly Degree-Forcing Graphs for Abelian Cayley Hosts (`arXiv:2611.38617`)

Complete analytic resolution of **both parts of Problem 3** of Rigobert Fokam Souop and Laurent Bitjoka, *Degree deficiency, rigidity and a spectral obstruction for induced embeddings into abelian Cayley graphs* ([arXiv:2611.38617](https://arxiv.org/abs/2611.38617), November 2026).

## Main Results

Following `arXiv:2611.38617`, call a graph $F$ **nontrivially degree-forcing at level $d$** if $\Delta(F) \le d$ and there exists $N$ such that no connected graph $G$ on at least $N$ vertices containing an induced copy of $F$ admits an abelian Cayley host of degree $d$. Call $F$ **strongly degree-forcing at level $d$** if, in addition, $F$ itself *does* admit a finite abelian Cayley host of degree $d$ (so the obstruction is genuinely asymptotic, not merely $r_{\mathrm{ab}}(F) > d$).

Problem 3 of `arXiv:2611.38617` asks:
1. Which graphs are nontrivially degree-forcing at some level above $\Delta(F) + 2$?
2. Is there, for every $d \ge 3$, a graph of maximum degree at most $d$ that is nontrivially degree-forcing at level $d$?

We prove:

1. **Theorem 1 (Every $d \ge 3$, elementary vertex-transitivity obstruction):** For every $d \ge 3$, the graph $K_{d+1} - e$ has $\Delta(K_{d+1} - e) = d$ and admits **no** $d$-regular vertex-transitive supergraph (hence no abelian Cayley host of degree $d$ at all). Thus $K_{d+1} - e$ is nontrivially degree-forcing at level $d$ for every $d \ge 3$ (with $N = d + 1$).
2. **Theorem 2 (Arbitrarily large gap $d - \Delta(F) \to \infty$ above $\Delta(F) + 2$):** Every graph $F$ with $r_{\mathrm{ab}}(F) > d \ge \Delta(F)$ is nontrivially degree-forcing at level $d$. In particular, by the commuting-square obstruction (Corollary `cor:C4free` of `arXiv:2611.38617`), every $k$-regular $C_4$-free graph $F$ with $k \ge 5$ (which exists for every $k \ge 3$) is nontrivially degree-forcing at every level $d \le 2k - 2$ (odd $k$) or $d \le 2k - 3$ (even $k$), achieving $d - \Delta(F) = k - 2 \to \infty$ (odd $k$) and $k - 3 \to \infty$ (even $k$) arbitrarily far above $\Delta(F) + 2$.
3. **Theorem 3 (Strong degree-forcing for every $d \ge 4$):** For every $d \ge 4$, there exists a connected graph $F_d$ on $d + 1$ vertices with $\Delta(F_d) = d$ that **does** admit a finite $d$-regular abelian Cayley host, yet has a **unique** connected $d$-regular vertex-transitive supergraph:
   - For every even $d = 2m \ge 4$, $F_d = K_1 + (K_d - M)$ has unique connected $d$-regular vertex-transitive supergraph $K_{d+2} - M = \mathrm{Cay}(\mathbb{Z}_{d+2}, \mathbb{Z}_{d+2} \setminus \{0, m+1\})$ (forcing $|V(G)| \le d + 2$).
   - For every $d \ge 5$ (both odd and even), $F_d' = K_1 + \overline{P_d}$ has unique connected $d$-regular vertex-transitive supergraph $\overline{C_{d+3}} = \mathrm{Cay}(\mathbb{Z}_{d+3}, \mathbb{Z}_{d+3} \setminus \{0, \pm 1\})$ (forcing $|V(G)| \le d + 3$).

## What Remains Open

- A complete structural characterization of all graphs that are *strongly* degree-forcing at some level $d > \Delta(F) + 2$ (where $F$ itself admits a finite abelian Cayley host of degree $d$, yet no arbitrarily large connected supergraph of $F$ does).

## Proof vs. Computation

- **Analytic proofs** of Theorems 1–3 are completely self-contained in [`proof.tex`](proof.tex).
- **Computational verification** in [`verify.py`](verify.py) and [`test_verify.py`](test_verify.py) independently checks:
  - exact neighborhood edge-count contradiction for $K_{d+1} - e$ ($3 \le d \le 20$);
  - exhaustive search over all finite abelian groups of order $\le 24$ confirming $K_6 - M$ is the unique connected $4$-regular abelian Cayley host of $F_4 = K_1 + C_4$, and $\overline{C_8}$ is the unique connected $5$-regular abelian Cayley host of $F_5' = K_1 + \overline{P_5}$;
  - explicit abelian Cayley embeddings $F_d \hookrightarrow K_{d+2} - M$ (even $4 \le d \le 20$) and $F_d' \hookrightarrow \overline{C_{d+3}}$ ($5 \le d \le 20$), plus incidence graphs of projective planes $\mathrm{PG}(2, q)$ ($q \in \{4, 5, 7, 8\}$) witnessing Theorem 2 with $d - \Delta(F) > 2$.

## Running Verification

```bash
python3 -W error verify.py
python3 -W error -m unittest -v test_verify.py
```
