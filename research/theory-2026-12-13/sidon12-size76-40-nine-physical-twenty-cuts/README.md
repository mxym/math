# Nine physical types for an adjacent 12 + 8 cut

Assume the hypotheses of the [twenty-cut lemma](https://github.com/mxym/math/blob/f9b6702569ffaa706d96ba46074b4144464f4331/research/theory-2026-12-13/sidon12-size76-40-twenty-cut-fibres/README.md): a putative 76-point Sidon set in binary dimension twelve of hyperplane width at most 45, nonzero sum, polar rank ten with q(a)=0 at the nonzero radical vector, 36+40 split, projected 40-side rank two, signed mean zero, and cell profile (12,12,8,8).

**Result.** Each twelve-cell contains **at most one** affine plane. This follows by hand. For an adjacent twelve-cell P and eight-cell I there are exactly **nine relative types under the local conditions below**, four for a plane-free P and five for a one-plane P. All nine are represented by actual local point sets, not just candidate spectra. Neither a choice of the other two cells nor compatibility with the common marked W is asserted.

## 1. An isotropic-space obstruction

Use the common direction E of dimension eight. Put T=P∪(I+e) with e an extra basis vector. The local conditions are distinct points within each cell, the indicated sizes and zero sum in each cell, multiplicity at most two for each nonzero unordered pair sum in T, and absolute nonprincipal Walsh values at most eight on the nine-space. For cell transforms v_P,v_I the last condition is equivalent to

    |v_P(t)| + |v_I(t)| ≤ 8        (0 ≠ t ∈ E*),

since at t=0 the nonprincipal extension has value four. By the twenty-cut lemma the eight-cell is a plane-free set of affine dimension six, P spans E affinely, and T contains D≤2 planes. The exponent g_I=v_I/4 mod 2 is a quadratic form on E*: for a linear evaluation of weight b on I, b is even and g_I=b/2=binom(b,2) modulo two.

Write H for the two-space of frequencies constant on I, equivalently those with |v_I|=8. Then H is **exactly** the radical of the polar form of g_I. Indeed the evaluation of affine functions on I gives a binary code of dimension seven contained in the even-weight subspace of length eight, hence equal to it. Its quotient by the constant word is the image of E* with kernel H. On the even-weight code, b/2 mod 2 is invariant under complementation and has the dot product as polar form. The only even words orthogonal to all even words are the constants. This proves the assertion and gives a nondegenerate alternating polar form in dimension six on E*/H. Every subspace on which g_I vanishes has image of dimension at most three there: its image is contained in its polar orthogonal complement.

Let p count the planes in P. Suppose p=2. In the augmented dependency code of P (the kernel of the matrix with columns (1,x), x∈P), the four equal-column groups have sizes 5,3,3,1 by the twenty-cut lemma. Every even word supported on the five-group is orthogonal to this kernel, hence the evaluation of an affine function on P. This affine function is unique since P spans E affinely. Taking its linear part in E* is injective on these words: a constant word supported on only five positions must vanish. Thus the linear parts give a four-space M. Every nonzero member corresponds to weight two or four, with |v_P| equal to eight or four respectively. None can belong to H, since v_P must vanish on H outside zero.

Take four weight-two words joining one fixed position to the other four. They form a basis of M after the identification, and each sum of two different basis words also has weight two. At all those frequencies v_I=0, so g_I vanishes. Therefore g_I is zero throughout M, by its quadraticity and g_I(0)=0. But M∩H=0 makes its image in E*/H four-dimensional, a contradiction. This excludes p=2 independently of the enumeration.

## 2. Relative coordinates and full coverage

The equivalence here is

    (P,I) ↦ (LP+b, LI+c),      L ∈ GL(E), b,c ∈ E.

It is induced by (x,i)↦(Lx+b+i(b+c),i) on the nine-space. In the larger problem extend that shear linearly in the outer cell labels. The same L must act on the remaining cells and W. It would not be valid to normalize all the edges independently and identify their coordinates.

Fix the following representatives for P, with integers encoded by eight low binary bits; append 1,2,4,8,16,32,64,128,0 to each row.

| p | first three points | group sizes | affine symmetry order |
|---|---|---|---:|
| 0 | 195,204,240 | 3,3,3,3 | 31104 |
| 1 | 135,184,192 | 4,4,2,2 | 9216 |
| 2 | 15,48,192 | 5,3,3,1 | 8640 |

The three leading points specify the three relations to the nine-point affine basis. Their dependency columns start with 1,2,4 in three-bit notation; the remaining columns are read from the three coordinate rows, with the last column fixed by parity. Their four possible values are 1,2,4,7. These are the points of an affine two-space not through zero, with every three a linear basis. Hence arbitrary permutations of the four colors act by invertible linear maps on the dependency space. A coordinate permutation preserves its row space exactly when it takes equal-color groups to equal-color groups, with arbitrary bijections within them. Such permutations are precisely the restrictions of affine symmetries of P: preserving the kernel of the augmented columns induces an invertible linear map of their span, preserving first coordinate by spanning. This proves both completeness of the P models and the symmetry description.

The generators used in `local.py` swap consecutive entries in a group or interchange two same-sized groups indexwise. All are verified on the actual twelve points. For an affine map with linear part L their action on H is via the inverse transpose (the generators are involutions). Enumerate every triple x<y<x+y in the zeros of v_P, with + denoting XOR. Breadth-first traversal gives all H-orbits, storing the actual affine maps from each root. For each orbit and fixed root H, the root stabilizer is generated by the loops formed from a tree path to a vertex, one generator, then the inverse tree path back from the resulting vertex. Indeed inserting the inverse and forward paths at successive vertices factors any root-fixing word into such loops. This justifies the further classification of I at the root.

## 3. Exactly recovering I at a fixed H

A quadratic form with zero constant has 36 coefficients (8 linear and 28 squarefree quadratic). For g_I use the homogeneous linear equations

* g_I(t)=0 on the two basis elements of H and at each frequency with |v_P|=8;
* its polar form vanishes between those two basis elements and each of the eight coordinate vectors.

No higher rank or other assumptions are built into this linear kernel. Enumerate every coefficient choice by binary elimination. Using actual square magnitudes gives

    v_I(t)²/16 = g_I(t) + 4·1_H(t),      wt(g_I)=112,

where the weight follows by Parseval: 256·8/16−4·4=112. The 20-cut fourth moment gives D=(256−2 wt(g_P+g_I))/16 where g_P=v_P/4 mod 2. Require p≤D≤2 and integral D. The unnormalized Walsh transform of the displayed square table must equal 128 at zero and 32 times the unordered direction multiplicity elsewhere, by Fourier inversion. Insist that the latter recover 28 distinct directions.

A true set I is determined up to translation by those directions. Its only nonzero augmented dependence is the all-ones word. Label directions by the edges of a complete graph on the eight points. Two distinct edges have their direction sum in the table exactly when they meet: a disjoint pair would require a relation on two, four or six distinct vertices. Choose an edge a and a neighbor b. The common neighbors are the five other edges at the shared vertex and the triangle edge a+b. Removing a+b, adjoining a,b and zero gives I translated by the shared vertex. The code checks the reconstructed set, its directions, zero sum, actual Walsh values, all within-cell and cross-cell pair multiplicities and D. For D, besides the internal planes of P, each equal direction between a P-pair and an I-pair gives one mixed plane, all possibilities since the extra coordinate must sum to zero. Thus the recovery and tests are necessary and sufficient for the stated local conditions.

## 4. Physical counts and replay

| p | nonzero H root | orbit size | kernel choices | root I classes modulo translations at D=0,1,2 | relative types |
|---:|---|---:|---:|---|---:|
|0|21,42,63|144|512|0,0,108|1|
|0|21,75,94|648|512|16,48,48|3|
|1|15,81,94|144|256|0,0,0|0|
|1|15,147,156|192|256|0,24,24|2|
|1|73,134,207|576|128|0,8,24|3|
|2|23,75,92|180|128|0,0,0|0|
|2|23,97,118|540|64|0,0,0|0|
|2|81,162,243|360|32|0,0,0|0|

Thus for the fixed P the expanded counts of I up to translation are 88,128 and 27,648 for p=0 and 1. The two accepted controls of the twenty-cut lemma occur at p=0 in types 0 and 3 respectively. No class is asserted to extend to forty points.

In a clean directory run `python3 -BS local.py >local.log`, then `python3 -BS check.py >check.log`, without disabling assertions. Compare with the supplied logs and generated tables. Exit records contain the actual return codes. The six tally columns are kernel choices, weight 112, D test, recovered 8-set, checked spectrum and rank, then physical capacity. Here all the weight-112 choices pass the later local tests. The p=2 zero counts check §1 but are not used to prove it.

* `models.txt`: p, type index within p, three H elements, D, number at this H, expanded count for this type, then the eight actual points of I.
* `h-maps.txt`: p, three root H elements, three target H elements, eight byte-columns of L as hex, translation b on P. Each line certifies a map from the root to one actual high space.
* `i-maps.txt`: p, three root H elements, D, source and target eight-point sets as hex byte strings, eight columns of L as hex, then b and c in decimal. All targets are at the same H. Compose with the previous maps to cover the full list.
* Each expanded hash uses the stream sorted by the normalized I (lexicographically smallest sorted translate). Concatenate records of eleven raw bytes each: p, D, type number, eight normalized points.
* `check.py` separately checks the maps on actual coordinates and the high-space coverage. It directly tests all 511 nonprincipal frequencies and the pair/plane conditions of the nine models. Instead of using the traversal or its stabilizers, it enumerates every allowed permutation of P at p=0 and 1, reconstructs its affine map and expands the nine models. The resulting types are pairwise disjoint and the two expanded stream hashes match. This second program verifies the geometry and orbit accounting, not the coefficient enumeration from §3.
