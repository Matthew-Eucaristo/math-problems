# Five generating functions from two short automaton transients

Robert Price's OEIS sequences study elementary cellular automata on the integer line. Initially only position zero is on. Each cell reads its old left, center and right bits $l,c,r$, then takes bit $4l+2c+r$ of the rule number, counting bit zero at the low end.

**Index warning.** The ordinary generating functions proposed by Colin Barker hold. All five homogeneous recurrences work for $n>5$. Each fails at $n=5$ under the earlier starting range printed in the OEIS entry. The public Left to Solve descriptions already identify that issue. The Lean targets inspected still included the earlier ranges. These are independent derivations of the corrected formulas.

## What the two rules do

The diagram shows only positions $-t$ through $t$ in row $t$. On the infinite line, every omitted cell is off at time zero and **on** from time one. This follows inductively since both rules take 000 and 111 to 1. Clamping the outside to zero gives a different calculation.

```text
 t    Rule 169      Rule 233
 0       1             1
 1      000           000
 2     00101         10101
 3    0000111       1110111
 4   001101111     111111111
 5  00010111111   11111111111
```

### Rule 169 gives a constant middle digit after time four

The center and everything to its right are on at time five. Both 011 and 111 give 1, so this ray stays on forever. Thus the middle digits start $1,0,1,0,0$ and then are all ones. Their generating function is $1+x^2+x^5/(1-x)$. Reading the prefix through time $n$ in base $b$ multiplies the preceding value by $b$ and adds the next digit. Therefore
$$\sum_{n\ge0}a_n x^n=\frac{1-x+x^2-x^3+x^5}{(1-x)(1-bx)}.$$
Use $b=10$ for [A267588](https://oeis.org/A267588) and $b=2$ for [A267589](https://oeis.org/A267589).

### Rule 233 fills the entire line at time four

Once the line is all ones, it stays that way. Reading the cone in base $b$ gives $1,0,b^4+b^2+1,(b^7-1)/(b-1)-b^3$ through time three, then $(b^{2n+1}-1)/(b-1)$ for every $n\ge4$. The latter expression is a linear combination of $(b^2)^n$ and $1$, so the denominator $(1-x)(1-b^2x)$ kills all coefficients starting at six. Multiplying through degree five gives the following numerators.

| Sequence | Base | Numerator |
|---|---:|---|
| [A267876](https://oeis.org/A267876) | 10 | $1-101x+10201x^2+89910x^3-100000x^5$ |
| [A267877](https://oeis.org/A267877) | 2 | $1-5x+25x^2+14x^3-32x^5$ |

For [A267882](https://oeis.org/A267882) count all on cells inside the cones through row $n$. A solid cone would contain $(n+1)^2$ cells. Exactly three, two and one are missing from rows one, two and three. The counts start $1,1,4$ and then equal $(n+1)^2-6$ for $n\ge3$. Add corrections $6,3,1$ at indices $0,1,2$ to the quadratic $n(n-1)+3n-5$. Summing powers and exponential powers respectively gives
$$\sum_{n\ge0}a_n x^n=\frac{1-2x+4x^2-x^5}{(1-x)^3},$$
$$\sum_{n\ge0}a_n\frac{x^n}{n!}=e^x(x^2+3x-5)+x^2/2+3x+6.$$
The second identity verifies Stefano Spezia's exponential formula.

In each ordinary series the coefficient at degree five of the numerator is nonzero. That coefficient is precisely the amount by which the homogeneous recurrence misses at index five. For instance $3\cdot20-2\cdot10=40$ while the binary prefix 101001 equals 41.

## Replay

[Tails.lean](Tails.lean) proves the infinite background and both persistent tails using the bit rules. It leaves the series manipulations to the written proof. [verify.py](verify.py) starts on a wide interval, discards its boundaries at every step and checks 101 coefficients of each series. Run `lean -DwarningAsError=true Tails.lean` and `python3 -I -B verify.py`. The optional argument to the Python script is a path to an OEIS export containing `seq`.

These notes adapt statements from the OEIS Foundation and contributors under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The proofs and checks were added here. No priority or upstream acceptance is claimed.
