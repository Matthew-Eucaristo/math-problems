# The rarest parking orders through sixteen cars

**Q363 · partial result.** In backgammon parking each arriving car takes its preference. A displaced occupant moves to the first vacancy. [Clifton, Harris and Khaqan, Question 5.1 and Table 1](https://arxiv.org/pdf/2611.29890v1#page=27) ask for the minimum $L_n$ of the number of preference lists producing an order of $n$ cars and for all orders attaining it. Their table ends at ten cars.

Here are the next six proposed exact values. The entries in an order are car labels read from the first parking spot to the last. There are two minimizers at each size from six through eleven. **There is just one at each size from twelve through sixteen.**

| Cars | Minimum | All minimizing orders |
|---:|---:|---|
| 11 | 1,600 | 8 7 6 10 9 5 4 3 2 1 11 &nbsp; or &nbsp; 8 7 6 10 9 5 4 3 2 11 1 |
| 12 | 3,365 | 8 7 6 10 9 5 4 11 3 12 2 1 |
| 13 | 7,326 | 9 8 7 11 10 6 5 4 12 3 13 2 1 |
| 14 | 15,731 | 9 8 7 11 10 6 5 13 12 2 14 4 3 1 |
| 15 | 33,817 | 10 9 8 12 11 7 6 5 14 13 2 15 4 3 1 |
| 16 | 73,305 | 11 10 9 8 13 12 7 6 5 15 14 2 16 4 3 1 |

We also obtain
$$
 L_n < 2.47^n \quad(n\ge1),\qquad
 L_n \ge 136525\cdot 2^{n-17}\quad(n\ge17).
$$
The upper bound sharpens the $e^n$ estimate in [Remark 4](https://arxiv.org/pdf/2611.29890v1#page=15). The lower bound inserts the finite table into the recurrence used in the paper. Neither bound determines the minimum for general $n$.

## A smaller set of orders to average over

Let $r=\lfloor n/2\rfloor$, $s=n-r$. Color the first $r$ arriving cars red and the last $s$ blue. Consider the $r!s!$ outcomes with all blue cars in the first $s$ spots and all red cars in the remaining $r$ spots.

During the red arrivals every fallback lands among the first $s$ spots because $r\le s$. Suppose the red cars request exactly $k$ distinct spots in the last $r$. These are the only occupied spots in that part. Set $h=r-k$, so $h$ red cars are in the first part and $h$ vacancies remain in the last part.

No blue car can ever request a spot in the last part. Its last requester would stay there. The first $s-h$ blue cars may make any of $s$ choices. Each fills one more spot in the first part, keeping its number of red cars unchanged. The last $h$ blue cars must each bump a red car to the last part. They have $h!$ possible sequences of choices. Thus every such red history admits exactly
$$
 s^{s-h}h!
$$
blue continuations.

Choose the $k$ requested spots in the last part. The number of red words is
$$
 \binom rk r!\,[z^r]\,e^{sz}(e^z-1)^k.
$$
The $s$ early spots can each occur any number of times, and each of the $k$ specified late spots must occur at least once. Multiply by the blue count, sum over $k$ and divide by $r!s!$. Since $\binom rk(r-k)!=r!/k!$, the average becomes
$$
 \frac{r!}{s!}s^{s-r}[z^r]\exp\left(s(z+e^z-1)\right).
$$
The minimum is at most this average. The prefactor is one in both parities. With $x=2/5$ and $C=\sqrt{\exp(x+e^x-1)/x}$, nonnegative coefficients bound the average by $C^n$ for even $n$ and $xC^{n+1}$ for odd $n$. We have $C<2.47$ and $xC<1$. The Python check certifies the strict numerical inequality using rational Taylor bounds.

## Counting a particular order

When undoing arrivals let $P$ consist of the labels in occupied spots strictly before the first gap. A full street uses the whole word. With $N$ cars left, write $F(N,P)$ for the number of histories. Car $N$ preferred its final spot. Reopen each possible spot $j$ in $P$. The new active word is $P$ truncated just before $j$, with $N$ replaced by the label formerly at $j$ if $N$ occurs in this shorter word. Call this $P_j$.

If $N$ was beyond the active part, it might also have parked there directly. This is the only further possibility because a bump cannot pass the first gap. Hence
$$
 F(N,P)=\sum_{j=1}^{|P|} F(N-1,P_j)+\mathbf{1}_{N\notin P}F(N-1,P),
 \qquad F(N,())=1 .
$$
Omit the last term when $N$ belongs to $P$. This proves by induction that the rest of the arrangement does not affect the count. See [Q367](https://matthew-eucaristo.github.io/math-problems/explore/q367.html) for a worked example.

If $P$ has length $k$, then $F(N,P)\ge L_k$. Let all cars beyond the gap request their own spots directly, and run any successful history on the $k$ active cars in their relative arrival order. Applying this observation to each reopening on a full street gives $L_n\ge\sum_{k=0}^{n-1}L_k$, where $L_0=1$. Through 16 the proposed minima sum to 136,525. Iterating proves the stated lower bound.

## Why the finite search cannot discard a winner

[bound.cpp](bound.cpp) assigns the largest label to each possible position, then the second largest to each vacant position, and so on, in its `descending` mode. Its other mode fills positions successively from the left. At a node a zero is a position with no label fixed yet.

For a partial word lower-bound every summand of the recurrence.

* If $N$ has a known position, make the prescribed replacement, copying a zero when the new label is unknown.
* Otherwise keep the truncated word. For a completion in which $N$ lay in a blank to the left of $j$, that blank will have acquired a label. Leaving it unspecified relaxes this condition.
* Include the direct-arrival term only when $N$ is certainly outside. This holds if the word is fully specified and lacks $N$. In descending mode it also holds when the word has at least one specified label but lacks $N$, since all remaining blanks are smaller than every specified label. Truncation and replacement preserve this property.
* A word of length $k$ may always use $L_k$ as an additional lower bound when that smaller size is already solved. In particular a word entirely of blanks uses this bound, or zero at the fresh root. Every fully specified word gives the exact value.

The sum remains a lower bound even when different branches achieve their minima at incompatible completions. Prune only when the bound is **strictly greater** than the current cap. In the two modes of bound.cpp each starting cap must be witnessed or improved by an actual completed word or the program fails. This preserves all ties. Small entries in the cache are reused only after comparing their full keys. Through sixteen the largest full count is at most $C_{16}=35,357,670$ by [Theorem 1.6](https://arxiv.org/pdf/2611.29890v1#page=5), since compressing past the first gap only removes options. This fits the counters used for the recursion.

### Sixteen cars

[next.cpp](next.cpp) uses descending order. Split the search by the spot occupied by car 16. This label is stored separately, so the other fifteen labels and a blank each fit in four bits. After undoing the last arrival, all active words have length at most fifteen. The code uses the preceding minima from bound.cpp for these smaller words. Once the first $i$ summands have been evaluated, the remaining ones contribute at least $L_i+\cdots+L_{15}$. The code tests the sum of both parts against 73,305. The displayed order witnesses that cap for the search as a whole.

The [saved counts](search16.txt) cover all sixteen spots and 10,396,725,676 search nodes. Only spot 13 yields a completion at or below the cap. The claim of uniqueness at sixteen rests on this one branching order. The independent replay below checks the count for the winner.

## Independent checks and limits

* `python3 -IB verify.py` parks the cars forward for all words through seven, checks all orders through eight and tests the restricted average. For **every displayed order** it physically reopens spots, enumerates the distinct preference lists and runs every list forward. This confirms attainability. The claim of minimality for the larger sizes requires the C++ search.
* Compile with `c++ -O3 -std=c++17 bound.cpp -o bound` and run `./bound 15 descending`. It uses about 1 GiB for a fixed-size cache. Run `./bound 15` for the other branching order. Sizes are solved in order from one. The two modes write A through F for car labels 10 through 15. For fifteen cars both orders find exactly one winner. The descending search visits 1,442,560,865 nodes at that size and the other visits 1,560,267,093. For a short replay use 11 in place of 15.
* A separate [dense.cpp](dense.cpp) evaluates **all** permutations without pruning. It indexes every shorter injective word by its lexicographic rank, updating the rank for every possible replacement of the largest label. It checks both the permutation count and the sum of the preimage sizes, which must be $n^n$. Compile with `c++ -O3 -std=c++17 dense.cpp -o dense`. Try `./dense 11` first. The full `./dense 13` needs about 5.3 GiB and visits all 6,227,020,800 orders at size thirteen. It agrees on every minimum and tie through thirteen. At fourteen and fifteen only the pruned approach is used.

* For sixteen, compile with `c++ -O3 -std=c++17 next.cpp -o next` using GCC or Clang. Each run uses about 2 GiB. Run the following in the problem directory to compare the results with the saved counts, omitting machine-dependent timings.

```sh
for j in $(seq 1 16); do ./next 16 "$j" 73305 || exit 1; done > replay.txt
sed 's/ seconds .*//' replay.txt | diff -u search16.txt -
```
