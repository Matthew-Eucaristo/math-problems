# Generating all roots of the clustering forest

Myles Dugas and Mélodie Lapointe ask how to obtain all the roots in their forest in [*Standard factorization of clustering words*, §5, PDF p. 13](https://arxiv.org/pdf/2612.37639v1#page=13). Here is a parametrization by integer compositions and block orders. It generates exactly the roots, without computing a standard factorization or enumerating all words. This is an algorithmic answer to the question in v1. No priority claim is made.

## The construction

Fix the ordered set of letters actually used, of size r, and a length n at least two. Use ranks 0 through n−1. For every choice of r **positive** counts summing to n and every ordering of the r letters, do the following.

1. Write the column F of letters in increasing order with the given counts. Write the column L with the same letters grouped in the chosen order.
2. Send the j-th occurrence of each letter in F to its j-th occurrence in L. Call this permutation T. Form the orbit of 0 under T and discard the choice unless the orbit has length n.
3. Put a mark on the **last rank of each block in F**, including n−1. Split the orbit just before rank 1. Keep the choice exactly when both parts contain a mark.
4. Read F in orbit order, starting at 0. This is the output word.

For example, with F = aabcc and L = ccbaa, T fixes rank 2 and the choice is discarded. With F = abc and L = cab we have the orbit below. All three ranks are marked, so we output abc.

```text
first arc      second arc
0*          |  1* → 2*   → back to 0
a              b    c
```

The work per choice is linear in n with block offsets. Hence the time is O(n · r! · binom(n−1,r−1)) for a fixed support, polynomial in n for fixed r. For a larger ambient alphabet, run this over its possible supports.

## Why it works

A Lyndon word is strictly least among its rotations. The sorted rotations give a first column F and a last column L, the Burrows–Wheeler transform. Clustering means L consists of one block per letter. Moving the first letter of a row to its end preserves the ordering inside each F block, so this forward rotation acts on ranks exactly by T. It is one cycle.

Conversely, suppose T is one cycle. From rank i read n letters of F along T, obtaining row i. For i < j, as long as the two readings agree, their ranks stay strictly ordered because T is increasing within each F block. They must differ somewhere, since otherwise the two sequences of n ranks would have different sums even though each visits every rank. The rows therefore are strictly increasing rotations. The last letter in row i is F at the predecessor of i, which is L at i. We recover a clustering Lyndon word, uniquely, since its letter counts and last-column block order recover the parameters.

Write d for the number of steps from 0 to 1 and e = n−d. By [Lemma 2 and Corollary 3, p. 5](https://arxiv.org/pdf/2612.37639v1#page=5), row 1 starts at the least proper suffix, which is the right standard suffix. Hence rows 0 and 1 are uv and vu, with |u| = d and |v| = e. Both factors are Lyndon, so neither has a nonempty proper prefix equal to a suffix. Indeed a border would be a proper suffix smaller than the whole word.

* **First arc.** Compare the rows from the left for d letters. At adjacent ranks i and i+1 the next F letters agree exactly when i is unmarked. In that case T preserves adjacency. Thus the first d letters agree exactly when the first arc is unmarked. If d ≤ e, agreement says that u is a prefix of v. When d > e, agreement would give u = v followed by the first d−e letters of u, a forbidden border of length d−e.
* **Second arc.** Compare from the right for e letters, reading L and applying the inverse of T. The analogous marks in L are exactly the images under T of the marks in F. The e lower ranks visited before the backward steps are 0, T⁻¹(0), …, T⁻⁽ᵉ⁻¹⁾(0). Their preimages are precisely the ranks on the second arc, in reverse order. Agreement therefore means no mark on the second arc. If e ≤ d, agreement says v is a suffix of u. If e > d, the last e letters of vu are the last e−d letters of v followed by u. Agreement would give v a forbidden border of length e−d.

The paper's root criterion excludes both agreements. This proves the test in step 3 and exhausts the roots.

## Verification

Run `python3 -I -B verify.py` in this directory. It compares the complete lists of words **and cuts** against direct rotation sorting and the longest proper Lyndon suffix definition. For exactly three letters used, the counts for lengths 3 through 10 are 2, 4, 8, 6, 16, 14, 22, 16. It also checks two letters through length 12 and four through length 8.

Run `lean -DwarningAsError=true Arcs.lean` with Lean 4.37.1. The kernel checks the adjacent-rank trace lemma for arbitrary lengths and any bounded shift satisfying the two local block rules. The identification with rotations, the standard suffix and the border argument are mathematical proofs above.
