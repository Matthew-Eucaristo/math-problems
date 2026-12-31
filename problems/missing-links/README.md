# A wiring rule within one unit of optimal algebraic connectivity

**Q432 · partial answer to [Popat and Kırgız, Remark 3.2, p. 8](https://arxiv.org/pdf/2612.25508v1#page=8).** This is [reading lead L225](https://matthew-eucaristo.github.io/math-problems/leads.html#L225). Two complete networks have sizes $2\le m\le n$. Keep exactly $mn-r$ cross-links, where $m+n\le r\le mn$. How large can the second-smallest Laplacian eigenvalue be?

We give a construction with **additive error strictly below one** for every such budget, a computable tighter certificate, and exact optima when the smaller side has size two or when two divisibility tests pass. General exact optimization remains open here. The unit refers to unweighted Laplacian eigenvalues. A small additive gap can still be significant for a weakly connected network.

## Result

Use the paper's reduction. Let $D$ be the bipartite graph of missing links. Then the desired eigenvalue is $m+n-\mu(D)$, with $\mu$ the largest Laplacian eigenvalue. Indeed the two Laplacians sum to $(m+n)I$ on the subspace perpendicular to the all-ones vector. Changing signs on one shore shows that $\mu$ is also the largest eigenvalue of the signless Laplacian, degree matrix plus adjacency matrix.

Think of missing links as marks in an $m$ by $n$ array. Put
$$
 r=bn+t,\quad 0\le t<n,\quad \ell=n-t,\quad A=r/m,\quad h=t(b+1)/m.
$$
Give $t$ high columns $b+1$ marks each and the other $\ell$ low columns $b$ each. Here $h$ is the mean number of marks per row in the high columns. Define
$$
 Z(a,w)=\frac{a+1+\sqrt{(a-1)^2+4w}}{2},\qquad z=Z(A,h).
$$
For the row assignment below let $d_i$ be row totals and $w_i$ the counts in high columns. Write
$$
 L=b+z,\qquad U=b+\max_i Z(d_i,w_i).
$$
Then
$$
 m+n-U\ \le\ \lambda_2(\text{construction})\ \le\ \Phi_{m,n}(mn-r)\
 \le\ m+n-L,\qquad U-L<1 .
$$
If $m$ divides both $r$ and $t(b+1)$, we get $U=L$. This can hold even when the column sizes differ.

## Why no design can beat the certificate

For any missing graph let $c_j$ be its column degrees. For $\lambda>\max_j c_j$, evaluate the quadratic form of the signless Laplacian minus $\lambda I$ at row coordinates one and column coordinates $c_j/(\lambda-c_j)$. The value is
$$
 \lambda\left(\sum_j\frac{c_j}{\lambda-c_j}-m\right).
$$
At $\lambda=L$ the sum is at least the value for the two consecutive degrees $b,b+1$. This follows from strict convexity by transferring units from a larger to a smaller degree whenever they differ by at least two. The balanced sum divided by $m$ is
$$
 \frac{A-h}{z}+\frac{h}{z-1}=1,
$$
by $z=A+h/(z-1)$. Here $A\ge 1+n/m\ge2$. Thus $\mu\ge L$. If any $c_j\ge L$ the same conclusion follows from the corresponding diagonal entry.

For the constructed graph, at $\lambda=U$ the same positive vector satisfies the eigenvalue equation on columns and the componentwise upper inequality on rows, since
$$
 \frac{d_i-w_i}{U-b}+\frac{w_i}{U-b-1}\le1.
$$
Every column degree is positive. Diagonal scaling by the vector gives a matrix of row sums at most $U$, hence $\mu\le U$.

## Assigning the rows

Write $A=q+f$ and $h=H+u$ with integral floors $q,H$ and fractional parts $f,u$. Give the first $mf$ rows total $q+1$, the others $q$. Exactly $mu$ rows must receive $H+1$ high marks, the rest $H$.

* If $q=H$, give those extra high marks to the first $mu$ rows. This works because $u\le f$.
* If $q-H=\ell$, also use the first $mu$ rows. Here $u\ge f$ because $A-h\le\ell$.
* Otherwise give the extra high marks to the **last** $mu$ rows, favoring smaller row totals.

All counts are integers. We have $0\le w_i\le t$ by rounding and $0\le d_i-w_i\le\ell$ by the two boundary rules. To realize the high marks, list the row labels in order, repeating each $w_i$ times. Send successive labels cyclically through the $t$ columns. Each gets $b+1$ marks, and a run cannot revisit a column. Skip the empty group when $t=0$. Repeat independently for low columns with multiplicities $d_i-w_i$. This uses linear work in the number of missing links plus the two side lengths.

## Why the gap is strictly below one

It suffices to show $d_i+w_i/z<z+1$, by the defining quadratic of $Z$. If $d_i\le A$, the left side is at most $A+(h+1)/z\le z+1/z<z+1$. For the remaining rows $d_i=A+1-f$ with $f>0$. The assertion reduces to
$$
 w_i-h < fz+\frac{h}{z-1}.
$$
Only rows rounded up in both counts need attention. Since $0\le h\le A$, we have $z\le A+1$, so $h/(z-1)\ge h/A$.

* In the interior case two upward roundings in the same row require $u+f>1$. Hence $w_i-h=1-u<f$.
* If $q=H$, then $h\ge A-f$, and $fz+h/A>1$.
* If $q-H=\ell$, then $u=f+\ell(1-b/m)$. Here $b<m$ since rounding the high count up requires a nonempty high group. Thus $u\ge\ell/m\ge\ell/n\ge \ell b/r=1-h/A$. This gives the desired strict inequality.

The test uses a real bound on the optimum and an explicit graph. It does not assume the true minimizer has balanced degrees.

## All budgets for a two-vertex shore

Take $m=2$. If a column is empty, move one mark from a double column to that empty column while keeping its row label. A double column exists since $r>n$. This cannot increase $\mu$. To see it, eliminate the column coordinates at any $\lambda>2$. With $B$ the mark matrix, the signless Laplacian is at most $\lambda I$ exactly when
$$
 M(\lambda)=\operatorname{diag}(d_i)+B\operatorname{diag}((\lambda-c_j)^{-1})B^T
$$
has largest eigenvalue at most $\lambda$, by completing squares. The move leaves the degree diagonal unchanged and replaces the two-by-two all-ones matrix divided by $\lambda-2$ with $I/(\lambda-1)$. This decreases the entries, sufficient by the nonnegative Rayleigh maximizer.

Once no column is empty, $s=r-n$ columns are double. Split the remaining $2n-r$ single columns into groups of sizes $a,b'$ on the two rows. The matrix has the form
$$
 sI+\frac{s}{\lambda-2}\mathbf 1\mathbf 1^T+
 \frac{\lambda}{\lambda-1}\operatorname{diag}(a,b').
$$
Its trace and off-diagonal entry are fixed. Its larger eigenvalue is minimized by minimizing the diagonal difference, so split the singles as evenly as possible. This holds at every $\lambda>2$, proving optimality of the construction. The optimal $\mu$ is the unique $\lambda>2$ where the larger eigenvalue equals $\lambda$, by monotonicity and $s>0$. Thus the exact answer can be evaluated using a matrix of order two.

## Use and checks

Run `python3 -IB plan.py 4 7 14` to choose the retained links between two cliques of sizes 4 and 7 when 14 links must be absent. Here the guaranteed connectivity is at least 5 and no wiring can exceed 5.5. The script reports a rational enclosure for the optimum. For two rows it also uses the exact two-by-two test.

Run `python3 -IB verify.py` next to `plan.py`. It checks the construction across side lengths and budgets, uses integer comparisons for the strict gap, and tests small instances by independent full-matrix semidefinite comparisons. The finite tests supplement the proof.
