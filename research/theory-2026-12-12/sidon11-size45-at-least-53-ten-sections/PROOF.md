# A 45-point binary Sidon set with ten-sections of size at most 29 has at least 53 such sections of size 29

**Theorem.** If A is a Sidon set of size 45 in binary eleven-space, with every affine ten-dimensional section of size at most 29, then at least **53** have size 29. There is no assumed symmetry, no eight-section hypothesis and no reference to an external classification.

In particular a 76-point Sidon set in binary twelve-space with maximum affine hyperplane section at most 45 has minimum degree at least 53 in the graph on its 45-point hyperplanes, adjacent when they meet in 29 points (when the graph is nonempty). With the additional assumptions of nonzero point sum and polar rank ten of half the weight modulo two on the annihilator of that sum, the [earlier count](https://github.com/mxym/math/commit/3dda7ecbdc9639507fc3509affe1b80912d5db46) of at least 230 such hyperplanes gives at least **6,095** distinct 29-point ten-flats. Indeed a ten-flat with c points has three companions of sizes at most 45−c, so c≤29. At equality the companions have sizes 16,16,15, hence precisely two maximum hyperplanes contain this ten-flat.

This is a necessary-condition result. It does not lower the unrestricted upper bound 76. The earlier 230 count is used **only** for the numerical corollary.

## 1. Reduction to two local tests

All arithmetic on point and label coordinates is binary. Sidon means all unordered pairs of distinct points have different sums. Translate A to have point sum zero; its odd size permits this. Write h=1_A(0), τ for the number of unordered triples of different points of A with sum zero, η for the indicator of the distinct pair sums and d for the number of 29-point sections. Let F be the unnormalized Walsh transform, using character signs (−1) raised to the corresponding binary dot product, and put

    α=(−1)^((45−F)/4),       b=mean α,       p=mean αF.

Here all evaluation weights are even; half the weight modulo two is the parity of the number of unordered pairs of ones, a quadratic with polar matrix ∑_{x∈A} xxᵀ. Thus every F value is 1 mod 4. Off the origin the magnitudes are at most 13 and the seven levels are −11,−7,−3,1,5,9,13. On these levels

    24576 · 1_{F=13} = 633−172F−82F²+4F³+F⁴+192α(1+F).

The right side at F(0)=45 is 24576·175. The first four positive moments of F are h,45,133h+6τ,5985, by counting repetitions; in degree four the only zero sums are paired repetitions. Averaging gives

    d = 69+30h+2τ+16(p+b).                                     (1)

Write 2j for the polar rank of α's exponent, m=2^j, and J for the normalized inverse of α. Then J has m² entries of magnitude 1/m on an affine 2j-space U whose direction is the image of the polar matrix, vanishing elsewhere. Indeed squaring the unnormalized transform and collecting terms by difference leaves only differences in the polar radical, on which the exponent is linear. Orthogonality gives exactly the stated support and magnitude. The signs on U have quadratic exponents: translating labels by polar images is equivalent to shifting the summation variable up to a quadratic sign. Also ∑J=1, J(0)=b and ∑_A J=p.

The intersections of A with flats of dimensions 0,2,4,6,8,10 have upper bounds 1,3,6,9,17,29. The first three follow from pair counts. In dimension six, ten augmented columns (1,x) would have a binary dependence code of dimension at least three, all nonzero words of weight at least six by parity and Sidon. In a three-dimensional subcode the sum of weights is at least 42, exceeding 40 by counting each coordinate. For dimension nine a section of size c has three companions of sizes at most 29−c, so c≤21. The same reasoning from dimension eight gives 45≤r+7(21−r), hence r≤17.

Assume d≤52. The bounds just given show p+b≥−2 (in small dimensions also use that there are only (m²−m)/2 negative sites). Thus h=0. For the remaining low ranks use also

    22b+2∑ηJ−2p = 12−τ/2.                                       (2)

To verify it set K=F−1. Its second and fourth moments are 46 and 6256−24τ. Directly on the levels one has

    K⁴=112K²−1152+48α(K²−24)+2048·1680 δ₀.

The normalized inverse of K²−24 is 22δ₀+2η−2·1_A. Averaging gives (2).

For j=0,1,5 equation (1) alone gives d≥53. For j=2,3 use

    12−τ/2 ≤ 22b+m+1−2p

from the total positive mass. For j=3, p≥−9/8. If b≤0 the inequality gives τ≥2, enough even at b=−1/8; otherwise (1) suffices. For j=2, p≥−3/2 and b≤0 gives τ≥8. If b=1/4 then (1) suffices unless p=−3/2. In that case A contains all six negative sites in the linear four-space U, and their fifteen sums exhaust U minus zero. Equation (2) with ∑ηJ=3/4 gives τ=4, again sufficient.

This leaves j=4. Necessarily τ=0, and at least 16 points are on U. If b=0 then all 17 possible points on U are required. But in the quotient by its direction the value 17 at a **nonzero** label requires that the seven nonprincipal coefficients, after the corresponding sign correction, sum to 8·17−45=91. This forces each signed value to be 13, impossible since some uncorrected value would be −13. Likewise b=+1/16 cannot work in (1).

Thus U is linear, b=−1/16 and its intersection has size 16 or 17. Since h=τ=0, adjoining zero gives a 46-point Sidon set A⁺ with point sum zero and with the same polar matrix. The quotient by U has dimension three.

* **Case 18.** For 17 points of A in U all seven other parts have size four by the nine-section bound. In A⁺ the sizes are 18 and seven fours.
* **Case 17.** For 16 points of A in U we have p=−1; all these points are J-negative. The seven nonprincipal quotient coefficients sum to 8·16−45=83. On the polar radical α=+1 since b≠0; thus each is 13,5,−3 or −11, requiring exactly one 5 and six 13s. Inverting gives three parts of size three (the nonzero labels in the kernel of the character giving 5) and four of size five (the other labels). In A⁺ the central part has size 17.

## 2. An elementary classification in the eight-space

Here is the classification needed for both tests: a binary eight-dimensional Sidon set of 17 or 18 points is, up to affine equivalence, the corresponding prefix of

    0,1,2,4,8,16,32,64,15,51,85,106,128,150,171,219,237,247.

First, in dimension seven the maximum is 12, with a unique 12-point class. To see this take the dependencies of the columns (1,x) of a hypothetical 13-set or a 12-set. This code is even with minimum weight at least six. Choose a subcode of dimension k=5 or 4 respectively, possible by dimension. Let w(a) be the weights obtained by coefficient vectors a on a chosen basis of that subcode. Let n′ be the number of active positions, and set δ(a)=(w(a)−6)/2 for a≠0. In the 13-case, summing weights over all coefficient vectors gives ∑δ=8n′−93, so n′=12 or 13. For any nonzero label x, write s(x)=∑_{a·x=1}δ(a). Inverting the weights gives the column multiplicity

    m(x) = (12−4∑δ+8s(x))/32.

If n′=12 this would give m(x)=s(x)/4 with only three marks in δ, impossible since a nonzero mark is detected by some x. For n′=13 one obtains m(x)=s(x)/4−1. The eleven marks δ, taken with repetition as columns, would give a doubly even binary [11,5] code: every nonzero x has weight s(x)≥4. Append a zero coordinate and adjoin the all-ones row to obtain a doubly even [12,6] code D. Such a code would be self-dual since intersections are even. Summing i^wt over it by character orthogonality gives

    |D| = 2^(−6) ∑_{u∈D}(1+i)^(12−wt(u))(1−i)^wt(u) = −|D|,

impossible.

For 12 points and k=4, the total weight is at least 15·6, requiring all 12 positions active. Now ∑δ=3 and inversion gives m(x)=s(x)/2. Thus the XOR of these three marks vanishes: they are three distinct nonzero elements of a binary two-space. Up to a basis change this fixes all generator columns with multiplicity. The dependency dimension is exactly four since a Sidon 12-set cannot fit in dimension six. Equivalent dependency codes give affine equivalence of the original sets: their augmented column matrices have the same kernel after a column permutation, hence differ by a row basis change, with the constant row preserved. The first twelve displayed points Y indeed form a Sidon set.

A 17- or 18-set in dimension eight has a 12-point hyperplane section. Otherwise the nonprincipal Walsh magnitudes are at most 22−n for n=17 or 18, giving

    256(3n²−2n) ≤ n⁴ + (22−n)²(256n−n²),

false at both values. Place this section at Y, and translate the remaining part independently by a shear to contain zero in its seven-space coordinates. The program classify.py recursively chooses its other four or five elements in increasing order, rejecting a new sum only when it would repeat a direction in Y or already used within the part. These tests suffice by the quotient of size two. The resulting 720 and 144 lists are all covered by the displayed representatives. In detail, dep proposes symmetries using the four dependencies obtained from the four points after the initial affine basis of Y. Each proposed map is constructed on the full seven-space from that basis and checked to be bijective and to map Y to itself. The program takes all such images of the displayed tail and translates each to have zero at any one of its elements. Exact equality of the resulting lists with the exhaustive lists certifies coverage; no completeness of the proposed symmetry group is assumed.

## 3. Linear constraints on the seven parts

Identify the ambient space with U times a binary three-space. After the preceding affine normalization of the central part B=A⁺∩U, let d_i be the XOR of the eight-space coordinates of the part at label i. Write t=d₀. Our affine changes act on all of A⁺; since its length is even and its sum zero, translating does not change its second-moment matrix. Its image remains in U. Therefore

    ∑_i d_i=0,       ∑_i i d_iᵀ=0.

These equations say d_i=t+L(i) with L linear: in each coordinate the values are orthogonal to all affine functions on three bits, and these functions form a self-dual binary code by dimension and orthogonality. For each part the set of sums of distinct pairs must be disjoint from those of all other parts.

## 4. Case 18: the seven four-point parts

The displayed B has t=0. Each d_i with i≠0 is nonzero by Sidon, hence L is injective. In four.cpp enumerate its possible image three-spaces by the least nonzero integer a, least integer b outside the first span and least c outside the next span. The tests are precisely b < (a XOR b) and c smaller than each of its translates by a,b,a XOR b. A change of basis on the quotient allows these three images for the three coordinate vectors, covering all 97,155 spaces.

Modulo translation a four-point part can be assumed to contain zero. The program tries every increasing choice of three further points, testing Sidon and disjointness from the sums in B. It retains the least of the four translated sorted lists, giving 1,938 options, at most eight per d_i.

For each line i,j,k=i+j of distinct nonzero labels, with representatives X,Y,Z, their unknown translations must sum to a point **outside** B+X+Y+Z, or a forbidden four-set results. Precompute this test on every line of nonzero images d_i,d_j,d_k and every choice with disjoint direction sets. All six orderings are entered. Of 1,701,496 disjoint choices 153,000 pass. Recursing over the seven parts uses only direction disjointness and this necessary condition for each completed line; 2,448 assignments remain.

A linear shear makes the translations on labels 1,2,4 zero. For 3,5,6,7 in that order use the line formed with the lowest set bit and the complementary label, already assigned. Try **every** allowed sum of translations on this line. Finally check all 1,035 unordered pairs of the resulting 46 points directly. All 4,476 trials fail.

## 5. Case 17: the odd parts

All parts at nonzero labels are now odd. A single linear shear by L from Section 3 therefore makes all the d_i equal to t. The program odd.cpp enumerates the three- and five-point representatives by growing through zero while ruling out repeated internal directions and directions of B. Each is translated by its XOR plus t, imposing the required sum. Requiring the image of the initial zero to be the least final element removes only repetitions, since any element could have been translated to zero initially. There are 1,003 triples and 5,440 five-sets.

We also use a small sign budget. On U write 16J=−(−1)^Q, with Q a quadratic polynomial zero at the origin, with exactly 136 ones. After the affine normalization on U let r be the image of the original adjoined zero, and use Q in the new **difference coordinates**, i.e. transform its arguments by the inverse linear map only. Then Q vanishes on B+r because all sixteen original central points were J-negative. By (2) with b=−1/16 and p=−1, we have ∑η·16J=91. The number of directions in η on U is

    binom(16,2)+4·binom(5,2)+3·binom(3,2)=169,

using the original A without r. Hence 130 of them have Q=1. Write c for the number of ones among the 120 directions from B minus the point r. Of the remaining 49 directions at most c−81 can have Q=0.

The program uses all 17 choices of r. It solves the vanishing equations on B+r by binary elimination on the 36 nonconstant squarefree monomials up to degree two. Each row uses its largest bit as pivot and back substitution is in increasing bit order. The twenty free bits are enumerated by the standard Gray sequence, toggling bit v₂(i) at step i. All truth tables with 136 ones and c≥81 are kept. Across the choices of r there are 3,162 qualifying tables.

Choose four different five-sets with disjoint directions, in order of nondecreasing cost (number of Q-zero directions), breaking ties by index. A choice is pruned only when repeating its cost at each remaining position would already exceed the budget. The four labels sum to zero. Thus no sum from the first two sets can equal one from the last two. Of 3,876 choices just 408 pass this test. The order of the four labels does not matter: the three partitions into pairs give the three distinct nonzero labels of the kernel in Case 17 above. For each partition the part at that kernel label is a triple. Its directions must be disjoint from all four five-set direction sets, and it must avoid B+X+Y for **both** pairs X,Y of the partition. Charge only the minimum cost of a triple meeting those requirements, ignoring conflicts between different triples. Even this relaxation gives no survivor.

## Reproduction

Use Python 3.10+ and GNU C++17 with assertions enabled.

    sha256sum -c SHA256SUMS
    python3 -BS classify.py
    g++ -std=c++17 -O3 four.cpp -o four
    g++ -std=c++17 -O3 odd.cpp -o odd
    ./four
    ./odd

The expected output is in VERIFICATION.txt. Labels are integers with binary vector addition by XOR. The programs use no external data.
