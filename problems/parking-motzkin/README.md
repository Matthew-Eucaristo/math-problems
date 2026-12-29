# A fixed sum of Motzkin numbers for every initial run

**Q364.** [Clifton, Harris and Khaqan, Question 5.2](https://arxiv.org/pdf/2611.29890v1#page=27) ask for a Motzkin sum when the final parking order is
$$
 1,2,\ldots,k,\ n,n-1,\ldots,k+1 .
$$
Cars arrive in numerical order. Each takes its preferred spot. If it is occupied, the previous car moves to the first empty spot on the street. Write $A(n,k)$ for the number of preference lists producing this outcome.

**Proposed answer.** Yes. For each fixed $k\ge1$, at most $2k$ consecutive Motzkin numbers suffice. For example,
$$
 A(n,3)=M_{n+3}-3M_{n+2}+3M_{n+1}-3M_n+2M_{n-1}-2M_{n-2}.
$$
For $n=12$ this gives **55,862** lists. The [paper's Theorem 1.8 and Corollaries 1.9–10](https://arxiv.org/pdf/2611.29890v1#page=6) give the cases $k=0,1,2$.

## The formula

Let $M(z)=\sum_{a\ge0}M_a z^a$ be the Motzkin generating function, determined by $M=1+zM+z^2M^2$. Define
$$
 b_{s,h}=\frac{h+1}{s+1}\binom{2s-h}{s}\quad(0\le h\le s).
$$
Then for $n\ge k\ge1$,
$$
 A(n,k)=[z^{n-k}]\sum_{h=0}^{k-1}b_{k-1,h} M(z)^{h+2}.
$$
For a direct sum of individual numbers, put $D_0(j)=0$, $D_1(j)=M_j$ and
$$
 D_{a+2}(j)=D_{a+1}(j+2)-D_{a+1}(j+1)-D_a(j+2),\qquad j\ge0.
$$
Use $D_{h+2}(n-k)$ in place of the coefficient of $M^{h+2}$. This follows by multiplying the Motzkin equation by $M^a$ and extracting degree $j+2$. When $a=0$ the degree-$j+2$ coefficient of $1$ is zero. Induction gives shifts from $j+a-1$ to $j+2a-2$ in $D_a(j)$ for $a\ge1$. In the displayed sum the indices therefore lie between $n-k+1$ and $n+k$.

## 1. Reopen one spot

At an intermediate stage there are $N$ parked cars. Call the word of labels before the first empty spot the active prefix $P$. If the street is full, take the entire word. The count of histories depends only on $N,P$. Denote it by $F(N,P)$.

Indeed, the last car $N$ preferred its final spot. Undo its arrival by reopening one spot $j$ in the active prefix. The previous prefix is the part strictly before $j$, with $N$ replaced by $P[j]$ if present in that part. This undoes a bump when $N$ was elsewhere and a direct arrival otherwise. If $N$ is outside the active prefix, there is one extra option of simply removing it there, leaving $P$ unchanged. No earlier fallback could have passed the first vacancy. These are disjoint choices, each reversible, and $F(N,())=1$. [Q367](https://matthew-eucaristo.github.io/math-problems/explore/q367.html) gives the same argument on a longer street.

For an increasing prefix $a=(a_1,\ldots,a_q)$ this has a useful interpretation. Let $G(N,a)$ count weakly increasing sequences
$$
 1\le y_1\le\cdots\le y_q\le N,\qquad y_i\ge a_i .
$$
Then $F(N,a)=G(N,a)$. Group the sequences by the number $t$ of entries below $N$. Each $0\le t<q$ contributes $G(N-1,a_1,\ldots,a_t)$ and $t=q$ is possible only when $N$ is absent from $a$ (or the prefix is empty). These are exactly the choices above.

## 2. Track the surviving decreasing part

Start with $a=(1,\ldots,k)$ followed by $N,N-1,\ldots,a_q+1$, where $N=n$. At any such stage with a nonempty decreasing part, reopening a spot at or before the first decreasing entry contributes, in total, $G(N,a)$. The choices truncate $a$ to every length from zero through $q$.

Reopening a later spot instead moves its value $t$ to the former position of $N$. This appends $t$ to the increasing part, where $a_q<t<N$, and leaves the decreasing part $N-1,\ldots,t+1$. The construction repeats with $N$ decreased by one. If the decreasing part becomes empty, its entire remaining contribution is again $G(N,a)$.

Thus histories are counted by
$$
 \sum_{\ell=0}^{\lfloor(n-k)/2\rfloor}
 \ \sum_{k<t_1<\cdots<t_\ell\le n-\ell}
 G(n-\ell,(1,\ldots,k,t_1,\ldots,t_\ell)).
$$
The bound on the last $t$ implies all the earlier bounds. Each choice of $t$ identifies one reopened spot.

## 3. Count the two sorted lists

Read positions $1,\ldots,n-\ell$ from left to right. At each position increase a height by one if the position belongs to $a$. Then decrease it by the multiplicity of that position in $y$. Start and end at zero. Staying nonnegative is equivalent to $a_i\le y_i$ throughout.

Give every position weight $z$, with an extra $z$ for each selected position after $k$. The total exponent is $(n-\ell)+\ell=n$. The first $k$ positions must all be selected. The number of ways to finish these positions at height $h$ is $b_{k,h}$. One proof starts with $b_{0,0}=1$. A step from height $i$ may end anywhere from zero to $i+1$. Thus
$$
 b_{k,h}=\sum_{i=\max(0,h-1)}^{k-1}b_{k-1,i}.
$$
The binomial expression satisfies this recurrence by taking adjacent differences, with $b_{k,k}=1$.

For the remaining optional positions, let $T_h$ count completions from height $h$ to zero by their weight. Selecting the next position costs $z^2$ and skipping it costs $z$. Hence
$$
 T_h=\mathbf{1}_{h=0}+z\sum_{i=0}^h T_i+z^2\sum_{i=0}^{h+1}T_i.
$$
These series are unique coefficient by coefficient. The solution is
$$
 T_0=M,\qquad T_h=(M-1)M^h\quad(h\ge1).
$$
Indeed $\sum_{i=0}^h T_i=M^{h+1}$, and substitution uses $zM+z^2M^2=M-1$.

Finally sum $b_{k,h}T_h$ over $h$. Interchanging the two finite sums in the recurrence for $b$ gives $\sum_{i=0}^{k-1} b_{k-1,i}M^{i+2}$. The first $k$ sites already cost $z^k$, proving the formula.

## Replay

Run `python3 -IB verify.py` for all initial lengths on streets through 17, including direct forward enumeration through seven. The program computes the Motzkin shifts with Laurent polynomials and compares them with the unsimplified reverse procedure. To calculate a single entry use `python3 -IB verify.py 12 3`.
