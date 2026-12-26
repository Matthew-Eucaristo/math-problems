# Coincident Lyndon cuts do not force clustering

In [*Standard factorization of clustering words*, §4, p. 10](https://arxiv.org/pdf/2612.37639v1#page=10), Dugas and Lapointe discuss Christoffel–Lyndon words in relation to equality of the two standard factorizations. Here we settle the implication from equality of the cuts, even if required on **every Lyndon factor**. We leave the named-class question open pending a separate check of the precise definition in their reference [11].

Work over a < b < c. For every integer m ≥ 1 let X be a followed by m letters c. Consider the word

```text
X b | X c
```

This is Lyndon. The only proper suffix starting with a is Xc, larger at the letter immediately after X. All other proper suffixes start higher. The longest Lyndon suffix is Xc because every longer proper suffix contains the second a and starts higher. The longest proper Lyndon prefix is Xb because each longer proper prefix ends in a nonempty prefix of X, hence has a border. A border is a smaller proper suffix, impossible in a Lyndon word.

For the same reason the only nonsingleton Lyndon factors are the full word, Xb and factors of the form a followed by one or more letters c. A factor starting with b cannot pass the next a and c cannot start a nonsingleton Lyndon word. In each remaining proper Lyndon factor the left and right cuts both remove just the last letter. Indeed any longer proper suffix either is constant or starts with c and ends in b.

The first three rotations in sorted order begin with the first a, the second a and the unique b, in that order. Their preceding letters are c, b and c. The last column already splits c into distinct runs, violating clustering.

For m = 1 the rotations make the obstruction visible.

```text
acbacc   c
accacb   b
baccac   c
cacbac   c
cbacca   a
ccacba   a
```

Run `python3 -I -B verify.py` to check every Lyndon factor and the column prefix through m = 40. Run `lean -DwarningAsError=true Cuts.lean` with Lean 4.37.1 for the cuts of the first example and its children and the computed last column. The family proof is the argument above.
