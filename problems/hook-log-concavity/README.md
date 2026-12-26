# Log-concavity for hooks by splitting two samples

**Proposed result.** The hook assertion of [Hwang, Jang, Oh and Oh, Conjecture 2(2)](https://arxiv.org/pdf/2612.40405v1#page=3) holds for every $e\ge3$. We prove a more general counting inequality. The distinguished two-row assertion and the conjecture for arbitrary shapes at $e=2$ remain unresolved here.

## The sampling theorem

Take $A$ labeled zeros, $B$ labeled negatives of value $-1$ and $C$ labeled positives of value $1$. Suppose $A\ge\max(B,C)$. For any fixed sample size $0\le n\le A+B+C$, let $h_j$ count subsets of size $n$ and sum $j$.

**Theorem.** The nonzero $h_j$ occupy an integer interval and $h_j^2\ge h_{j-1}h_{j+1}$.

For the support, arrange the population in increasing order. Starting with its first $n$ positions, slide chosen positions to the right, one vacant step at a time, until reaching the last $n$. Consecutive population values differ by at most one. Thus every intervening sum occurs.

For example, with two of each value and $n=2$ the row is $1,4,5,4,1$. The five central choices are the pair of zeros and four opposite-sign pairs. Pairs of samples with **no** zeros give a gap at the odd sums. The inequality requires us to account for the zeros as well.

### Why this gives the hook result

For a hook $(m+1,1^n)$ put $M=m+n$. [Theorem 5.10](https://arxiv.org/pdf/2612.40405v1#page=37) expresses the shifted cograded dimension as
$$
[z^n](1+z)^A(1+zq^{-1})^B(1+zq)^C,\quad
B=\lfloor(M+1)/e\rfloor,\quad C=\lfloor M/e\rfloor,\quad A=M-B-C.
$$
For $e\ge3$ write $M=eC+s$. If $s<e-1$, then $B=C$ and $A=(e-2)C+s\ge B$. Otherwise $B=C+1$ and $A=(e-2)(C+1)\ge B$. Thus the theorem applies. The shift in [equation (3.8)](https://arxiv.org/pdf/2612.40405v1#page=19) leaves the inequalities unchanged. By [Lemma 2.6](https://arxiv.org/pdf/2612.40405v1#page=13), the cograded and graded dimensions correspond under transposition and inversion of $q$. Transposition preserves the family of hooks, and reversing a coefficient sequence preserves log-concavity.

## Count the excess of central pairs

Fix $n,j$. Count ordered pairs of size-$n$ samples with total sum $2j$. Give a pair score $+1$ for sums $(j,j)$, score $-1$ for $(j+1,j-1)$ and zero otherwise. The total score is exactly the desired difference.

Classify each item as used twice, once or never. After fixing these three sets in each color, suppose the numbers used once are $p$ positives, $q$ negatives and $2r$ zeros. The nonzero total has even parity, so $p,q$ have the same parity, and the number of single zeros is indeed even. To give the samples equal size we split the singles in half. Doubled items cancel in both differences.

Write $D(p,q,r)$ for the score summed over these splits. We need the following facts. Put
$$
K=\binom p{\lfloor p/2\rfloor}\binom q{\lfloor q/2\rfloor}.
$$

| Parity of $p,q$ | $D/K$ at $r=0$ | $D/K$ at $r=1$ | $D/K$ at $r=2$ | All $r\ge1$ |
| --- | ---: | ---: | ---: | ---: |
| Both even | $1$ | $2/(p+2)+2/(q+2)$ | nonnegative | nonnegative |
| Both odd | $-1$ | $0$ | $4/(p+3)+4/(q+3)$ | nonnegative |

**Proof of the signs.** Average over two independent angles $x,y$ uniform modulo $2\pi$. Put
$$
P=(2\cos(x+y))^p(2\cos(x-y))^q(2\cos x)^{2r}.
$$
Writing $2\cos v=e^{iv}+e^{-iv}$ assigns each single item to one sample or the other. The frequency of $x$ records the size difference, that of $y$ the sum difference. Swapping samples pairs the frequencies $2$ and $-2$ at size difference zero. Consequently $D$ is the average of $(1-\cos(2y))P$. Even $p,q$ give a nonnegative integrand.

For odd $p,q$ put $u=\cos^2 x$, $v=\sin^2 y$. One pair of cosine factors has product $\cos(x+y)\cos(x-y)=u-v$. The map
$$
(x,y)\longmapsto (\pi/2-y,\pi/2-x)
$$
preserves uniform measure, interchanges $u,v$ and preserves the remaining even powers of the first two cosines. Adding the integrand at these two points leaves a nonnegative factor times
$$
(u-v)(v u^r-u v^r).
$$
This is nonnegative for $r\ge1$ and vanishes at $r=1$.

**Small entries of the table.** Let $s,t$ denote the first sample's excess numbers of positive and negative singles over the second's. The weight at $(s,t)$ is
$$
\binom p{(p+s)/2}\binom q{(q+t)/2}\binom{2r}{r-(s+t)/2}.
$$
Use zero for an invalid lower index. Add the terms with $s=t$ and subtract those with $s=t+2$. At $r=0$ only $(0,0)$ or $(1,-1)$ can contribute, depending on parity. For even $p,q$ at $r=1$ this gives $2-p/(p+2)-q/(q+2)$ after division by $K$. For odd $p,q$ at $r=2$ the central pairs $(1,1),(-1,-1)$ give $8K$. The others $(1,-1),(3,1),(-1,-3)$ give $K$ times $6+(p-1)/(p+3)+(q-1)/(q+3)$. Subtracting proves the table.

## Pay for every negative term

First assume $A\ge7$. Group pairs by the **total uses** of each color, counting doubles twice. The table settles every group with even positive and negative totals. Consider a group with $2i+1$ negative uses, $2k+1$ positive uses and $2a$ zero uses. Write $b=A-a$. The total loss from $r=0$ in this group is
$$
W=\binom A a\binom B i\binom B{i+1}\binom C k\binom C{k+1}.
$$
Indeed the two zero sets must coincide. The sample of larger sum has $i$ negatives and $k+1$ positives, the other $i+1$ and $k$. There are no other negative terms to pay for.

### Interior groups with $a,b\ge2$

Fix the double and single sets for the two nonzero colors. Relative to $r=0$, the number of ways to specify the single and double zero sets at $r=2$ is multiplied by
$$
\frac{\binom A{a-2}\binom{A-a+2}4}{\binom A a}
=\frac{a(a-1)b(b-1)}{24}.
$$
By the table, the score per specification changes from $-K$ to at least $8K/(A+3)$ since $p,q\le A$. This pays for the entire loss. Indeed
$$
a(a-1)b(b-1)\ge 2(A-2)(A-3)\ge 3(A+3).
$$
The first inequality follows by minimizing $ab$ on $2\le a\le A-2$ and using $(a-1)(b-1)=ab-A+1$. The second holds at 7 and the difference increases thereafter.

### Boundary groups with $a=0$ or $1$

Pair the group with the even group of totals $(2i,2k,2a+2)$ in the order negatives, positives, zeros. This preserves both $n$ and $j$. These assignments are injective. The $r=0$ gain of the even group is
$$
E=\binom A{a+1}\binom B i^2\binom C k^2,\qquad
\frac WE=\frac{(a+1)(B-i)(C-k)}{b(i+1)(k+1)}.
$$

Write $u=i+1$, $v=k+1$. At $r=1$ the number of zero specifications relative to $r=0$ is $(a+1)(b-1)/2$. The table gives at least $1/u+1/v$ times the $r=0$ score per specification because $p\le2k$ and $q\le2i$. Thus the gain in units of $E$, multiplied by $uv$, is at least
$$
uv+\tfrac12(a+1)(b-1)(u+v).
$$
It suffices to reach $(a+1)A^2/b$.

- For $a=0$ the lower bound is at least $1+(A-1)=A$, as needed.
- For $a=1$ and $u+v\ge3$ it is at least $2+3(A-2)=3A-4\ge2A^2/(A-1)$ for $A\ge7$.
- For $a=1$ and $u=v=1$, the even group consists of two zero-only samples of size two. Its full gain is $\binom A2^2$. As $E=\binom A2$, the ratio is $A(A-1)/2\ge2A^2/(A-1)$ for $A\ge7$.

For $b=0$ or $1$ complement both samples and swap their order. This preserves scores and replaces $a$ by $b$, reducing to the preceding argument. On returning to the original samples the paying even group has half its zero total in $\{A-2,A-1\}$. These are disjoint from $\{1,2\}$, so no even group is spent twice. All remaining contributions are nonnegative.

## Small populations and reproducibility

It remains to check $0\le A\le6$, $0\le B,C\le A$ and $0\le n\le A+B+C$. There are 1,428 rows. For a short exact certificate, put $R=2^{19}$ and evaluate
$$
R^6(1+R^{13})^A(1+R^{12})^B(1+R^{14})^C.
$$
Its base-$R$ digit at position $13n+6+j$ is $h_j$ for $-6\le j\le6$. Blocks do not overlap and the total number of subsets is at most $2^{18}$, so there are no carries. `Small.lean` checks all adjacent inequalities in each 13-digit block by kernel reduction. The interpretation of this encoding and the argument for larger populations are written proofs.

Run in this directory with Lean 4.37.1 and Python 3.10+.

```sh
lean -DwarningAsError=true Small.lean
python3 -I -B verify.py
```

The Python check recomputes the finite base both by explicit labeled subsets and by inserting items into a count table. It also checks 4,069 signed split counts and reconstructs the full differences for six larger populations, including the boundary payments. A separate corner recursion for graded dimensions agrees with the shifted, transposed sample counts in 17,150 shape-modulus pairs. The general theorem and its application have not been formalized or peer reviewed. We make no claim of priority.
