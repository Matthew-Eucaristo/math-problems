# How large can the required digits be?

**Proposed answer to Q220.** Skarka and Turek ask about one-sided bounds on alternate partial quotients in [Section 5, last question, p. 20](https://arxiv.org/pdf/2612.39172v1#page=20). We determine when the representations are universal, with the same bound and direction in both expansions. The two parities can be chosen separately.

Use infinite simple continued fractions $[a_0;a_1,a_2,\ldots]$ with $a_0\in\mathbb Z$ unrestricted and $a_i$ positive integers for $i\ge1$. Write O for a restriction on the odd indices and E for a restriction on the positive even indices. Let $r\ge1$ be an integer.

| Restriction on each expansion | O + O covers all reals | O + E covers all reals | E + E covers all reals |
|---|---|---|---|
| Digits at most $r$ | exactly if $r\ge2$ | exactly if $r\ge2$ | always |
| Digits at least $r$ | exactly if $r=1$ | exactly if $r\le3$ | exactly if $r\le5$ |

**Every nonzero real is a product in all six cases.** Zero is impossible since the factors are irrational. For the lower bounds, positive targets even have positive factors. The upper-bound assertion allows *two negative factors*. This matters. If both factors must be positive and have odd digits at most $r$, both exceed $1/(r+1)$.

For example, demand that every even digit be at least 5. Every real is still a sum. Change 5 to 6 and even $7/10$ fails. In contrast, one can require every even digit to be at least a million and still obtain every positive product.

The proof uses two constructions. For a sum of two small tails, pay down the target with one digit pair at a time, alternating sides. For a difference, keep two intervals overlapping, with a separate rule to prevent termination. Sections 3 and 4 use these tools for the lower bounds on sums. Sections 5 and 6 deal with products and upper bounds.

## 1. Paying down a target

Use the set
$$
K_r=\{[0;n_1,1,n_2,1,\ldots]\mid n_i\ge r\text{ for every }i\}.
$$
For $s>0$ and $0\le h\le1$ write $F_{s,h}(z)=sz/(1+hz)$. If $f_n(z)=[0;n,1+z]$, direct substitution gives
$$
F_{s,h}(f_n(z))=s/d+F_{s/d^2,\,1-1/d}(z),\qquad d=n+1+h.
$$

**Sum lemma.** For a second map $F_{p,H}$ of the same type, the equation
$$
t=F_{s,h}(u)+F_{p,H}(v),\qquad u,v\in K_r
$$
has a solution whenever
$$
0<t\le s/(r+h),\qquad
\min\{t/(r+1+h),\,t^2/s\}\le p/(r+1+H).
$$
In particular for $h=H=0$ it suffices that $0<t\le\min(s/r,p)$.

**Rule.** Let $t$ now denote the unpaid amount. On the active side write $R=s/t$ and on the waiting side $P=p/t$. Choose $n=\lfloor R-h\rfloor$, so $d-1\le R<d$. Subtract $s/d$ and update the active map by the displayed identity. The new amount is
$$
t'=t(d-R)/d,\quad 0<t'\le t/d.
$$
Thus even an exact integer in the floor operation leaves a positive remainder. The updated side has shape $h'=1-1/d$ and scale divided by the new amount
$$
\frac{s/d^2}{t'}=\frac{R}{d(d-R)}\ge h'.
$$
Swap sides.

**Why the digits stay large.** We maintain three inequalities at the start of each turn after the first two.
$$
R\ge r+h,\qquad P\ge H,\qquad H(r+h)\ge r.
$$
Indeed $n\ge r$ and $H(d-1)\ge r$. The waiting side gets a ratio at least $Pd\ge Hd\ge r+H$. The updated side has ratio at least $h'$, and $h'(r+H)\ge r$ is equivalent to $H(d-1)\ge r$. This proves preservation.

**Starting the rule.** The first digit is legal. Since $d_1\ge r+1+h$ and $d_1>s/t$, the two hypotheses give $t'\le p/(r+1+H)$. Thus the second digit is at least $r+1$. The first updated shape $h_1$ is at least $r/(r+1)$, so $h_1(d_2-1)\ge r$. At turn two the waiting ratio is at least $h_1$. The same preservation calculation, using this last product inequality directly, gives all three inequalities at turn three. Now the rule continues forever. The remainder at least halves each turn, and the scale on each side drops by a factor of at least four on each visit. Both expansions are infinite and the identity passes to their limits.

## 2. Overlapping intervals for a difference

Write $\theta$ for the positive root of $\theta^2+r\theta=r$, $\beta=1-\theta$ and $\lambda=\theta/\beta=r+\theta$. The maximum of $K_r$ is $1/(r+\theta)$, obtained by repeating $(r,1)$. Indeed $f_n$ is increasing, decreases with $n$ and has derivative at most $1/4$ on $[0,1]$. Zero is an excluded endpoint.

A node consists of $a+F_{s,h}(K_r)$ with an extra lower bound $N\ge r$ on the first digit. Its spanning interval has width $w=s/(N+h+\theta)$ and left endpoint $a$. Skip $N$ by increasing it by one, or commit $(N,1)$ by the formula of Section 1 and reset $N$ to $r$. With $d=N+1+h$, the two child widths and intervening gap, in order, are
$$
L=\frac{s}{d+\theta},\quad g=\frac{s\theta}{d(d+\theta)},\quad
B=\frac{s\beta}{d(d-\beta)}.
$$
In particular
$$
L/g>\lambda,\qquad 1/\lambda<B/g\le1,\qquad g/w<\theta/(r+1).
$$
For the upper bound on $B/g$ use $(\theta-\beta)d\ge2\beta\theta$, with equality possible at $r=1,d=2$. Neither next gap increases.

Call a pair compatible if the intervals overlap in positive length and each gap is shorter than the opposite width. We use the following cases of an intersection lemma.

1. For any $r$, a compatible pair has a common infinite value if no two descendant left endpoints can ever agree, including the initial ones.
2. For $r=1$ or $3$ the same holds if both initial shapes are rational, the initial scale ratio is a square of a positive rational and the initial endpoints on the left are distinct or the scales are different. In the $r=1$ case here we require both initial scales to be 1.

Here are details, extending the [mixed sum argument](../mixed-continued-fractions/README.md).

**Local moves.** If one gap is at least $\lambda$ times the other, split that side. Both child widths exceed the smaller gap, and at least one child overlaps the opposite interval in positive length. Otherwise split the side whose left endpoint is further right, taking its left child. This overlaps in positive length and is longer than the opposite gap. In both cases compatibility persists. In an infinite sequence of local moves, each side shrinks to a point. Indeed a side refined forever shrinks by repeated scale drops or by $N\to\infty$, and the opposite side cannot stand still with a fixed positive gap.

**Equal left endpoints in case 2.** Scale ratios remain rational squares since every $d$ is rational when the starting shapes are rational. At a new coincidence caused by committing a digit from distinct endpoints, the old gap is
$$
g_{\mathrm{old}}=\frac{s'}{1/\theta+1-h'},
$$
where primes refer to the new child. It was strictly smaller than the opposite width, at most $p/(r+\theta+H)$. For $r=3$ this rules out $s'=p$ since $1/\theta+1<3+\theta$. For $r=1$ it rules out equality once both sides have committed, since $h',H\ge1/2$ and $1/\theta=1+\theta$. If only one side has committed, its scale is at most $1/4$ and the other is 1.

At a coincidence with different scales put the larger first, with ratio $\rho=s/p>1$. If $\rho>\lambda$, commit a large digit $m$ on the second side and skip on the first to
$$
N=\lfloor\rho(m+H+\theta)-h-\theta\rfloor .
$$
This first interval contains the second, and its gap divided by the second width tends to $\lambda/\rho<1$. We have compatible descendants with distinct left endpoints.

Otherwise $1<\rho<\lambda$ since $\lambda$ is irrational. Commit large digits $n,m$ on the two sides. In the coordinate $s/(z-a)$ the intervals become
$$
[n+h+\theta,n+h+1],\qquad
\rho[m+H+\theta,m+H+1].
$$
The allowable open interval for $n-\rho m$ has length $\beta(1+\rho)$. For $\rho=A/C$ in lowest terms we have $A+C\ge5$ by the square condition, and $5\beta>1$ for both values of $r$. Thus a multiple of $1/C$ lies inside. Bézout's identity and shifts by $(A,C)$ give arbitrarily large choices. Back in the original coordinate the scale and width ratios both tend to $1/\rho$. Hence the scales differ and the pair is compatible for large digits, using $g/w<1/\lambda$. This jump commits on both sides, even if it ends at another coincidence.

**Forcing a digit.** Require a commitment on one specified side. A coincidence can be treated as above. In the first jump only the smaller side commits, but its interval then stays a positive distance from the old left endpoint so the other side must commit after finitely many local moves if it has not yet done so. Only the final pair in each jump needs to be compatible.

Suppose local moves without coincidence never achieve the requested commitment. The requested side shrinks to its unchanged left endpoint $a$. The other side converges there, too. It cannot eventually only skip, which would force equal left endpoints, or eventually only commit, which would preserve its right endpoint at $a$ and preclude positive overlap. Thus infinitely often on this side a skip immediately follows a commitment. Just before such a skip its width $w$ is arbitrarily small, $N=r$, and the unused right child is strictly to the right of $a$ since the left child contains $a$. It ends within $w$ of $a$ and has width at least $\beta w/(r+2)$ by $B/w=\beta/d$.

Return to the start of this attempt on the requested side. Skip to $N=\lfloor s/w-h-\theta\rfloor$. For small $w$ this is legal and gives an interval of width at least $w$, asymptotic to $w$, with gap $O(w^2)$. It is compatible with that unused right child. Their left endpoints differ. Local moves now force the requested commitment because the child stays away from $a$. This proves finite progress. Requiring commitments alternately produces two infinite streams with the same value.

## 3. Lower bounds on sums involving O

For $r=1$ there is no restriction. For $r\ge2$, two O fractional parts sum to a number strictly between 0 and $2/r\le1$, excluding all integers.

For O + E and $r\ge4$, the O part is less than $1/4$. The E part is either less than $1/2$ or greater than $4/5$, by inspecting the first two digits. Thus $3/4$ modulo one is impossible.

It remains to show that O + E works for $r=3$, which also gives every smaller bound. Take the O part from $K_3$ with first digit at least $N$. For the E part, append $K_3$ to the odd-length prefix in the table. For example, $(1,3,5)$ means $[0;1,3,5+z]$ where $z\in K_3$. This respects the even digit bound. The E part has the form
$$
U-F_{1/q^2,\,b/q}(z),
$$
where $U$ is the finite convergent and $q,b$ are its denominator and the preceding denominator. Write $W=1/(q^2(3+\theta+b/q))$. A target $y$ gives positive overlap of the O interval and the interval for $y$ minus the E part precisely when
$$
U-W<y<U+1/(N+\theta).
$$

| E prefix | $N$ | $U$ | Smaller open interval covered |
|---|---:|---:|---|
| $(4)$ | 8 | $1/4$ | $(0.235,0.363)$ |
| $(3)$ | 5 | $1/3$ | $(0.307,0.506)$ |
| $(2)$ | 3 | $1/2$ | $(0.442,0.763)$ |
| $(1,3,5)$ | 40 | $16/21$ | $(0.762,0.786)$ |
| $(1,3,3)$ | 26 | $10/13$ | $(0.768,0.806)$ |
| $(1)$ | 3 | $1$ | $(0.792,1.263)$ |

The table uses inward rational bounds. Substituting $0.7912<\theta<0.7913$ also gives $g_{\mathrm{O}}<W$ and $g_{\mathrm{E}}<1/(N+\theta)$ on every row. Hence Section 2 applies with a square scale ratio $q^2$. The only initial coincidence at equal scales is $y=1$. For this one use any $u\in K_3$ with first digit at least 4 and take $1-u$ as the E part, using
$$
1-[0;n,m,\ldots]=[0;1,n-1,m,\ldots]\quad(n\ge2).
$$
The open intervals overlap from $0.235$ to $1.263$, more than one unit. Integer shifts finish the proof.

## 4. The threshold for two E summands

For $r\ge6$, an E fractional part starting with $a$ belongs to $(6/(6a+1),1/a)$. To get $7/10$ modulo one we need a sum of $0.7$ or $1.7$. Two initial ones give more than $12/7$, and exactly one gives a sum between $6/7$ and $1.5$. Without an initial one the sum is less than 1. Two first digits at least 3 give less than $2/3$. With a 2 and a digit at least 5 it is less than $0.7$, while a 2 and a digit at most 4 give more than $6/13+6/25>0.7$.

For sufficiency take $r=5$. Again append $K_5$ to odd-length prefixes. For two of them write their values as $U-F_{s,h}(u)$ and $V-F_{p,H}(v)$ with denominators $q,z$ respectively, so $s=1/q^2$ and $p=1/z^2$. Section 1 gives the entire half-open interval below.
$$
[U+V-j-w,\ U+V-j),\quad j\in\mathbb Z,
$$
$$
w=\min\left(\frac{s}{5+h},\max\left(\frac{(6+h)p}{6+H},\frac1{3qz}\right)\right).
$$
Indeed the last choice gives $t^2/s\le p/9\le p/(6+H)$. The open right endpoint is essential because the algorithm needs $t>0$.

**Two families.** Take single digits $a=1,2$ respectively and a second single digit $b\ge3a$. We have $w\ge1/(b(b+1))$ since $b+1\ge3a$ and $b(b+1)\ge a(5a+1)$. The intervals therefore cover
$$
(1/a,1/a+1/(3a)).
$$
The left endpoint $1/a$ itself is attainable. Choose $u=[0;5,5a^2,5,5a^2,\ldots]$. The difference $\delta=1/a-1/(a+u)$ has reciprocal $a+a^2/u$. Thus
$$
\delta=[0;a+5a^2,5,5a^2,5,5a^2,\ldots].
$$
Both summands meet the E bound. Modulo one we now have $[0,1/3)$ and $[1/2,2/3)$.

**Finite certificate for the rest.** The prefixes $(1),(2)$ with $j=1$ cover $[1/3,1/2)$. For $[2/3,1)$ use the 32 rows of `chain` in [Cover.lean](Cover.lean). A triple $(a,0,0)$ encodes the single digit $a$. Every other triple lists three actual digits. The last entry of each row is $j$.

| Row | First prefix | Second prefix | Interval after shifting |
|---|---|---|---|
| 1 | $(2)$ | $(5)$ | $[102/155,7/10)$ |
| 2 | $(1,5,1)$ | $(1,5,2)$ | $[373/533,64/91)$ |
| 3 | $(2,5,1)$ | $(4,7,1)$ | $[68465/97383,302/429)$ |
| 31 | $(2)$ | $(3)$ | $[26/33,5/6)$ |
| 32 | $(1)$ | $(1)$ | $[5/6,1)$ |

To verify the whole certificate, start at $x=2/3$. For each row compute the interval above, check that its left endpoint is at most $x$ and that its right endpoint exceeds $x$, then set $x$ to that right endpoint. The final $x$ is 1. Every point passed is covered, even when two endpoints agree. This is a finite check of rational inequalities, with the passage to infinite expansions supplied by Section 1.

## 5. Products with lower bounds

Use $u,v\in K_{r+1}$ for irrational targets. With sufficiently large $l>0$ and any integer $k$, the choices
$$
k+u,\quad k-u,\quad 1/(l+v),\quad 1/(l-v)
$$
satisfy O, E, E, O respectively. For the minus signs use the complement identity of Section 3. In particular if $v=[0;n,1,\ldots]$ then $1/(l-v)=[0;l-1,1,n-1,1,\ldots]$.

**Irrational $x$.** Choose signs $\sigma,\eta\in\{-1,1\}$ for the desired parities and aim for
$$
x=\frac{k+\sigma u}{l+\eta v},\qquad
u-\sigma\eta x v=\sigma(xl-k)=t.
$$
By density of irrational rotations choose arbitrarily large $l$ making $t$ positive and as small as required. For $x>0$ this makes $k$ large and positive too.

If the left side is a sum, use Section 1 with scales $1,|x|$ and zero shapes. If it is a difference, intersect the nodes $K_{r+1}$ and $t+|x|K_{r+1}$. First impose large initial bounds $N,M$ on the two digits with $M=\lfloor |x|N\rfloor$. Their widths have ratio tending to 1. Fix them within a factor of two, then choose $t$ shorter than half the smaller width. The gaps are each smaller than half their own widths, so the nodes are compatible. A coincidence of left endpoints would give rational prefix values $u_0,v_0$ with $x=(k+\sigma u_0)/(l+\eta v_0)$, impossible. Apply Section 2, case 1.

**Rational targets.** For $x=P/Q>0$ choose $v=[0;PA,QA,PA,QA,\ldots]$ with $A\ge r+1$. Then $u=xv=[0;QA,PA,QA,PA,\ldots]$, by pulling the factor through each successive reciprocal, or first doing this for finite truncations. Both $u$ and $1/v$ have all partial quotients after the integer part large, giving every choice of parity for $x$. For $-x$, use $-u$ and $1/v$ whenever one factor may have type E. The complement identity makes $-u$ type E. For two O factors choose $k/l=x$ with $l\ge r+1$ and use
$$
-x=(-k+u)/(l-v).
$$
Here the first digit of $v$ drops by one inside the reciprocal as before. This argument uses the unrestricted large digits of the periodic expansions, without requiring membership in $K_{r+1}$.

## 6. Upper bounds

For $r=1$ the E fractional parts are $D=K_1$. Put $D'=D\cap(0,1/2)$, exactly the members starting with a digit at least 2. The O fractional parts are $1-D'$, by complementation. In particular the negative of any O number is E. The negative of an E number is O with bound 2, since
$$
1-[0;1,1,n,1,\ldots]=[0;2,n,1,\ldots].
$$

**Sums.** Section 1 with unit scales and zero shapes gives $(0,1]\subset D+D$. This yields all E + E sums and, after negation, all O + O sums for bound 2. For mixed bound 2 we can use $D-D$. Its interval is $(-\theta,\theta)$ with $r=1$ by Section 2, case 2, applied to $D$ and its translate. The initial widths agree and shift zero is direct. For bound 1, O + O misses integers since both fractional parts exceed $1/2$. O + E misses $\theta$ modulo one since the O part is at least $\theta$ and less than 1 while the E part belongs to $(0,\theta]$.

**Two O factors with bound 1 and positive product.** First take positive nonintegral $x$. Choose $l\ge3$ and $k\ge1$ with
$$
0<t=xl-k\le \min(1/2,x).
$$
For irrational $x$ use density. For reduced $x=P/Q$ take arbitrarily large $l$ with $Pl\equiv1\bmod Q$. Section 1 with $r=2$, scales $1,x$ and zero shapes gives $t=u+xv$ with $u,v\in K_2$. Now
$$
x=\frac{k+u}{l-v}.
$$
The numerator and the reciprocal of the denominator are E numbers with fractional parts in $D'$. Negate both to get two O factors of bound 1. For a positive integer $m$, Section 1 with $r=1$, scales $m,1$ and target 1 gives $1=mv+u$ with $v\in D$ and $u\in D'$ because the first chosen digit on the second side is at least 2. Hence
$$
m=\frac{m+1-u}{1+v}
$$
with both factors O.

**Other signs and parities.** Negating both O factors produces E times E, and negating just one gives a negative mixed product. For a positive mixed product use the [proposed proof for Q218](../mixed-continued-fractions/README.md), Section 6. Its E factor is $1/(l-v)$ with $v\in D'$ and $l$ arbitrarily large, so this factor too has fractional part in $D'$ when $l\ge3$. Negate the E factor to get a negative O times O product, or the O factor for a negative E times E product. This proves all the upper-bound assertions.

## Scope and replay

The [source, pp. 2–4](https://arxiv.org/pdf/2612.39172v1#page=2) credits Hančl and Turek with the E results at upper bound 1 and discusses the O sum obstruction. [Tang, Theorems 1.1–1.2](https://arxiv.org/pdf/2507.15552v1#page=2) and [Skarka and Turek, Theorem 3](https://arxiv.org/pdf/2612.39172v1#page=7) give O products on specified ranges. The signed convention above is important for small targets. This note addresses universality for a common bound, leaving the exact attainable sets in nonuniversal cases and independent bounds outside its scope. No claim of priority is made.

- Run `lean -DwarningAsError=true Cover.lean` with Lean 4.37.1. The four declarations check the two rational interval certificates, a soundness implication for rational test points and the polynomial inequalities for a recurring greedy step. Extension of the interval coverage to real points follows from the same endpoint comparisons in Section 4.
- Run `python3 -I -B verify.py` for the [independent arithmetic replay](verify.py). It reads the witness rows, computes convergents independently and checks both covers, sample greedy traces and the obstructions. Add `--show` for every interval.
- The continued fraction arguments, descent, limit passages, signs and application to the paper are written proofs for review. Neither program formalizes the entire theorem.
