# Degree–eccentricity extrema with prescribed maximum degree

[Darja Rupnik Poklukar, arXiv:2612.16448v1, §7](https://arxiv.org/pdf/2612.16448v1#page=14) asks about optimal diameters, the range $0<b<1$, dependence on the exponents and minimization. The arguments below are independent extensions of the paper's results. They have no formal verification or peer review.

For trees of order $n$ and exact maximum degree $3\le\Delta\le n-1$, write

$$
I(T)=\sum_v d(v)^a\operatorname{ecc}(v)^b,\qquad c=\Delta-2.
$$

We assume $a<0,b>0$ unless specified. The degree-two case has only the path.

## 1. All positive eccentricity exponents

Every maximizer is a caterpillar, even for arbitrary real $a$. To see this, take a diameter $u_0\ldots u_D$. A vertex at depth $t$ off $u_i$ has eccentricity $t+\max(i,D-i)$ by Lemma 2.1 of the paper. If some off-path vertex is internal, take a deepest such $x$, with $s\ge1$ leaf children and eccentricity $e\le D-1$. Move all its children to $u_0$ as in Lemma 3.1. The degrees of $x,u_0$ swap. Every unmoved vertex retains its distances to both old endpoints, so its eccentricity cannot decrease.

Crucially, **the opposite endpoint $u_D$ also gains**. Write $f(z)=z^b$, $h(z)=f(z+1)-f(z)$ and $w=(s+1)^a$. The new eccentricities of $u_D$, the moved leaves and $u_0$ are respectively $D+1,D+1,D$. Counting $x,u_0,u_D$ and the children gives

$$
\begin{aligned}
I(T')-I(T)&\ge s[f(D+1)-f(e+1)]+h(D)-(1-w)[f(D)-f(e)]\\
&=(s-1)[f(D+1)-f(e+1)]+2h(D)-h(e)+w[f(D)-f(e)].
\end{aligned}
$$

For $b\ge1$, $h$ is nondecreasing. For $0<b<1$, integrate the derivative over unit intervals. Since $e\ge D/2$, $(D+t)/(e+t)\le2$ for $0\le t\le1$, giving $h(e)\le2^{1-b}h(D)<2h(D)$. Both cases give strict improvement.

For $a<0$ the paper's canonical order also extends to all $b>0$. Put

$$
K=n-D-1=qc+r,\quad 0\le r<c,\qquad
\left\lceil\frac{n+c-1}{c+1}\right\rceil\le D\le n-c-1.
$$

The interval is exactly $c\le K\le c(D-1)$, the capacity condition for caterpillars. Fill the internal path positions in descending order of eccentricity $E_j=D-\lceil j/2\rceil$, giving $c$ extra leaves to each of the first $q$ and $r$ to the next if needed. Denote the result by $C_D$.

Indeed the contribution at eccentricity $z$ with $k$ new leaves is $(k+2)^a z^b+k(z+1)^b$. Strict convexity in $k$ excludes two partially filled positions by varying their counts with fixed sum. A full position already exists and stays full in this variation. For $k>l$, the derivative in $z$ of the difference of these contributions divided by $bz^{b-1}$ is

$$
(k-l)(1+1/z)^{b-1}-[(l+2)^a-(k+2)^a]>0.
$$

The first term exceeds $1/2$ for $z\ge1$. The bracket is at most $2^a-3^a<1/2$ by convexity and $3^a>4^a$ (use $u-u^2\le1/4$ with $u=2^a$). Thus swapping an inversion strictly improves the value. Only one equal-eccentricity pair can have unequal counts, and reflection interchanges its two choices. This proves uniqueness up to isomorphism among caterpillars at each diameter. Global maxima are exactly the highest scoring $C_D$.

## 2. At most four candidates per unit of excess degree

For $(a,b)=(-1,1)$ set $A(k)=k+1/(k+2)-1/2$. By summing the path and the attachment increments $k+A(k)z$ (Proposition 5.1),

$$
F(D)=I(C_D)=\frac{3D^2+12D+(D\bmod2)}8+K+
 A(c)\left(qD-\left\lfloor\frac{(q+1)^2}4\right\rfloor\right)
 +A(r)\left(D-\left\lceil\frac{q+1}2\right\rceil\right).
$$

Split the feasible interval modulo $2c$. Within each class $r$, the parity of $q$, and the parity of $D$ are fixed. Substitute $q=(n-1-r-D)/c$. The coefficient of $D^2$ is

$$
3/8-A(c)(1/c+1/(4c^2))<0
$$

since $A(c)/c=1-1/(2(c+2))\ge5/6$. Thus for each nonempty class $D=d+2cj$, $0\le j\le m$, keep all entries if $m<2$. Otherwise put $u,v,w$ equal to its first three scores. Keep the floor and ceiling of

$$
j_* = \tfrac12-(v-u)/(w-2v+u)
$$

clamped to $[0,m]$. These contain every class maximum by completing the square. Return all retained diameters with largest score. This uses at most $4(\Delta-2)$ candidates regardless of $n$. For example $n=36,\Delta=4$ gives precisely $31,33$, both scoring $516$.

## 3. Dependence on the exponents

Fix $a,b,\Delta$ as $n$ grows. Put $p=b+1$, $P=2^a(1-2^{-p})$, $L=c+\Delta^a-2^a$, $s=1+1/(2c)$ and $y=sx-1/(2c)$. Define

$$
H(x)=\frac2p[(P+L)x^p-Ly^p],\qquad
R=\left(\frac{P+L}{Ls}\right)^{1/b}.
$$

Every maximizing diameter satisfies

$$
D=n x_*+O(1),\qquad x_*=\begin{cases}1&R\ge1,\\
1/[2c(s-R)]&1/2<R<1,\\1/(c+1)&R\le1/2.
\end{cases}
$$

The maximum is $n^p H(x_*)+O(n^b)$. In particular $a=-1,b=1$ gives $x_*=15/16$ at degree three.

For the proof let $x=D/n$. The internal path eccentricities run twice from $\lceil D/2\rceil$ to $D-1$ except for a possible single center. The full groups run twice from $D-\lfloor q/2\rfloor$ to $D-1$ with at most one extra group. Their increment at $z$ is $Lz^b+c[(z+1)^b-z^b]$. The second term telescopes. Summing by integrals on $[x/2,x]$ and $[y,x]$ gives $I(C_D)=n^p H(x)+O(n^b)$ uniformly, since each endpoint rounding costs $O(n^b)$.

For a sharper location estimate, compare feasible neighbors $D,D+2c$. In the paired path sum the upper exclusive endpoint advances by $2c$ and the lower by $c$. In the paired group sum the corresponding shifts are $2c$ and $2c+1$ because $q$ drops by two. Subtracting sums by their endpoints therefore gives

$$
I(C_{D+2c})-I(C_D)=2c n^b H'(x)+O(n^{b-1}).
$$

Indeed each shifted endpoint term at $nt+O(1)$ equals $n^bt^b+O(n^{b-1})$ by the mean value theorem, uniformly since $x/2,y\ge1/[2(c+1)]$. The telescoping corrections, path endpoints, single center correction, odd full group and partial group change by only $O(n^{b-1})$ because their counts and coefficients stay fixed.

Now $H'(x)=2x^b[(P+L)-Ls(y/x)^b]$. On $[1/(c+1),1]$, $y/x$ increases from $1/2$ to $1$.
Hence the derivative changes sign from positive to negative at the stated interior solution, or has constant sign inside with the indicated boundary optimum. The bracket has strictly negative derivative bounded away from zero on this compact interval. Thus $|H'(x)|$ is bounded below by a positive constant times $|x-x_*|$. Outside a sufficiently large constant distance from $nx_*$, stepping toward it in the same residue class improves the score, by the difference estimate. Such a step is feasible there since the feasible endpoints differ from the scaled interval endpoints by $O(1)$. This proves the claim including both transition cases.

For finite $n$ and fixed $a$, ties can occur at only finitely many positive $b$. For distinct diameters subtract the two scores grouped by eccentricity. This is a sum of at most $n-1$ exponentials in $b$ with distinct rates $\log z$. Its highest rate has nonzero coefficient because only the larger diameter contributes there. With $m$ nonzero terms it has at most $m-1$ distinct real roots by dividing by the lowest exponential, differentiating and applying Rolle's theorem inductively. Between the pooled pairwise roots the winner is constant. This does not give closed forms for all transition exponents.

## 4. Exact minimization by a diameter path

The following polynomial dynamic program works for arbitrary real $a,b$ in an exact arithmetic and comparison model. It gives a recursive description of all minimizers. A simpler structural classification remains open here.

Try each diameter $2\le D\le n-\Delta+1$ (Lemma 2.2). Fix a path of length $D$. At each internal position $i$ allow branches of depth at most $h=\min(i,D-i)$ with root eccentricity $e=\max(i,D-i)$ at the path vertex. These constraints are necessary by distances to the endpoints and sufficient since for $i\le j$ the distance between attached vertices is at most $i+(j-i)+(D-j)=D$. Each step away from the path adds one to eccentricity.

Use tables indexed by subtree size through $n$ and a bit recording whether degree $\Delta$ occurs. Absent entries cost infinity. Multiply tables by minimizing the sum of costs over splits of size and Boolean OR of bits. The identity has only size zero, bit false, cost zero. Write $[m,f,w]$ for a single entry of size $m$, bit $f$, cost $w$.

Let $N(t,h,e)$ describe a vertex with $t$ reserved edges ($2$ on the path, $1$ to a parent off it), remaining depth $h$ and eccentricity $e$. Take the entrywise minimum over $t\le d\le\Delta$ of

$$
[1,d=\Delta,d^ae^b]\ \cdot\ N(1,h-1,e+1)^{d-t}.
$$

At $h=0$ allow only $d=t$, with the empty product equal to the identity. For each $D$ multiply $[2,\mathrm{false},2D^b]$ by the $D-1$ path tables above and read size $n$, bit true. Minimize across $D$.

Induction on depth proves the recurrence because deleting the vertex separates exactly $d-t$ independent child trees, and every allowed combination reassembles into a valid rooted piece. The path product exhausts all trees with that diameter. Retaining all minimizing choices permits reconstruction up to duplicate representations. There are $O(n^2)$ vertex tables, each using $O(\Delta)$ successive child products shared across degrees. Each product costs $O(n^2)$, giving $O(\Delta n^4)$ operations including path products, excluding enumeration of outputs.

## Verification

Run `python3 verify.py` with Python 3.9+ and assertions enabled. Leaf insertion and rooted encodings enumerate all unlabelled trees through order 12, checking counts at each order. For every non-path degree class the script checks the inverse-index minimum, canonical scores and complete maximizer set with rational arithmetic. For $a=-1,b=1/2$ integer square-root intervals separate all noncanonical trees from the best canonical score. A separate exact sweep compares the shortlist with every feasible diameter for the parameter grid in the script. These finite checks do not certify the asymptotic estimates or the proofs.
