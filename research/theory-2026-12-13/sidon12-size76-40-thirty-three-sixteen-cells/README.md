# Thirty-three local models for the sixteen-point cell

Let P be a subset of the binary eight-space E with the following three properties:

1. It has sixteen distinct points with sum zero.
2. The unnormalized Walsh sum over P has absolute value at most eight at every nonzero frequency.
3. Each nonzero direction occurs for at most two unordered pairs of points of P.

**Classification.** Up to affine equivalence in E there are exactly 33 such sets. Writing p for their number of affine planes, the distribution is

    p          0   2   3   4   5   6   8
    classes    1   4   4  13   6   4   1

This is a local classification, not a classification of twelve-dimensional Sidon sets. In particular it applies to the size-16 cell P of the [signed-coset decomposition](https://github.com/mxym/math/tree/12a08fab6d27a80bb5115769cb6e668f47673b3c/research/theory-2026-12-13/sidon12-size76-q0-40-signed-coset), under its size-76, width at most 45, nonzero sum, polar rank ten, q(a)=0, split 36+40, projected 40-side rank two, λ=0, **(16,8,8,8)** hypotheses. The zero-sum condition follows there, the [anti-radical cuts](https://github.com/mxym/math/blob/3dcd8578f9c256818e21cba5f3a58b04b5000c10/research/theory-2026-12-13/sidon12-size76-q0-40-anti-radical-cuts/README.md) give the second condition by the two extensions v_P±v_B, and the two lifts along g give the third. A normalization of P transports the other cells A,B,C and all marks, including W and its character, by the same affine change on positions and induced changes on directions and characters. No independent normalization of the remaining data is asserted. Neither their existence nor their exclusion follows from this table.

## 1. A smaller dual configuration

P spans E affinely, or a nonprincipal sum would have magnitude sixteen. The augmented columns (1,x) for x in P form a rank-nine matrix. Denote its binary kernel by K, of dimension seven. This code is even and contains the all-ones word by zero sum. Its dual is the augmented evaluation code. A nonconstant word there has weight b with |16−2b|≤8, hence 4≤b≤12. Therefore any generator of K has distinct columns: an equal pair would put a word of weight two in the dual.

Choose any information set, that is, seven independent columns of a generator of K. After a column permutation and an invertible row transformation use

    G = [ I₇ | T ],

with T a list of nine seven-bit columns. The word of ones must be the sum of the seven rows, by the identity block. Thus all columns of T are odd-weight. They are distinct and avoid the seven unit vectors, leaving 57 possible columns of weights 3,5,7. The XOR of the nine columns is 127 because the rows are even. Equivalently this is a sixteen-point configuration in the odd-weight affine six-space, with a distinguished affine basis.

Conversely given such T, the row space of G is even and contains the all-ones word. The dual has generator [ Tᵗ | I₉ ]. Every column of this dual generator has odd weight because the rows of G are even. Drop the ninth bit of each column, identifying this affine hyperplane with E. Appending a constant row of ones instead of the dropped row recovers the row space. The resulting sixteen points have zero sum since the dual code is even, and span E affinely. As G has distinct columns, the dual has no weight-two words, and it has no weight-fourteen words by complementation. This gives the desired Walsh bound. We must still check that the sixteen points are distinct and that the direction multiplicities are at most two. These are literal tests in the program. In particular no configurations with repeated physical columns are retained. The plane count is the number of directions used twice divided by three, since each such direction gives a unique plane by its two pairs and each plane gives its three pairings.

Equivalence of the dependency codes by a column permutation gives affine equivalence of the points: after permutation the augmented row spaces coincide, so an invertible row change carries one to the other. The constant first row is carried to itself, which is exactly an affine coordinate change. The converse follows by the same row-space description.

## 2. Unordered information bases

Sort the nine columns of T as integers, with bit zero least significant. Changing the order of the information basis applies a common permutation of seven coordinates, followed by re-sorting T. We use the lexicographically least T for this action.

To reduce the enumeration cost, classify four-subsets of the 57 columns under all 5,040 permutations. For each four-subset record the least four-tuple representing its orbit and every permutation taking it there. The program constructs these lists by the inverse maps from the first orbit occurrence in lexicographic order. All 395,010 four-subsets are covered by 278 representatives.

The first four entries of a least T are necessarily a least four-tuple: any smaller image of those four could only be further decreased, not increased, by sorting all nine and taking their first four. Thus it suffices to use the 278 initial tuples, append four more entries in increasing order, and determine the last entry by the XOR equation. It has odd weight and must be larger than the preceding entry. The counter for this initial test includes possible unit-vector last entries. They cannot pass the next test: if the last entry is a unit vector 2^i then all previous entries are smaller, so the corresponding first-block point of the dual generator after dropping the ninth bit is zero, duplicating the last point. Thus no such case reaches the four-subset lookup or the retained list.

For the full minimality test, any four positions could become the first four under the minimizing permutation. Traverse all 126 choices. If the orbit minimum of any four is smaller than the initial four, reject. For a tied minimum test all recorded permutations into it, comparing the sorted remaining five entries. A smaller tail suffices to reject, since sorting the concatenation can only decrease it further. Conversely if the full tuple can be decreased, its least image has a least first four and is detected by one of these tests. The function key used after an exchange similarly takes the least four-tuple across all subsets, retains all ties, then minimizes the entire sorted image over the listed transporters. This uses no assumption that one chosen ordering gives all possible minima.

The counts are

    first four followed by four increasing entries       5415621
    derived ninth strictly larger                         683024
    physically distinct                                   579666
    direction multiplicity at most two                    364731
    full seven-coordinate minimum                          19210

## 3. Every information-basis exchange

Each of the 19,210 vertices represents one normalized T. For each j among the nine columns and every unit vector u with a set bit in T_j at u, exchange the basis column u with T_j. These are exactly the allowed single exchanges: independence is equivalent to the new vector having nonzero coefficient on the removed basis element. The involutory row operation

    x ↦ x + x_u (T_j+u)

takes the entering vector to u, fixes the six unchanged unit columns, and takes the old u to T_j. On the new tail we apply that map to all columns except the exchanged position j, now occupied by the image T_j of the removed unit vector. Re-canonicalize the nine entries. Every resulting vertex is looked up in the retained table, testing all 664,836 directed exchanges including loops. The program stores a spanning forest, not just component sizes.

To see that the exchange graph does not omit an equivalence, take any two information bases in the same configuration. Unless equal, choose a target column not yet in the current basis. It has nonzero coefficient on at least one current column outside the target: otherwise the chosen column would lie in the span of the common columns, contradicting independence of the target. Exchanging that column increases the size of the intersection with the target. Iteration connects the two bases. Reordering either the basis or its complement just permutes the complete set of available exchanges, so canonicalization does not interrupt this argument. Conversely each exchange is an actual basis change and therefore preserves affine equivalence. The graph has 33 components with the plane distribution above.

## 4. Separate affine checks and inequivalence witnesses

For each nonroot vertex the forest records the parent, exchanged column, unit pivot and the permutation of coordinate bits sending the exchanged configuration to its recorded minimum. The independent checker reconstructs all sixteen parent labels, applies the displayed row map and the stored permutation, and matches the resulting labels against the child. This specifies the required correspondence of all physical points. The last nine physical points are eight unit vectors followed by the origin, so their images specify an affine map. The checker verifies the map at all sixteen points. Since the child spans E, this affine map is invertible. All 19,177 forest edges pass.

To prove inequivalence directly, for every pair of distinct points record the two counts of zero-sum subsets of sizes four and six containing that pair. For each point sort the fifteen pairs of counts, then sort the resulting sixteen lists. The complete nested tuple is an affine invariant: both subset sizes are even. Direct enumeration on the physical coordinates, without hashing these signatures as a substitute for equality, distinguishes all 33 roots. The short checker also verifies the sums, plane counts, direction capacity and all 255 off-zero Walsh bounds on the representatives.

## 5. Reproduction

In a working copy run with assertions enabled:

    g++ -std=c++17 -O3 classify.cpp -o classify
    ./classify > classify.log 2> classify.err
    python3 -BS verify.py > verify.log 2> verify.err
    sha256sum -c SHA256SUMS

The first program also writes centres.txt and forest.txt. The reference runs took approximately 12.4 and 0.8 CPU seconds respectively on one core; both exited zero. The histogram in classify.log before the minimal line counts surviving prefix-normalized entries before full minimality, not affine classes.

Each centres.txt line is a zero-based model index, root vertex index, plane count, number of vertices in its component, and the sixteen physical coordinates in the eight-space. Each forest.txt line is a zero-based vertex index, root, parent (−1 at a root), zero-based entering tail index j in the parent, unit-vector pivot u, the seven images of the unit vectors after the pivot step under the final bit permutation, and the child's own nine columns T. The exchange data at a root are placeholders. Every parent precedes its children. The binary encodings use bit zero least significant.
