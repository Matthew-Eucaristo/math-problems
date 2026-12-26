# The shortest binary witnesses for the prefix bound

[Khaziev, Section 5](https://arxiv.org/pdf/2612.34732v1#page=6) asks how short the binary example in the paper can be. Write $d(w)$ for the fewest nonempty palindromes whose concatenation is $w$, with $d(\epsilon)=0$. We want every prefix to have cost at most $n$ and some factor to cost $2n-1$.

**Proposed answer, with finite computational steps.** For $n=1,2,3,4,5$ the shortest lengths are respectively $1,7,14,24,32$. For every $n\ge6$ the shortest length is
$$
\boxed{9n-12}.
$$
This saves five letters on the paper's $9n-7$ construction for $n\ge6$. The key to the odd case is that a binary word which attains a certain maximum cannot attain it again six or any positive multiple of six letters later.

## Two facts about short pieces

Put $U(0)=0$, $U(11)=5$ and otherwise for positive $l$ put
$$
U(l)=\lfloor l/6\rfloor+\lfloor(l+4)/6\rfloor+1.
$$
We use the following bounds. The first is the upper half of [Ravsky, Theorem 1](https://arxiv.org/pdf/1004.1278v1#page=2). We include a separate finite-state proof of both.

1. Every binary word of length $l$ has cost at most $U(l)$.
2. **No repeated maximum.** If $|v|=6s+2$, $s\ge2$, and $d(v)=2s+2$, then for every $t\ge1$ and every binary $z$ of length $6t$,
   $$
   d(vz)\le 2s+2+2t-1.
   $$

In particular a word of cost at least $k$ needs at least $L(k)$ letters, where $L(0),\ldots,L(5)$ are $0,1,2,6,8,11$ and
$$
L(k)=3k-4+(k\bmod 2)\qquad(k\ge6).
$$
This just inverts the bound $U$.

## Lower bound

Truncate immediately after a factor $y$ of cost $2n-1$, so the remaining word is $xy$. By [Saarela's inequality, quoted as Lemma 1](https://arxiv.org/pdf/2612.34732v1#page=1),
$$
2n-1=d(y)\le d(x)+d(xy)\le d(x)+n.
$$
Thus the total length is at least $L(n-1)+L(2n-1)$. This gives the claimed values at $n=1,2,4,5$ and for every even $n\ge8$. At $n=3,6$ it gives 13 and 41. To meet either bound, both pieces must be shortest possible. The finite check below rules this out.

### Why odd sizes need an extra letter

For odd $n\ge7$ the bound is $9n-13$. Suppose it is attained. Then
$$
|x|=3n-7,\qquad |y|=6n-6,\qquad U(|x|)=n-1.
$$
In an optimal factorization of $xy$ the cut between $x$ and $y$ must be inside a palindrome, since otherwise $d(y)\le n$. Say this palindrome is $bc$ with $b$ a nonempty suffix of $x$ and $c$ a nonempty prefix of $y$. If $r$ blocks precede it then at most $n-1-r$ follow, so $d(c)\ge n+r$.

If $|c|\le |b|$, its cost is at most $U(|x|)=n-1$, impossible. Hence $c=P b^R$ for a nonempty palindrome $P$, with $R$ denoting reversal. But $d(c)\le1+d(b)\le n$. This forces $r=0$, $b=x$ and $d(c)=n$. Now
$$
|P|=|c|-|x|\ge L(n)-(3n-7)=4.
$$
Deleting $P$ from the start of $y$ leaves cost at least $2n-2$, requiring at least $6n-10$ letters. Thus $|P|\le4$ as well.

Write $y=P x^R z$. The word $x^R$ has length $3n-7=6s+2$ with $s=(n-3)/2\ge2$ and cost $n-1=2s+2$. The appended part $z$ has length $3n-3=6t$ with $t=(n-1)/2$. The no-repetition bound gives $d(x^R z)\le2n-3$, a contradiction. This proves the required lower bound.

## Construction

In the small cases concatenate the two columns $x,y$ below. The last column is the high-cost factor.

| $n$ | $x$ | $y$ |
| ---: | --- | --- |
| 1 | empty | `0` |
| 2 | `0` | `010011` |
| 3 | `011` | `01011001011` |
| 4 | `001101` | `001011000100101100` |
| 5 | `11010011` | `010110010110010001110100` |

For $n\ge6$ put $t=\lfloor n/2\rfloor-3$. Parenthesized blocks with exponent zero disappear.

| Parity | $x$ | $P$ | $z$ |
| --- | --- | --- | --- |
| Even | $1101000(110100)^t11101$ | $00$ | $10001011(100101)^t10001011$ |
| Odd | $(001101)^{t+1}001110100$ | $0110$ | $(101100)^{t+2}01011$ |

Set $y=P x^R z$ and $W=xy$. Here $|x|=3n-6$, $|y|=6n-6$. For example at $n=6$ the word has 42 letters and its final 30 letters need 11 palindromes.

To bound the prefix costs write $xP x^R=AA^R$, where $A$ is $x$ followed by the first half of $P$. Every proper prefix of $A$ costs at most $n-1$ by $U$, since its length is at most $3n-6$ for even $n$ and $3n-5$ for odd $n$. The recurrence check below gives
$$
\max_{u\text{ prefix of }z}d(u)\le n-1,\qquad d(y)=2n-1.
$$
This suffices by [Khaziev's embedding lemma](https://arxiv.org/pdf/2612.34732v1#page=3). Indeed $A$ itself costs at most $n$. Moving into $A^R$ gives a proper prefix of $A$ followed by a palindrome. Moving into $z$ gives the palindrome $AA^R$ followed by a prefix of $z$.

### A finite verification for every exponent

For a word $w$ let $D_i=d(w[0:i])$. Set $D_0=0$ and take $D_i=1+\min D_{i-l}$ over the lengths $l$ of nonempty palindromic suffixes of that prefix. This also checks the five small examples.

For both $y$ and $z$ we check that there is no palindrome of length six or seven. This excludes every longer palindrome by stripping equal ends. A sufficient state is therefore the last six letters, the last five $D$ values minus the current one, and the running maximum minus the current value. Appending a letter updates the state and determines the cost increment, or flags a forbidden length.

For transparency, the following are the complete repeat checks. At $t=5$ use each indicated prefix, append its indicated block and check that the state is unchanged and the cost rises by two. Here $u=001011$, $v=100101$, $h=101100$ and $c=000101110001011$.

| Part | Prefix at the insertion point | Insert |
| --- | --- | --- |
| Even $y$ | $0010111\,u^5$ | $u$ |
| Even $y$ | $0010111\,u^5 c v^5$ | $v$ |
| Even $z$ | $10001011\,v^5$ | $v$ |
| Odd $y$ | $0110001011100\,h^{13}$ | $h$ |
| Odd $z$ | $h^7$ | $h$ |

The check also runs the entire words for $0\le t\le5$. Beyond 5, incrementing $t$ inserts one copy at each even insertion point or two copies at the odd $y$ point and one at the odd $z$ point. Equal normalized states mean the continuation is identical up to the additive shift, also at later insertion points. Thus $d(y)$ rises by four and the maximum for $z$ rises by two, just as required when $n$ rises by two.

## Finite-state proof of the two bounds

Replace $D$ by $D^*$, the same recurrence with permitted suffix lengths at most eight. This gives an **upper** bound on actual cost since it restricts the available decompositions. At each length store the last seven letters and the last eight costs, using shorter records until these exist. To append a bit, inspect the old tail followed by that bit, compute the new cost as above and discard obsolete entries.

For equal letter tails, delete any vector dominated coordinatewise by another. The update is monotone in all costs and commutes with adding a common constant. The retained vectors are attainable and every discarded vector is bounded by one retained for the same tail. Denote this table at length $l$ by $R_l$ and write $R+2$ for adding two to all costs. The initial table has the empty tail with vector $(0)$. Exact comparisons give

- $\max D^*_l=U(l)$ through length 29 and $R_{29}=R_{23}+2$.
- At lengths 14, 20 and 26, keep only vectors with maximal last entry, subtract that entry and take their union. The four tails are 0001011, 1110100, 0110100, 1001011. All have vector $(-3,-3,-2,-2,-2,-1,-1,0)$.

The table identity extends the first bound by induction. Those three lengths also represent all $6s+2$ with $s\ge2$, using the same identity. If an actual word reaches the maximum, its capped cost reaches it too. Any dominating vector also has that last entry. Thus the four normalized states suffice for an upper bound on all continuations.

Starting with these four states, call the tables after $j$ more letters $S_j$. The maximum last entries at $j=6,12,18,24,30$ are respectively $1,3,5,7,9$, and $S_{30}=S_{24}+2$. The same induction proves the second bound.

### The two exceptions and independent checks

Run `python3 -I -B verify.py` with Python 3.10+ and assertions enabled.

- `main_bound` checks both identities of whole tables, including all retained vectors. `cross_check` independently uses newest-first normalized differences without coordinatewise pruning. It closes two sets of 8,346 states under six more letters with cost shift two, one for each bound.
- For $n=3$ and 6, `exceptions` generates words of the necessary costs and lengths by appending bits. It discards a prefix only if its exact cost plus $U$ of the remaining length falls short. Concatenation proves this pruning safe. For lengths $(2,11)$ there are $2\cdot4$ candidate pairs, and for $(11,30)$ there are $4\cdot50$. Each concatenation has a prefix of cost greater than $n$.
- `family` checks the finite repeat certificates. `regression` independently tracks palindromic suffixes for every constructed witness through $n=60$.

The finite comparisons are part of this computer-assisted proof. There is no claim of a full formalization, peer review or priority.
