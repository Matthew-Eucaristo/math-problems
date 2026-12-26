# Two alternating continued fractions, one sum and one product

**Proposed answers to Q013 and Q218.** Richard Skarka and Ondřej Turek ask about two different restrictions. In one simple continued fraction every odd partial quotient after the integer part is 1. In the other every even partial quotient after the integer part is 1. Throughout this note all expansions are infinite and all partial quotients after the integer part are positive integers.

- [Remark 1, equation (11), p. 6](https://arxiv.org/pdf/2612.39172v1#page=6). Their mixed sum exists exactly when the fractional part of the target is different from $\tau=(\sqrt5-1)/2$. The second integer part can be fixed at 1 as requested.
- [Section 5, second question, p. 19](https://arxiv.org/pdf/2612.39172v1#page=19). Every positive real is a mixed product. Both factors can be positive, with the second integer part fixed at 0.
- [Section 5, third question, p. 20](https://arxiv.org/pdf/2612.39172v1#page=20). For fixed $r>1$ we give two obstructions for the mixed case at the end. This is a partial result for Q219.

The key issue in the first two questions is the word **infinite**. One can keep two intervals overlapping forever and still converge to the value of a finite expansion. We show how to force another digit on demand.

## 1. Change a sum or a product into an intersection

Write $\alpha=1-\tau=\tau^2$ and $\phi=1+\tau=1/\tau$. Define
$$
D_N=\{[0;n_1,1,n_2,1,\ldots]\mid n_i\ge1,\ n_1\ge N\}.
$$
Put $D=D_1$. Two digits act on a tail $x$ by
$$
f_n(x)=\frac{1+x}{n(1+x)+1}.
$$
These increasing maps contract $[0,1]$ by a factor at most $1/4$. The largest value in $D$ is the fixed point $\tau$ of $f_1$, by comparison at each step with digit 1. The maximum of $D_N$ is $1/(N+\tau)$, and its infimum 0 is excluded. In particular $D_2$ has maximum $\alpha$. Direct division gives
$$
1-[0;1,n,1,n_2,1,\ldots]=[0;n+1,1,n_2,1,\ldots].
$$
Thus the odd-restricted fractional parts form $1-D_2$.

For the sum it suffices to prove $D-D_2=(-\alpha,\tau)$. Indeed, the sum in (11) is $a_0+2+v-u$ for $v\in D$ and $u\in D_2$. The open interval has length one and its translates miss exactly $\mathbb Z+\tau$.

For a positive product $x$ we will find integers $k\ge1,\ l\ge2$ and $u,v\in D_2$ with
$$
u=k-xl+xv.
$$
Then $x=(k-u)/(l-v)$. The numerator has the odd restriction. The reciprocal of the denominator starts with $[0;l-1,1,\ldots]$ and has the even restriction.

### A sum you can check by hand

For $x=1/4$ take $a_0=-2$. Repeat the digit pairs $(3,1),(3,1),(1,1)$ forever after the initial zero, giving a tail $T$. It is fixed by $f_3\circ f_3\circ f_1$, so
$$
T=\frac{9T+14}{34T+53},\qquad 17T^2+22T-7=0.
$$
Take $v=f_1(f_1(T))=(2T+3)/(3T+5)$ and $u=f_2(f_3(f_1(T)))=(9T+14)/(25T+39)$. Then
$$
4(v-u)-1=\frac{17T^2+22T-7}{(3T+5)(25T+39)}=0.
$$
Thus $(-2+1-u)+(1+v)=1/4$ with both tails infinite.

## 2. Intervals and their gaps

Work with any positive affine copy of $D_N$. After a prefix the remaining map and the interval spanning its possible values have the form
$$
F(z)=a+\frac{s z}{1+h z},\quad
I=[a,a+s/(N+h+\tau)],\quad s>0,\quad 0\le h<1.
$$
Initially $h=0$. Each node offers two choices.

| Choice | Action | Parameters |
|---|---|---|
| Left | Skip $N$ | Keep $a,s,h$ and increase $N$ by one |
| Right | Commit digit $N$ and its following 1 | Replace $F$ by $F\circ f_N$ and reset $N$ to 1 |

With $b=N+h+1$ the right child has parameters
$$
a'=a+s/b,\qquad s'=s/b^2,\qquad h'=1-1/b.
$$
In particular $h'\ge1/2$. From left to right, the child, gap and child have lengths
$$
L=\frac{s}{b+\tau},\qquad
g=\frac{s\tau}{b(b+\tau)},\qquad
R=\frac{s\alpha}{b(b-\alpha)}.
$$
Indeed the endpoints relative to $a$ are $0,s/(b+\tau),s/b,s/(b-\alpha)$. Since $b\ge2$,
$$
L/g=b/\tau>3,\qquad R/g=\tau(b+\tau)/(b-\alpha)\in(\tau,1].
$$
In particular $g<|I|/4$. Neither child has a larger next gap. For the left child increase $b$ by one, and for the right child use $R\le g$.

## 3. A local move

Call two nodes **compatible** if their intervals overlap in positive length and each one's next gap is strictly shorter than the other interval. There is always a compatible move replacing just one node by a child.

Let the two gaps be $g$ and $j$. If $2j\le g$, both children on the first side have length greater than $j$. At least one meets the other interval in positive length, since that interval is longer than $g$ and meets the parent in positive length. Take such a child. Its next gap is no larger than $g$. The case $2g\le j$ is symmetric.

Otherwise choose the interval with the later left endpoint, breaking ties arbitrarily. Its left child overlaps the other interval in positive length and is longer than the other gap by $L>3g$ on the chosen side and comparability of the gaps. This proves the move.

Along an infinite sequence of these moves both nodes must be refined infinitely often. Otherwise the unchanged gap would eventually exceed the shrinking opposite length. To see the shrinking, infinitely many right steps divide the scale by at least four each time. After a last right step, repeated left steps send $N$ to infinity. The two chains therefore have a common limiting point.

## 4. When the two left endpoints agree

Here and below the **origin** of a node means its left endpoint $a$. We will use two elementary safeguards.

**A common origin reached in one move.** Suppose the origins were distinct and a right move makes them equal. If both sides have committed at least one digit, the new scales cannot be equal. Indeed the gap just crossed and the other interval's length, using primes for the new node, satisfy
$$
g_{\mathrm{old}}=\frac{s'}{\phi+1-h'},\qquad
|J|\le\frac{s_J}{\phi+h_J}.
$$
Since $h',h_J\ge1/2$, equality of scales would give $g_{\mathrm{old}}\ge |J|$, contrary to compatibility before the move. The identity for the old gap follows by substituting $s'=s/b^2$ and $h'=1-1/b$. The cases with an untouched side are checked in Section 6.

**Escaping a common origin.** Suppose two nodes share $a$ and have distinct scales in rational ratio. Relabel them with $s_I=\rho s_J$ and $\rho>1$. We can pass to compatible descendants away from $a$ in the sense that the intersection of their intervals has positive distance from $a$. It suffices to check compatibility of the final pair. Skipped intermediate pairs are never used as starting points for the local move.

First let $1<\rho<2$. Commit large digits $n,m$ in the two nodes. In the coordinate $s_I/(z-a)$ their two right intervals become
$$
[n+h_I+\tau,n+h_I+1],\qquad
\rho[m+h_J+\tau,m+h_J+1].
$$
For positive overlap the permissible values of $n-\rho m$ form an open interval of length $\alpha(1+\rho)>1/2$. Write $\rho=p/q$ in lowest terms. Since $q\ge2$, that interval contains a multiple of $1/q$. Bézout's identity realizes it, and adding multiples of $(p,q)$ makes both digits arbitrarily large. In the original coordinate the ratios of the new scales and of the new lengths each tend to $1/\rho$, by the formulas in Section 2 and $n/m\to\rho$. For large digits the lengths differ by a factor less than two, which ensures compatibility since each gap is less than a quarter of its interval. The new scales are distinct, even if the new origins coincide.

For $\rho\ge2$, commit a large digit $m$ on side $J$. Keep the tail on side $I$ with lower digit bound
$$
n=\lfloor \rho(m+h_J+\tau)-h_I-\tau\rfloor.
$$
The tail covers the entire new right interval on side $J$. Its gap divided by that interval's length tends to $\tau/(\rho\alpha)=\phi/\rho<1$, so this pair is compatible. Its origins are distinct.

In this latter case only $J$ has committed a digit. Since $J$ now lies strictly to the right of $a$, further local moves must eventually commit a digit on $I$ too. Until then the origins stay distinct. In either case one can force progress on both sides.

## 5. Why neither expansion has to terminate

Assume that at any shared origin encountered the two scales are distinct and have rational ratio. We verify this assumption for each application below. We claim that from a compatible pair one can force a digit on a specified side $I$ in finitely many refinements.

Try the local moves of Section 3. Stop on success, or use Section 4 if a common origin occurs. Suppose this never happens. Then $I$ takes only left steps, shrinking to its unchanged origin $a$. The opposite chain $J$ converges to $a$ too.

The chain $J$ cannot eventually take only left steps, since this would make its origin $a$ at a finite stage. It cannot eventually take only right steps either. Its right endpoint would be constant, hence equal to $a$, precluding positive overlap with $I$. Thus infinitely often $J$ skips digit 1 immediately after a commitment, counting moves on $J$ alone.

Look back at such a node of $J$, of width $w$. Its left child contains $a$. Its unused right child $T$ lies strictly to the right of $a$, ends at most $w$ from $a$, and has width at least $\alpha w/3$. Indeed $N=1$ gives $b<3$ and $R/w=\alpha/b$.

Return to the starting node of $I$ in this attempt. Take its shortest tail reaching at least $a+w$, by using
$$
N=\lfloor s_I/w-h_I-\tau\rfloor.
$$
For small $w$ this is a valid descendant. Its length divided by $w$ tends to 1, and its gap is $O(w^2)$ by Section 2. Hence for sufficiently small $w$ this tail and $T$ are compatible. Their origins are distinct. Continuing the local moves from this new pair forces a digit on $I$ after finitely many steps because $T$ is bounded away from $a$. This proves the claim. The look back is an existence argument. Equivalently one can search finite pairs of descendants for a successful refinement.

Now alternate the side on which a digit is required. Both streams commit infinitely many digits. The nested intervals shrink to a common point which represents both infinite expansions. This last step is why simply proving an intersection of the closures would be insufficient.

## 6. Applications

**Sum.** For $-\alpha<t<\tau$, intersect $D$ with $t+D_2$. The starting intervals overlap in positive length and are compatible. Indeed the larger interval has length $\tau$ and gap less than $\tau/4<\alpha$. At $t=0$ use the same element of $D_2$ on both sides.

For $t\ne0$ the initial origins differ. The scales are rational throughout. At a contact with an untouched side the other scale is at most $1/4$ while the untouched scale is 1. Once both sides have digits, the first safeguard of Section 4 applies. A jump in Sections 4 or 5 ends either with distinct origins or with distinct scales in rational ratio. Thus the assumption of Section 5 holds. This gives the entire open difference interval and proves the sum assertion.

**Product, rational $x$.** Take $k,l$ with $k/l=x$ and $l\ge2$. We need $D_2\cap xD_2$. At $x=1$ use identical tails. Otherwise the two initial nodes share 0 and have distinct rational scales. Apply the common-origin construction directly. That construction does not require initial compatibility and produces a compatible pair even for extreme scale ratios. A contact with only one side committed is impossible, since a commitment moves its origin strictly above 0. All later contacts satisfy the safeguards as in the sum case.

**Product, irrational $x$.** The origins of $D_2$ and $k-xl+xD_2$ can never coincide, even in descendants. Such equality would say $u_0=k-xl+xv_0$ with rational prefix values $u_0,v_0$ and $l-v_0>0$, forcing $x$ rational.

Choose large lower digit bounds $N,M\ge2$ so that $1/(N+\tau)$ and $x/(M+\tau)$ differ by a factor less than two, for instance by taking $M=\lfloor xN\rfloor$ with $N$ large. Fix these lengths. Choose $k\ge1,l\ge2$ making $|k-xl|$ smaller than half the smaller length. This is possible by the pigeonhole principle applied to fractional parts of multiples of $x$. The errors can tend to zero, so the positive denominators must be unbounded. The two tail intervals now overlap and the gap bounds give compatibility. Section 5 supplies the required infinite tails.

In both product cases $l$ can be arbitrarily large. For rational $x$ multiply both integer parameters by the same positive integer. For irrational $x$ take better approximations. Thus every positive target has infinitely many distinct representations, since the second factor tends to zero along this sequence.

## 7. What fails for a larger fixed digit

Take any integer $r\ge2$. Let $C$ and $B$ denote the possible fractional parts with all odd and all even digits fixed at $r$, respectively. Then
$$
C=\{1/(r+b): b\in B\},\qquad
B=\{1/(n+c): n\ge1,\ c\in C\}.
$$
Thus $1/(r+1)<c<1/r$, and $rc$ is strictly between $r/(r+1)$ and 1. An observation we use repeatedly is
$$
b/r\notin B\quad(b\in B).
$$
Indeed its reciprocal has fractional part $rc$ for some $c\in C$, too large to belong to $C$.

**No integer mixed sum exists.** It would require $b=1-c$. But $1/(1-c)=1+1/(r-1+b')$ for some $b'\in B$, with fractional part strictly greater than $1/r$. This contradicts $b\in B$.

**No mixed product equals $1/r$, even with signed integer parts.** Suppose $(i+c)(j+b)=1/r$.

- For positive factors with $j=0$, taking the reciprocal of $b$ gives fractional part $rc$ instead of a member of $C$. With $j\ge1$, we must have $i=0$. Then $j+b=1/(rc)=1+b'/r$ for some $b'\in B$, impossible by the observation above.
- For negative factors write $(k-c)(l-b)=1/r$ with $k,l\ge1$. We need $l=1$ since $k-c>1/2$ and $l\ge2$ would give a product greater than $1/2$. Consequently
$$
1/b=1+1/(rk-1-rc).
$$
For $r\ge3$ and $k=1$ the last denominator lies strictly between 1 and $r$, giving too large a fractional part. For $r\ge3,\ k\ge2$ it exceeds $2r-2\ge r+1$, giving too small a fractional part. The same small-fraction argument covers $r=2,\ k\ge3$.
- For $r=2$ put $c=1/(2+b')$. Then $1-2c=1/(1+2/b')$ cannot be in $B$, because its reciprocal has fractional part $2c'$ for some $c'\in C$. For $k=1$ the displayed formula gives $1/b=2+2/b'$, ruled out by the same fractional part. For $k=2$ it requires $1/(3-2c)\in C$, hence $1-2c\in B$, again impossible.

These are obstructions to universality for the mixed restrictions. They leave the full description of the attainable sets, as well as other arrangements of the fixed digits, unresolved here.

## 8. Scope and replay

The [prior work discussion on p. 2](https://arxiv.org/pdf/2612.39172v1#page=2) and [Tang's Theorems 1.1–1.2 on pp. 2–3](https://arxiv.org/pdf/2507.15552v1#page=2) concern restrictions of the same parity on the two factors or summands. The mixed conclusions above are proposed proofs for review. No priority claim is made.

- Run `lean -DwarningAsError=true Refine.lean` with Lean 4.37.1. The [three lemmas](Refine.lean) verify the local move over an ordered field given the length inequalities, and the denominator comparison at a contact. They do not formalize the infinite descent or the continued fractions.
- Run `python3 -I -B verify.py` for [exact arithmetic checks](verify.py) of the interval identities, refinements and examples. The finite checks illustrate the argument. They cannot certify infinitude.
