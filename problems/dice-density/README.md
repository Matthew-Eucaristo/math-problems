# One cycle through almost all dice, with nearly every shorter length

[Vadim Genkin, Long non-transitive cycles of dice, Problem 11.1](https://arxiv.org/pdf/2612.35806v1#page=18) asks for the density of a longest cycle and of an optimal cycle packing. The proposed answer to both is **one in the limit**. This proves [Conjecture 11.3](https://arxiv.org/pdf/2612.35806v1#page=19) if the argument below is correct.

Write $N=\binom{2n-1}{n}$. We prove the following stronger statement. For every fixed $A>0$, for all sufficiently large $n$, **every integer length from 3 through $\lfloor(1-n^{-A})N\rfloor$ occurs**. The possible gap at the top still matters for Problem 11.4. We do not prove exact equality of the two optima in Conjecture 11.2.

## What has to be exact

A vertex is a vector of multiplicities on ranks $1,\ldots,n$ summing to $n$. Count ordered wins by $w(x,y)=\sum_{i>j}x_i y_j$. The directed edge test is

$$
w(x,y)=W=\lfloor n^2/2\rfloor+1.
$$

Ties give no wins. We want many short cycles whose edges pass this equality, then we want to join the cycles **without changing either winning count**.

The construction has three steps.

1. Rotate counts down by one place in many blocks of 13 consecutive ranks. Each block returns after 13 steps. On average the rotation earns a small surplus. Fixed ranks create a deficit.
2. Correct the remaining discrepancy one win at a time with independent three-way choices. This partitions most vertices into cycles of length 13.
3. Exchange the heads of two edges to join cycles. The three-way choices let us make both new edges exact. A few longer cycles supply the missing length residues.

The limit argument uses very large $n$. The finite example in `verify.py` instead engineers the needed counts.

## 1. The score ledger

Partition the ranks into consecutive blocks. When the two dice have equal mass $M_b$ in each block $b$, the number of wins across different blocks is $(n^2-\sum_b M_b^2)/2$. Thus their **deficit** $n^2/2-w$ is the sum of $M_b^2/2-w_b$ over blocks. For a fixed block compared with itself this is $\sum_i x_i^2/2$.

In a rotating block let $R$ move the count at rank 1 to rank 13 and every other count down one. To estimate the typical deficit start with independent counts of law $\Pr(X=j)=2^{-1-j}$ for $j\ge0$. The mean, second moment and variance are $1,3,2$. A block of length $L=13$ has

$$
\mathbb E M^2=L^2+2L,\qquad
\mathbb E w(x,Rx)=\binom L2+2(L-1).
$$

Indeed $L-1$ terms are squares and all other products have expectation one. The expected deficit is $(4-L)/2=-9/2$. This holds at every phase. For a shift by two, only $L-2$ squares occur and the expected deficit increases by 2.

In a fixed block of six, group consecutive ranks into three pairs. Mark this block if there is one face in each pair and exactly one of the three faces is on the upper rank of its pair. Use that pair's index as a letter in $\mathbb F_3$. The three patterns are

| Letter | Local faces |
| --- | --- |
| 0 | 2, 3, 5 |
| 1 | 1, 4, 5 |
| 2 | 1, 3, 6 |

Two such patterns give three wins across different pairs. Unequal letters earn precisely one additional win. The mark probability is $p=3/512$. Changing letters preserves the marks, the block masses and the self-deficit.

Take $h=\lceil(\log n)^2\rceil$. Leave the first $h$ ranks fixed as a guard block and rank $h+1$ fixed separately. Use $B=\lfloor\rho n/13\rfloor$ rotating blocks next, then as many fixed sixes as fit and at most five fixed singletons. Here $0<\rho<1$ solves

$$
-\frac9{26}\rho+\left(\frac32-\frac p{12}\right)(1-\rho)=0.
$$

Let $m$ count marked sixes and $\mu=p(1-\rho)/6>0$. Erase the letters, retaining the mark locations, to obtain a **base**. Rotate its rotating blocks simultaneously, keeping the other blocks fixed. For phase $t$ modulo 13 define $r_t=W-w(x_t,x_{t+1})$ using identical letters on both sides. This is well defined and integral. Namely $r_t$ is the sum of the block deficits plus $W-n^2/2$, which is 1 or $1/2$. Thus

$$
\mathbb E m=\mu n+O(h),\qquad
\mathbb E (r_t-m/2)=O(h).
$$

Here and below, before conditioning on the total mass, these estimates refer to the **additive** formulas just given, with the same fixed parity offset. We do not substitute a random total into $W$.

## 2. Which bases suffice?

Call a base good when its guard has positive mass, each count is at most $2h$, some rotating block is nonconstant, $m\ge\mu n/2$, and

$$
0.49m\le r_t\le 0.51m\quad(0\le t<13).
$$

Goodness is invariant under rotation and changing letters. Every good base orbit has size 13 since 13 is prime. A **fiber** comprises this orbit with all $3^m$ letter words at each phase.

We need almost all vertices in **one connected family** of good fibers. Adjacency of fibers here only means that some representatives differ by moving one face to an adjacent rank. The actual directed edges will be constructed later.

Call a die typical if its guard is nonempty, its maximum count is at most $h$, at least $B/2$ rotating blocks are nonconstant and

$$
|m-\mu n|\le n^{4/5},\qquad |r_t-m/2|\le n^{4/5}\quad\text{for every }t.
$$

Under the independent model all failures together have probability smaller than any fixed inverse power for large $n$. Here are details. An empty guard costs $2^{-h}$ and any excessive count costs at most $n2^{-h}$. For the remaining estimates cap each count at $h$ first. Split the fixed guard into singleton terms for these sums. Each independent block now contributes at most $O(h^2)$ in absolute value to each sum. The change in expectations is $O(n(h+1)^2 2^{-h})$ by the geometric tail and the fixed sizes of all nonsingleton terms after the split. The chance that a rotating block is constant is at most the chance its first two counts agree, $1/3$ before capping. Hoeffding's inequality now gives the claim, with exponent at least a constant times $n^{3/5}/h^4$ for the displayed deviations.

Conditioning on total $n$ gives the uniform distribution on dice, since each vector has probability $4^{-n}$ before conditioning. By Stirling the event costs only a factor $O(\sqrt n)$. Thus typical dice have proportion $1-o(n^{-A})$ for every fixed $A$.

### Connecting two typical dice

Order the whole blocks at random. Replace the blocks of the first die by those of the second in this order. Temporarily ignore the total. We can choose the order so at **every** prefix the mass, mark count, nonconstant count and all 13 additive discrepancies differ from their linear interpolations by $O(n^{4/5})$.

Indeed for each statistic the differences are a list of $O(n)$ numbers bounded by $O(h^3)$, allowing the whole guard as one block. A random prefix of length $j$ samples without replacement. The martingale of conditional expectations of the prefix sum, revealing one sample at a time, has increments at most twice this bound. Changing the revealed value can be coupled by swapping two entries of the remaining permutation. Azuma's inequality and a union bound over prefixes and statistics give the desired order.

Repair the mass at each prefix. Add one face at each of the first required number of ranks outside the guard if mass is short. If mass is excessive, remove the required number of individual faces from outside the guard in rank order. There are enough such faces and ranks. This costs $O(n^{4/5})$ individual edits, leaves the guard nonempty and keeps the maximum at most $h+1$. Each edit changes the statistics by $O(h^2)$ at most. Hence the errors remain $o(n)$.

Two consecutive repaired prefixes differ in only $O(h^2)$ faces. The replaced block has at most $O(h^2)$ faces on either side, and the amount of repair changes by at most that much. For removals, inserting or deleting one item in an ordered list changes the multiset of its first $k$ items by at most one replacement. If the repair changes sign both repairs are small.

Pair surplus faces to missing faces and transport them one at a time in unit rank steps. First do moves internal to the guard, then incoming moves before outgoing ones, keeping the guard nonempty. The other moves stay outside. Each coordinate stays between its endpoint bounds apart from at most one passing face. At all times only $O(h^2)$ faces differ from the repaired prefix, with $o(n)$ effect on the recorded statistics. Therefore the path stays good for all sufficiently large $n$. Projecting to fibers and ignoring repetitions proves the connectivity assertion.

## 3. Building and joining the 13-cycles in a fiber

Choose phase zero separately in each good fiber. Use a mask $a_t\in\mathbb F_3^m$ to advance a word $u$ to $u+a_t$ at the next phase. We want weight $r_t$ (the number of nonzero entries) in row $t$ and column sums zero in the field. The first condition gives the required win count by the letter rule. The second closes the cycles after 13 steps. These edges partition the fiber into $3^m$ directed 13-cycles, indexed by the phase-zero word.

We designate six phases for joining cycles within a fiber and seven for joining different fibers. The designation can be any fixed split. We will also use the following properties.

- Each column is zero in at least two of the six internal phases.
- Every pair of internal phases has at least two columns with entry $+1$ in both.
- In increasing rank order of marks, let $d=\lfloor m/100\rfloor$. In all seven external phases the first $d$ columns have entry $+1$ and the next $d$ have entry zero.

To obtain these properties put $+1$ in the first $d$ columns in all seven external rows and in exactly two internal rows per column, cycling through the 15 pairs. Nine ones sum to zero. Leave the next $d$ columns all zero.

Allocate the remaining required weights separately for the two groups of rows. In each group run a pointer cyclically over the remaining $m-2d$ columns. In each row take the required number of successive places, continuing the pointer where the preceding row stopped. Each row needs between $0.48m$ and $0.51m$ places, with no repetitions. The column loads within each group differ by at most one. The internal load lies between 2 and 4 and the external load between 3 and 4, by bounding their averages. In every remaining column we can sign the occupied positions to sum to zero modulo 3. Use cancelling pairs for even load and three ones followed by cancelling pairs for odd load.

### How the exchanges work

Two directed cycles become a single cycle when we exchange the targets of one edge from each, provided the two new edges are allowed. More generally take a tree on disjoint cycles with one such exchange specified per tree edge. If no original outgoing edge is used twice, applying the exchanges in any order joins the cycles. Each next exchange joins distinct components of the forest built so far and still has its original two edges available.

For two cycles in this fiber, let $z$ be their phase-zero word difference. It is the same at every phase. At phase $t$ the new letter differences are $a_t+z$ and $a_t-z$. For each column $j$, choose two internal phases in which $j$ is zero and two distinct columns $b,c$ with entry $+1$ at both phases. Either choice

$$
z=e_b-e_c\ \pm e_j
$$

works at both phases, as does its negative. In each crossed edge one of the two active entries becomes zero, the other stays active, and $j$ becomes active. For instance $(1,1,0)$ crossed with $(1,-1,1)$ gives $(2,0,1)$ and $(0,2,2)$, both of weight two.

These differences span the whole word space. Subtracting the two choices gives $2e_j$ for every $j$. Select a basis from them. Visit all phase-zero words by a reflected ternary Gray path in this basis. Recursively traverse the smaller list forward, backward and forward in the three successive slices of a new coordinate. Consecutive words differ by a signed basis vector. Specify the exchanges along this path, always taking one of the two available phases different from the previous one. Each 13-cycle uses at most two internal edges. The tree observation now joins the entire fiber and leaves **all external edges untouched**.

## 4. Joining neighboring fibers

This step must handle changes in the mark set and changes in the masses of individual blocks.

Suppose two good fibers have representatives differing by a unit rank move. Advance both by the same number of rotations until both phases are external. This is possible since each uses seven of thirteen phases. The moved face is then at two ranks at bounded distance (at most 25), because rotations act by the same permutation inside each block. At most two sixes have different mark status. Write $I$ for the common marked positions and align columns there by actual rank.

First take the two source words equal on $I$, keeping the original letters at noncommon marks. Advance by the respective masks to the original targets. Exchanging the targets gives scores $W+D_1,W+D_2$ with $|D_i|=O(h)$.

Indeed each crossed target can be compared with its own original source and then the other source. The latter substitution moves just one face a bounded distance, since equal changes of the common letters affect both sources identically. Each target count is at most $2h$. Thus only $O(h)$ opposing faces can change their comparisons. This argument does not require equal block masses across the two fibers.

The two errors are independent of the equal common letters chosen. In any comparison a common marked block has three faces on either side. Wins involving just one face in this block and another outside it do not depend on the letter. Its internal score depends only on whether the letters differ. We can therefore change the second source word on $I$ by a difference $z$, carrying the change into its own target, with exactly the following effects.

| Both mask entries | $z$ | First crossed score change | Second crossed score change |
| --- | --- | --- | --- |
| 0 | 1 | 1 | 1 |
| 1 | $-1$ | $-1$ | 0 |
| 1 | 1 | 0 | $-1$ |

In the first crossed edge the difference is the second mask plus $z$, and in the other it is the first mask minus $z$. Each kind of shared mask entry in the table occurs $\Omega(n)$ times. The two ordered mark sets differ in at most two places and their $d$ values differ by at most one, so the designated prefixes overlap except for $O(1)$ positions.

For desired changes $u=-D_1,v=-D_2$, take $k=\max(0,u,v)$. Use the three rows on respectively $k,k-u,k-v$ distinct coordinates. This gives both changes exactly and uses only $O(h)$ positions.

There are at least $3^{|I|}$ candidate pairs for this exchange, indexed by the first source's common letters. On either side different choices give distinct outgoing edges and distinct elementary cycles at this phase. Meanwhile each fiber has polynomially many neighboring fibers. For each of 13 phases there are at most $2n$ possible unit moves, and only the letters of the at most two affected sixes matter to the resulting base. Thus $13\cdot2n\cdot 9$ is an upper bound on its degree.

Take the connected component containing the typical dice and a spanning tree on its fibers. Choose the exchanges greedily along this tree. Even if we reserve a fixed number of additional external edges, only polynomially many choices can be forbidden per tree edge. Together with the internal paths this gives a tree on the elementary cycles. Write $M$ for their number. We have proved

$$
13M\ge (1-o(n^{-A}))N
$$

for each fixed $A>0$. Every connected subtree of $\ell$ elementary cycles gives length $13\ell$. In particular a single cycle occupies almost all dice. Since $c(n)\le \nu(G_n)\le N$, this already answers the two density questions and gives $c(n)/\nu(G_n)\to1$.

## 5. Filling the length residues

We need a bounded number of additional cycles, disjoint from the whole tree, that we can attach near its beginning. Fix $P=13\cdot10000-1$, so $P\equiv-1\pmod{13}$. We will make the additional cycles use an **empty guard**.

### A special typical starting point

Take a typical die with just one face on the last guard rank $h$ and none on rank $h+1$, with some additional properties specified below. Choose its fiber's phase zero at this base, designating phase zero external. Move the guard face one step to $h+1$ for the additional cycles. The static deficit is unchanged.

Use a schedule of $P$ steps. Assign the $B$ rotating blocks as evenly as possible among steps $1,\ldots,P-1$. A block rotates by two at its assigned step, by one at all others including step zero. It returns after the $P$ steps since $P+1$ is divisible by 13. Require a nonconstant block in every assignment group and require that all $P$ resulting letter corrections lie in $[0.49m,0.51m]$.

Here is why we can impose all the requirements simultaneously. Fix the first $h+1$ counts as above and draw all others independently with the same geometric law, conditioning their sum to be $n-1$. This conditioning again costs $O(\sqrt n)$ by stars and bars and Stirling, since the target differs from the mean by $h=o(\sqrt n)$. The fixed ranks only shift the expectations of the ordinary statistics by $O(h)$. For each scheduled step the rotated counts are still independent before conditioning, and by the two-step calculation the expected required correction minus $m/2$ is at most

$$
2\lceil B/(P-1)\rceil+O(h)
$$

in absolute value. The choice of constants gives $2\rho/(13(P-1))<0.006\mu$ (substitute $p=3/512$ in the equation for $\rho$). Thus concentration as in Section 2, simultaneously over the fixed number of steps and the ordinary statistics, gives the claimed interval for large $n$. Every group has linearly many blocks and the nonconstant condition also holds with probability tending to one.

The $P$ bases at the sources of the steps are distinct. In a proper nonempty run of $s$ consecutive steps around the schedule, if some groups take their extra step and others do not, nonconstant blocks would have to return after both $s$ and $s+1$ rotations. This is impossible. If none do, the run consists of step zero alone. If all do, it consists of all steps except step zero, so the shift is $P$. Neither shift is zero modulo 13.

### Closing the longer cycles and attaching them

Use the same first mask as in the special fiber. Its weight is correct since step zero is ordinary and the guard transfer did not change the deficit. On the remaining $P-1$ rows use the cyclic pointer over all $m$ columns to realize the weights. Each column has at least two occupied entries in these rows, by the average load. Sign them to cancel the first entry modulo three. Two signs already realize all three residues and any further signs can be fixed first.

These masks give disjoint $P$-cycles for all initial words. The first edges of the special fiber and this family differ in their bases only by the guard move. The exchange in Section 4 applies with identical masks at phase zero and gives a fixed word difference joining **any** initial word to its translate in the additional family. In more detail, the old guard face loses against the new one while the new face beats the old one. The two errors before adjusting letters are 0 and 1, corrected by the last row of the table.

Reserve the phase-zero edges at the first twelve nodes of the internal Gray path in this fiber before selecting the exchanges between fibers. Attach a distinct additional cycle to each of those twelve nodes as needed. Starting with these consecutive nodes, extend the connected subtree one node at a time, so any number $\ell$ between 12 and $M$ of the original nodes is possible. We obtain every length

$$
13\ell+qP,\qquad 12\le\ell\le M,\quad 0\le q\le12.
$$

For every integer from $156+12P$ to $13M$, choose $q$ for the residue modulo 13. The indicated $\ell$ then exists. For all sufficiently large $n$ the remaining fixed initial interval follows from [Genkin's Theorem 1.1](https://arxiv.org/pdf/2612.35806v1#page=2), which gives every length from 3 through $\lfloor(15n-67)/2\rfloor$. This finishes the argument.

## Verification scope and examples

Run `python3 -I -B verify.py`. The script builds two finite examples whose parameters were chosen for exact balance. The stipulated bounds for good fibers are sufficient for a uniform asymptotic proof. The small examples check the required edges directly.

- For $n=2004$ use thirteen rotating blocks, each with thirteen equal faces and with the thirteen offsets all distinct. Twelve blocks win all $169$ comparisons at each step and the remaining block wins none. The resulting surplus is $929.5$. Four marked sixes, one face on a choice of two initial ranks, thirteen fixed doubles and 1,796 fixed singletons give a deficit $6+0.5+26+898=930.5$. The required correction is two. A hand-balanced array and two Gray paths join $2\cdot81$ elementary cycles. The program traverses all 2,106 distinct dice. Each edge gives 2,008,009 wins.
- For $n=10192$, a 90-step schedule on 91 rotating blocks gives corrections of 400 or 569 among 800 letters. The program joins it to a 13-cycle and checks all 103 edges. It also checks six separate exchanges where a unit move destroys a mark.

The final checker counts strictly smaller opposing faces by binary search on the expanded lists, independently of the block formula. It also enumerates every pair on the two linking edges of the first example. Additional tests cover 24 large mask arrays, 98,120 column choices, 312 comparisons with both parities represented, and 1,274 transfers across block boundaries.

Run `lean -DwarningAsError=true Masks.lean` with Lean 4.37.1. The seven declarations check the letter scores, the internal weight calculation, the external adjustment table and its capacity, two free signs, the balanced load bounds and length residues. Concentration, connectivity, the global construction and the density conclusion have written proofs only. The checks do not establish priority or peer review.
