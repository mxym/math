# A positive line on the projected 36-side must have nonzero common cell sum

## Scope

Use the notation and hypotheses of the [forced-line result F](https://github.com/mxym/math/blob/c887c4fd6198179625196a6ed18959d11a25ca22/research/theory-2026-12-13/sidon12-size76-q0-36-forced-frequency-line/PROOF.md): a 76-point binary Sidon set in dimension twelve, affine hyperplane width at most 45, nonzero point sum g, ambient polar rank ten with q zero on its radical, and the 36+40 split with projected rank **two on the 36-side**. Let C denote its 36 points in X, an affine copy of binary ten-space. Write W for the image of the binary matrix M=∑_{x∈C} xxᵀ of rank two, with the sum here and in all point sums taken over the binary field. We use three facts from F and its preliminaries: ∑C=0, the projection of C to Y=X/W is injective, and C contains exactly nine planes, meaning four-subsets summing to zero in X. Its Walsh magnitudes are at most twelve away from zero.

There is a [positive line](https://github.com/mxym/math/blob/706dfbf4118f12d9ad99e069c76f8d16154ae089/research/theory-2026-12-13/sidon12-size76-q0-36-positive-frequency-line/PROOF.md): two independent characters from the dual of Y split C into four cells of sizes 18,6,6,6. We prove that **for every such line, the four cell sums in X are equal and their common value is nonzero**. This is not a statement about nonvanishing in Y, nor an exclusion of the projected rank itself.

## 1. Common sum and the plane budget

Lift the line characters to X. The joint kernel E has dimension eight and contains W. Each of the three nonprincipal characters λ in their span is in the kernel of M by symmetry of M. The sum over C of the points satisfying λ·x=1 is Mλ=0; the complementary side also sums to zero. Hence any two cells have sum zero together, so all four have the same sum. Their sizes are even, so this sum is independent of translating each cell into E and belongs to E.

Suppose the common value is zero. In fixed coordinates on E let P denote the translated 18-set and B₁,B₂,B₃ the three translated six-sets. Each cell's binary second-moment matrix is unchanged by its translation because its sum and its size parity vanish. Thus in these coordinates their four matrices sum to a rank-two matrix with image W: the inclusion of E in X is injective, and taking the matrices back to X just uses that inclusion on the left and its transpose on the right.

Each B_i is an affine four-dimensional six-point cap. Indeed translating one point to zero leaves five distinct nonzero vectors of sum zero. Any proper nonempty dependency among those five would be of size one or two, or the complement of such a subset, which is impossible. In particular there is no four-point plane within the six-set. Its fifteen unordered pair sums are therefore precisely the fifteen nonzero vectors of its four-dimensional direction space U_i.

Let n_z count the points of P over z in E/U_i. If p_i denotes the number of unordered pairs of P with sum in U_i then p_i=∑ binom(n_z,2). For the unnormalized spectrum V_P on the dual of E, Parseval on this sixteen-element quotient gives

    16(18+2p_i) = 18² + ∑_{0≠θ∈U_i^⊥} V_P(θ)² ≥ 18²+15·4.

Indeed ∑P=0 makes every evaluation weight even, so V_P is 2 modulo four. It follows that p_i≥3, with equality only when all fifteen nonprincipal magnitudes in this annihilator are two.

Each such pair in P determines exactly one pair of B_i with the same sum, producing an X-plane. These planes are counted in the original cells; the possibly different translations cancel within each pair. Different P-pairs give different four-subsets, and for different i the planes have different small-cell indices. Hence they already account for at least nine distinct planes and **exhaust all nine**. We conclude:

* p_i=3 for all i;
* P itself is Sidon, since a plane in P would be additional;
* U_i and U_j are complementary for i≠j, since a shared nonzero direction would produce another plane with two points in each of B_i and B_j.

## 2. The 18-point model

Every nonzero θ in the dual of E has four extensions to the dual of X. The transform of P is, up to a sign from translation, the average of the four corresponding transforms of C with signs selecting its cell. All four extensions are nonzero. Thus |V_P(θ)|≤12. With the preceding congruence the only nonprincipal magnitudes are 2,6,10. Let b,c count the last two magnitudes. Since P is Sidon the second and fourth moment equations are

    18² + 255·4 + 32b + 96c = 256·18,
    18⁴ + 255·16 + 1280b + 9984c = 256·(3·18²−2·18).

They give b=102 and c=0. In particular no nonzero linear form is constant on P, so evaluation of all affine functions on P gives a binary linear code of dimension nine. Its nonconstant weights are (18±2)/2 and (18±6)/2; the constant words have weights 0 and 18. Both signs occur upon adding the all-ones word, so the minimum distance is exactly six.

Use the uniqueness up to coordinate permutation of binary linear [18,9,6] codes, proved by [J. Simonis, *The [18,9,6] code is unique*, Discrete Mathematics 106–107 (1992), 439–448](https://doi.org/10.1016/0012-365X%2892%2990574-Y). The generator matrix whose columns are (1,x) for x in P has first row all ones. After permuting columns to a fixed model of the same form, an invertible change of its nine rows identifies the two matrices. That change must have first row (1,0,…,0), since the rows are independent and the target first row is all ones. It therefore induces an invertible **affine** map on the eight-bit coordinates. Its linear part acts also on the U_i, W and the smaller blocks, preserving the tests already proved. A translational part has no effect on any cell's matrix because each cell is even and has zero sum.

The explicit model in integer bit coordinates, in column order, is

    1 2 4 9 19 39 78 156 57 114 228 200 144 32 64 128 0 255.

One can verify its hypotheses directly. In `check.py` the nine 18-bit row masks (313 shifted left j positions, with bit 17 appended), j=0,…,8, generate 512 words with weights 0,6,8,10,12,18 of counts 1,102,153,153,102,1. Replacing the last row by all ones keeps the rank; reading the first eight rows as binary coordinates gives the displayed list. In `check.cpp` the displayed list is used directly and its spectrum, point sum and all 153 pair directions are checked.

## 3. Exhausting the directions and second moments

The two programs implement different searches on the same bit coordinates:

* `check.py` enumerates all 200,787 four-dimensional subspaces U of E using binary reduced row echelon form. For each ordered set of four pivot columns, all nonpivot entries strictly to the right of their own row's pivot are free. They are filled independently, all other entries being prescribed. A space is retained precisely when it contains three of the 153 pair directions of P.
* `check.cpp` searches instead for the annihilator of U inside the set of 153 nonprincipal magnitude-two frequencies. At a node with span S already chosen, T contains the least representatives of eligible nonzero cosets of S, after previous ordering restrictions. Choose x in T as the smallest remaining representative of the proposed subspace. Extending S by x pairs the remaining cosets with representatives y and y+x; retain the smaller of each pair if both are present and both larger than x. These are the tests y>x, y+x>y, y+x in T (addition is XOR). To see completeness, in any proposed extension all nonzero cosets of its quotient by S are present by induction. Choosing their least x leaves the other representatives paired as described: the least representatives use zeros on the leading bits of the echelon basis of S, a linear complement closed under XOR. Equivalently, at the first step the representatives are all vectors, and at each subsequent step taking the smaller of y and y+x simply clears the leading bit of x within the current complement. Thus the induction continues, and at depth four ordinary dot-product annihilation gives U. By §1 these are the same allowed spaces as in the physical test.

Both methods give 102 spaces. Over unordered triples the pairwise complementarity test leaves 2,958. No label-order assumption is needed: all remaining requirements are invariant under a simultaneous permutation of the small blocks and their directions.

Translate a small cell by one of its points. Its other five points lie in U without zero and have sum zero. Conversely every such five-subset gives a valid six-set for this local requirement by the argument of §1. Each U gives 168 such five-subsets and 28 different matrices ∑xxᵀ. The Python code tests all five-subsets; the C++ code chooses the first four in increasing order and requires their sum to exceed the fourth, so the fifth is uniquely prescribed and no case is missed. Retaining one copy of each matrix is enough because no later condition depends on the original five-subset.

For every triple of spaces and each of the 28³ choices, add the three matrices to the matrix of P. Only rank two could be the true M on E. The C++ program extracts a basis of the row space by scanning the eight rows bytewise, rejecting a third independent row; the matrix is symmetric. The Python program instead tests membership in the dictionary of 10,795 rank-two alternating matrices abᵀ+baᵀ, one for each plane with nonzero elements a<b<a+b. This is exact: an alternating matrix with a given two-dimensional image is obtained by embedding an invertible alternating 2 by 2 matrix on that image, and there is just one over the binary field. All matrices here are alternating by the zero sums.

Among 64,934,016 combinations, 3,468 have rank two. **In every one** a nonzero direction of the resulting W is a pair sum of P. The two corresponding points would coincide in Y, contrary to F §1. Thus the common sum is nonzero.

## 4. Direct witnesses and reproduction

The file `conflicts.log` contains all 3,468 conflicts. The eleven columns in each row are

    i j k   u v w   a b c   r s

where i<j<k are zero-based indices into the lexicographically ordered lists of the fifteen nonzero vectors of each space (internally increasing), and u,v,w are zero-based indices into the three increasing lists of distinct 64-bit matrices (row 0 in the least significant byte, column 0 the least significant bit). The next three numbers are the nonzero elements of W in increasing order. The last two index the displayed 18-point model, starting at zero: their XOR direction is the first of a,b,c belonging to the 153 pair sums. The final line records the numbers of spaces, triples, tested combinations and conflicts. Either program recreates the entire file including the explicit witness pairs.

Use GCC with C++17 and Python ≥3.10, keeping assertions enabled.

```sh
set -e
sha256sum -c SHA256SUMS
g++ -O3 -std=c++17 check.cpp -o check
./check > cpp.log
cmp cpp.log conflicts.log
python3 -BS check.py > py.log
cmp py.log conflicts.log
```

The original two runs exited zero and produced the same 110,836 bytes; run times were approximately 0.4 and 7.6 seconds excluding compilation. No assumptions on the 40-side beyond those used in F are needed here.
