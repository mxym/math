# Six signed far sites on each shore in the A4 single-mixed-loss charts

Zhang, Yongxian.

This is a separate branch from the [five-per-shore exclusions](https://github.com/mxym/math/commit/bf54de501183868cb3e97081c7c4016b21b6e8e2). All use the same labelled three-edge-connected A4+12 triangle shell, 39 old sites, physical six-word generator, and mod-7 saturation criterion. These are specific mixed directions, not all hypothetical graphs.

For the six listed z inputs, direct integer checks on the whole possible word bank give h=(3I−A)z/7 of norm 24. There are six old +1 and six old −1, zero elsewhere on the 39; all possible far coordinates are 0,1,−1. The far part must consequently consist of precisely six sites of either sign. The two whole sign shores of size 12 have the same number e of internal edges; at each signed site its number of opposite-sign neighbours is its same-sign degree plus 4. If a_z is the equal positive/negative contact count at a zero and W is the number of same-sign wedges in both shores, the exact identity from the five-shore manuscript specializes to
```
5e + W + sum_zero binom(a_z−1,2) = 15.
```
Hence 0≤e≤3. For B13/f907, root 0 is zero and sees old positives 3,10,27 and old negatives 5,7,29 (39-point numbering). It cannot be an e=3 field; remote faces need not be guessed to exclude that case.

For each e we solve the two six-site shores jointly. At each old physical station i the positive far load minus the negative far load is fixed by d_i=−((4I+A_old)h_old)_i. Enumerate positive words without repetition, keeping the prescribed old lower bounds and exact common-neighbour caps. A positive old station can see at most e additional positive words, and the sum of known same-sign old-to-far edges and fixed internal positive edges is at most e. Once six positive sites and their internal graph have been selected, that sum must be e exactly (there are no old-to-old same-sign edges here). In the recursion a compulsory station is chosen, then the first selected word covering it in the current ordering: no true set can be skipped by this rule, and permutations are not counted.

Each candidate negative shore must realize the **entire 36-vector** (positive loads − d). Its number of internal edges is also fixed, by subtracting its same-sign old-to-far load from e. The solver branches on all compatible negative words and their edges to earlier signed vertices, independently of their use in any prior chart. The six positive vertices have known opposite far degree 4+same_old+same_far−opposite_old. When adding a negative vertex, its chosen cross-shore mask similarly fixes its final within-negative far degree; already placed edges and the number of remaining vertices bound the unplaced part. Both shores use all cross and internal edges in the final check. Every known common-neighbour count, including on induced partial far subgraphs, is an upper bound dictated by lambda=1, mu=2. The solver tests the common zero-radical bilinear restriction on the current kernel after **each** added site, without requiring a nonsingular current basis in either shore: this retains low-current choices as well. Specifically the old Gram has rank 30 and the true current rank is four in this previously established single-loss branch, exhausting rank 38. Therefore K vanishes on pairs of current relations; adding a physical site introduces at most one new relation. The C++ checker tests it against itself and each previous relation using exact mod-7 arithmetic.

## Reproduce a completed row

Requires C++17, Python 3, NumPy. From a working copy:
```sh
set -eu
g++ -O3 -std=c++17 join_six.cpp -o join_six
j=13; f=907; p=$j-$f
OPENBLAS_NUM_THREADS=1 python3 mixedGram.py "$j" "$f" "mixed$p.in"
OPENBLAS_NUM_THREADS=1 python3 fields.py "$j" "$f"
for e in 0 1 2; do ./join_six "mixed$p.in" "supp$p.in" 0 1 "$e"; done
```
Here budget 0 means no stopping budget; the sign argument 1 chooses the positive shore first. Only complete receipts with stopped=0 support the stated exclusions. WIT labels a single permitted positive shore, **not** a surviving two-shore assignment. The logged pass count counts positive word sets with specified internal edges; the same physical set with another edge pattern is a different item.
