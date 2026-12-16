# Exact Abelian Cayley Hosts of Double Stars (`arXiv:2611.38607`)

Complete analytic resolution of **Problem 1** of Rigobert Fokam Souop and Laurent Bitjoka, *Minimum abelian Cayley hosts: complete multipartite graphs, double stars, and a lower bound for the tree problem of Babai and Sós* ([arXiv:2611.38607](https://arxiv.org/abs/2611.38607), November 2026).

## Main Results

For positive integers $a, b \ge 1$, let $D_{a,b}$ be the double star formed from an edge $xy$ by attaching $a$ leaves to $x$ and $b$ leaves to $y$, and let $\eta(G)$ denote the minimum order of a finite abelian group admitting a Cayley graph that contains $G$ as an induced subgraph.

In `arXiv:2611.38607`, Fokam Souop and Bitjoka prove the upper bound
$$f(a,b) = \min\bigl(3(a+b) - \gcd(a,b),\; 5\max(a,b)\bigr),$$
its monotone upper envelope
$$U(a,b) = \min\{f(A,B) : A \ge a,\; B \ge b\},$$
and the rounded Kneser lower bound
$$L_*(a,b) = \min_{1 \le h \le a+b-1} F_h(a,b), \qquad F_h(a,b) = h\left(2\left\lceil \frac{a+b}{h}\right\rceil - 1 + \left\lceil \frac{a}{h}\right\rceil + \left\lceil \frac{b}{h}\right\rceil\right),$$
establishing $L_*(a,b) \le \eta(D_{a,b}) \le U(a,b)$ for all $a, b \ge 1$ and verifying $L_*(a,b) = U(a,b)$ by finite computation for $1 \le b \le a \le 150$. Problem 1 asks whether $L_*(a,b) = U(a,b)$ holds for all positive integers $a, b$.

We prove:

1. **Theorem 1 (Complete resolution of Problem 1):** For **all** positive integers $a, b \ge 1$,
   $$L_*(a,b) = \eta(D_{a,b}) = U(a,b).$$
   Moreover, every minimizer $h$ of $F_h(a,b)$ satisfies $\lceil (a+b)/h \rceil = \lceil a/h \rceil + \lceil b/h \rceil$, so $L_*(a,b)$ is realized by the direct cyclic/product host of $D_{ph, qh}$ with $p = \lceil a/h \rceil$, $q = \lceil b/h \rceil$.
2. **Theorem 2 ($O(\sqrt{a+b})$ evaluation):** $L_*(a,b)$ can be computed in $O(\sqrt{a+b})$ arithmetic operations by iterating only over the $O(\sqrt{a+b})$ breakpoint intervals where $\lceil a/h \rceil$, $\lceil b/h \rceil$, and $\lceil (a+b)/h \rceil$ are constant.
3. **Theorem 3 (Unbounded strictness of the envelope):** The gap $f(a,b) - \eta(D_{a,b})$ is unbounded. Specifically, for every integer $h \ge 4$, setting $a = 3h - 1$ and $b = 2h - 1$ gives $\gcd(a,b) = 1$, $f(a,b) = 15h - 7$, while $(A,B) = (3h, 2h)$ yields $\eta(D_{a,b}) \le 14h$, hence
   $$f(a,b) - \eta(D_{a,b}) \ge h - 7 \to \infty.$$

## Proof vs. Computation

- **Analytic proofs** of Theorems 1–3 are completely self-contained in [`proof.tex`](proof.tex).
- **Computational verification** in [`verify.py`](verify.py) and [`test_verify.py`](test_verify.py) independently checks:
  - exact equality $L_*(a,b) = L_*^{\mathrm{fast}}(a,b)$ and the Case-1 minimizer condition $\lceil(a+b)/h\rceil = \lceil a/h\rceil + \lceil b/h\rceil$ for all $1 \le b \le a \le 200$ (20,100 pairs);
  - direct $L_*(a,b) = U(a,b)$ on all $1 \le b \le a \le 60$ (1,830 pairs);
  - the unbounded-gap family $(a, b) = (3h - 1, 2h - 1)$ for $4 \le h \le 500$ and large instances up to $10^7$.

## Running Verification

```bash
python3 -W error verify.py
python3 -W error -m unittest -v test_verify.py
```
