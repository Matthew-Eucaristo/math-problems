# How can a longer path fit in a smaller ASM poset?

**Q323.** Proposed answer to Takeyoshi Kogiso, [Question 7.8](https://arxiv.org/pdf/2612.38378v1#page=11). We give an exact finite minimum over run labels, classify all embeddings and count them for every ambient order. The computation depends exponentially on the number of runs. Run lengths can be supplied in binary.

For example, with three nonempty runs $+^x-^y+^z$ the minimum ASM order is

$$
2+\begin{cases}
x+z & y\le\min(x,z),\\
\max(x,y,z)& y>\min(x,z).
\end{cases}
$$

So $+++---+++$ needs order eight, but $+++----+++$ fits in order six.

## A test using just the word

Write the coordinates of [§7.2](https://arxiv.org/pdf/2612.38378v1#page=10) in the order $(a,d,b,c)$. They are nonnegative integers of sum $n-2$. A point is below another when the first two coordinates are weakly larger and the last two weakly smaller. In signed coordinates $(-a,-d,b,c)$ this is ordinary coordinatewise order. Each upward cover transfers one unit from the first pair of bins to the last pair. A downward cover reverses a transfer.

Split the word into its $r$ maximal constant runs with signed lengths $l_i$. Assign to each run a pair $(u_i,v_i)$ with $u_i$ one of $a,d$ and $v_i$ one of $b,c$. Disallow equal consecutive pairs. Start at displacement $P_0=0$ and put

$$P_i=P_{i-1}+l_i(e_{v_i}-e_{u_i}).$$

For each $i<j$ look at the displacement from traversing a nonempty suffix of run $i$, all intervening runs and a nonempty prefix of run $j$. Convert the displacement to signed coordinates.

* To check for a nonnegative displacement, use the **whole** of each positive boundary run and **one step** of each negative boundary run. Reject if all four signed coordinates are nonnegative.
* To check for a nonpositive displacement, take the opposite extremes. Reject if all four are nonpositive.

These are exact tests. Increasing the length of any positive piece increases the signed displacement weakly in every coordinate. Increasing a negative piece decreases it weakly. The two extremal choices are themselves subpaths. This also rules out returning to the same point.

For each surviving code set $s_k=-\min_{0\le i\le r}P_{i,k}$ in the **original** coordinates and $m=\sum_k s_k$. Then

$$
n_{\min}(\sigma)=2+\min_{\text{surviving codes}} m,\qquad
E_n(\sigma)=\sum_{\substack{\text{surviving codes}\\m\le n-2}}\binom{n+1-m}{3}.
$$

Here $E_n$ counts embeddings with the path vertices labelled in reading order. The empty word has one empty code. For nonempty words at most $4\cdot 3^{r-1}$ codes require testing, each with $O(r^2)$ vector operations. The construction in Kogiso's Theorem 7.5 guarantees existence.

## Why these are all the embeddings

An order-convex embedding must take each consecutive pair to a cover. Every monotone run must use one transfer type. This rigidity is [Kogiso, Lemma 5.5](https://arxiv.org/pdf/2612.42672v1#page=10) in his later paper on simultaneous extensions. Indeed, two different donors or two different recipients allow two first covers towards the endpoint, whereas the interval in the path is a chain. Conversely, a repeated transfer fills its entire interval since only two coordinates change. An immediate reversal revisits a vertex.

In the path order two vertices separated by both signs are incomparable. The two tests enforce exactly that condition. Hence every surviving code gives the right induced order and fills every interval between comparable images. Each physical coordinate is monotone within a run, so its least displacement occurs at a run endpoint. The possible starting points are exactly $s+t$ for $t$ nonnegative of sum $n-2-m$. Stars and bars gives the summand above. Reading the start and the steps recovers both parameters uniquely. To classify images without labels, identify reversed readings when they describe the same oriented path.

## Three runs and an unbounded improvement

Each run needs its length in units of total stock. Suppose $x,z\ge y$. Over the whole word there must be a negative signed coordinate, since the endpoints are incomparable. A coordinate used by the middle run and by either positive run cannot be negative. Thus the middle run uses a coordinate untouched by either positive run. On that side of the transfer both positive runs use the same other coordinate. Its net change has magnitude $x+z$, forcing at least that much stock. Start with $x+z$ units at $a$ and use the transfers $a\to b$, $b\to d$, $a\to b$. Every mixed segment decreases $a$ and increases $d$.

Otherwise start with $x$ units at $a$, $(y-x)_+$ at $b$ and $(z-y)_+$ at $d$. Use $a\to b$, $b\to d$, $d\to c$. The stock sums to $\max(x,y,z)$. A segment crossing just one turn is incomparable by the two different transfer types. In a segment crossing both turns, $a$ decreases, and either $b$ loses units or $d$ gains units since $y>\min(x,z)$. This proves the formula. For $(h,h+1,h)$ the sufficient order in Theorem 7.5 is $2h+2$ while the exact order is $h+3$.

## Reproduction

Run `python3 -IB verify.py`. [The checker](verify.py) also builds the original three-coordinate threshold implications of Definition 7.1, takes transitive closure, and directly enumerates labelled paths by testing all order intervals. This compares 1,785 counts for $2\le n\le8$ and all words of length zero through seven. It recovers the 98 tight bounds and 28 loose bounds in the paper's 126 cases, and tests 1,000 triples of run lengths. For eight vertices the counts of words at minimum orders 5 through 9 are 30, 54, 28, 14 and 2. This is a written proof with finite cross-checks.
