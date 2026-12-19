# A positive cost gap for envy-free conversion

[Rong Luan, Minming Li and Xiaohui Bei, final discussion](https://arxiv.org/pdf/2612.18418#page=8) ask about minimizing the number of conversions or the total value lost. Both objectives are strongly NP-hard, even with identical positive integer values, retention $\alpha=1/2$, and a promise that the optimum is positive. In fact, for every fixed $0<\varepsilon<1$, a polynomial-time $(1-\varepsilon)n$ approximation for large $n$ would imply P = NP.

## Construction

Start with positive integers $w_i$ of total $mB$. The question is whether they pack into $m$ bins of load $B$. For any $k\ge2$, take $n=m+k$ agents with identical values. Give the original goods values $4w_i$, add $k$ goods of value $4B$ and one small good of value 1. Conversion halves a good's value and lets it be divided in arbitrary real proportions. Envy-freeness here means equality of all bundle values.

* If the packing exists, use the $m$ bins and give one added large good to each other agent. Convert just the small good and distribute it equally. The cost is one conversion and the value lost is $1/2$.
* In any envy-free allocation that leaves even one added large good intact, every agent must receive at least $4B$. Before conversions the total is $4nB+1$. Converting any large or original item would lose at least 2, which is impossible. Each agent's contribution from these intact items must now be at least $4B$, since it is a multiple of four and the small good contributes at most one. The total forces equality. All $k$ added large goods occupy separate agents, leaving a packing of the original items. The small good must be converted.
* Otherwise all $k$ added large goods are converted. That costs at least $k$ conversions and destroys at least $2kB$ of value. Converting everything and splitting equally always gives a feasible allocation.

Loss is measured once in the common valuation. Summing losses over agents multiplies both optima by the same $n$.

For example, with two original bins, $B=4$ and four extra agents, $(1,2,2,3)$ gives minimum conversion count 1. Replacing these numbers by $(1,1,1,5)$ gives 5. Exact enumeration gives losses $1/2$ and 42, respectively.

## Complexity consequence

Use [3-PARTITION with $B/4<w_i<B/2$](https://hardness.mit.edu/drafts/2023-03-13.pdf#page=170), so a bin of load $B$ necessarily contains three items. Its strong NP-hardness is the external complexity input. Choose $k$ a fixed integer multiple of $m$ large enough that $k>(1-\varepsilon)(m+k)$. The item and agent counts grow linearly. Writing the identical valuations once per agent still takes polynomial space. The original values scale by four. The gap separates the two answers using either objective. For value loss, the ratio is at least $4kB$. This proves the stated consequence even when the approximation algorithm is only required to work on positive optima.

## Verification

**Conversion.gap** proves the dichotomy for every legal fractional plan. **Conversion.one_split** constructs the one-conversion witness. **Conversion.feasible** proves feasibility and **Conversion.decision** proves equivalence with the original packing question. The cost and twice the lost value are integers. Formalization covers the reduction and its quantitative gap. The complexity implication uses the cited hardness theorem and the size argument above.

~~~sh
(cd problems/f3-forest-edge-indifference && lake env lean -DwarningAsError=true ../conversion-gap/Gap.lean)
python3 problems/conversion-gap/verify.py
~~~

For 90 small instances the independent verifier compares all ways to convert the items to direct bin assignments. It explores unordered loads of indivisible items. A state can be completed exactly when no load exceeds the final mean, since the converted pool can fill the deficits. All comparisons use integers, including for the half-unit loss.
