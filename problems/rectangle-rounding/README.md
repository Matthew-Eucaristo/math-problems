# Four corners suffice, but nearest rounding can lose

**Q425 · proposed answer to [Bodini, §7, p. 22](https://arxiv.org/pdf/2612.13217v2#page=22).** In an $m$ by $n$ table of independent Bernoulli entries with fixed success probability $0<p<1$ and $\ln m=\alpha\ln n+O(1)$ for fixed $\alpha>0$, the expected count of inclusion-maximal all-one rectangles of $x$ columns and $y$ rows is
$$
 \kappa(x,y)=\binom nx\binom my p^{xy}(1-p^y)^{n-x}(1-p^x)^{m-y}.
$$
Extend $F=\ln\kappa$ to real sizes using the Gamma function, as in the paper. Let $(u,v)$ be its maximizing point.

For all sufficiently large $n$, **every integer maximizer** has
$$
 x\in\{\lfloor u\rfloor,\lceil u\rceil\},\qquad
 y\in\{\lfloor v\rfloor,\lceil v\rceil\}.
$$
Thus the answer for the four enclosing corners is yes, including near-ties. For rounding to the closest integer in each coordinate the answer is no, even for arbitrarily large square tables.

## Compare a whole step

Let $L=\ln(1/p)$. We use three facts established in the source. Theorem 4.1 places the real maximum in the interior with $mp^u,np^v$ both of order $\ln\ln n$. Corollary 5.4 puts every integer maximum within bounded distance of it. Lemma 4.3 is used only for the last paragraph below.

Throughout that bounded neighborhood enlarged by two units,
$$
 F_{xx}=-\psi'(x+1)-\psi'(n-x+1)
 -(m-y)L^2\frac{p^x}{(1-p^x)^2}\le -c\ln\ln n,
$$
since the trigamma function is positive on the positive axis. Also
$$
 F_{xy}=-L\left(1+\frac{p^x}{1-p^x}+\frac{p^y}{1-p^y}\right)=O(1).
$$
The first bound holds with rows and columns exchanged. The key is that the mixed derivative stays bounded. Moving from $(u,v)$ to $(u,y)$ therefore gives $F_x(u,y)=O(1)$. If $x\ge u+1$, integrating the derivative across the final unit interval gives
$$
 F(x,y)-F(x-1,y)\le O(1)-c(\ln\ln n)(x-u-1/2)<0 .
$$
For $x\le u-1$ moving one step right gives the same improvement. Both contradict optimality. This proves $|x-u|<1$ and similarly $|y-v|<1$, including when the real coordinate is itself integral.

## Where rounding changes

Write $f=u-\lfloor u\rfloor$. Uniformly over the two candidate rows, for bounded $h$,
$$
 F_{xx}(u+h,y)=-L^2 mp^u e^{-Lh}+o(1).
$$
Indeed the trigamma terms are $o(1)$, $y=O(\ln n)$ and $m p^{2u}=o(1)$. Integrate from $h=0$ to get the derivative, and integrate that derivative from $-f$ to $1-f$. This yields
$$
 F(\lfloor u\rfloor+1,y)-F(\lfloor u\rfloor,y)
 =mp^u((1-p)e^{Lf}-L)+O(1).
$$
A fixed distance away from
$$
 f_*=\frac{\ln(L/(1-p))}{L}
$$
the preferred coordinate is the floor below this threshold and the ceiling above it. The threshold lies strictly between zero and $1/2$ because $1-e^{-L}<L<2\sinh(L/2)$. The same threshold already appears in the shape of the lattice correction in [Corollary 5.6](https://arxiv.org/pdf/2612.13217v2#page=13). The four-corner result does not need separation from it.

For $n=m$ symmetry gives $u=v$. With all three logs in base $1/p$, Lemma 4.3 gives $u=\log n-\log\log\log n+o(1)$. The main term tends to infinity with successive increments tending to zero. Taking the first crossing of each large integer plus any fixed fraction strictly between $f_*$ and $1/2$ therefore supplies an infinite subsequence on which **both** coordinates round up even though the lower corner is closest.

## Reproduce

`python3 -IB verify.py` compares exact integer weights with independent enumeration of binary tables. For a fair $16\times16$ table, $(3,4)$ and $(4,3)$ tie for first. The finite examples illustrate the objective, without asserting a threshold in $n$ for the proof.
