# Twelve ordered models for two adjacent eight-cells

Keep the [signed-coset and four-cell hypotheses](https://github.com/mxym/math/tree/12a08fab6d27a80bb5115769cb6e668f47673b3c/research/theory-2026-12-13/sidon12-size76-q0-40-signed-coset). Thus in binary dimension twelve we consider a size-76 Sidon set of affine hyperplane width at most 45, nonzero sum g, polar rank ten with q(a)=0 at the nonzero radical vector, split 36+40, projected 40-side rank two, and signed mean λ=0. In this note the cell sizes are **(16,8,8,8)**. Put the 16-cell P at 00 and the 8-cells A,B,C at 01,10,11 using the [anti-radical labels](https://github.com/mxym/math/blob/3dcd8578f9c256818e21cba5f3a58b04b5000c10/research/theory-2026-12-13/sidon12-size76-q0-40-anti-radical-cuts/README.md). E is the common eight-dimensional direction space in X=ker(a)/⟨g⟩.

Consider I,J equal to A,C or B,C in either order. These are adjacent, i.e. the two cells together form one of the anti-radical cuts. **Do not assume this for A,B.** We classify ordered pairs with just the following local conditions:

* Each cell consists of eight distinct points of E with sum zero.
* In their nine-space (adjoin one bit to distinguish the cells) nonzero pair directions have multiplicity at most two, and all nonprincipal Walsh magnitudes are at most eight.

These are necessary: any nonzero projected direction has just two lifts along g, and the cited results give the zero sums and spectral bound. Equivalence uses one common invertible linear map of E and one translation per cell. These translations can both be realized by a single shear of the two label coordinates into E since the two chosen labels are independent. This also translates the third eight-cell by their sum. All other directional data, including W and its character, must be transported by the common map; independent basis choices for different pairs are not allowed.

**Result.** There are exactly twelve ordered models under this local equivalence, with plane counts D in {0,1,2,4} on the cut. The models satisfy the displayed local conditions. No extension to the remaining cells, to a fixed marking of W, or to an actual Sidon set is asserted.

## 1. Dimension and exact fiber sizes

Write U_i for the span of the differences in cell i and s_i=dim U_i. A cell has affine-dependency code (kernel of its augmented columns) of dimension 7−s_i, containing the all-ones word by zero sum. It has no word of weight two and hence none of weight six. Every other nonzero word besides the all-ones word has weight four and gives a plane. If p_i is their number, then 3p_i is the number of directions represented twice, since each plane supplies three pairings and two different pairs with the same direction determine a plane. Hence 3p_i≤14 by the 28 pairs in the cell, and

    (s_i,p_i) = (6,0) or (5,2).

At nonzero t in U_J⊥ the J-cell Walsh magnitude is eight. Both sum and difference with the I-cell sum have magnitude at most eight, so the latter vanishes. Inverting on E/U_J gives exactly 8/2^(8−s_J) points of I per fiber. The symmetric statement holds for J. In particular U_I+U_J=E and N=U_I∩U_J has dimension n=s_I+s_J−8. By the allowed translations and one common basis take

    E=N ⊕ H_I ⊕ H_J,     U_i=N ⊕ H_i,     I⊂U_I,    J⊂U_J.

On each H_i we may still use any invertible basis change, any linear shear into N and translations of that cell. These choices are independent on the two complements and fix N on directions. An invertible map of N must be common.

## 2. Cell geometry with N fixed pointwise

Describe i with j the other cell. Put h=dim H_i=8−s_j.

### h=3

There is one point per fiber: the graph of a map f from the three-space H_i to N. Its Boolean multilinear cubic coefficient is the sum over all eight values, zero. Remove affine terms by translations and shears. The remaining quadratic coefficients are a linear map from the exterior square of H_i to N. It is onto: the graph contains zero and the three coordinate basis vectors after the removal, and these together with the three quadratic coefficients span precisely its direction space. The invertible changes of H_i induce all invertible maps on its exterior square, since the exterior square in dimension three is the dual times determinant, and every invertible binary matrix has determinant one. Rechoosing coordinates may create linear terms, which can again be removed. All surjections to the fixed N are equivalent by precomposition, as is seen by lifting a prescribed basis of N and completing by a basis of the kernel. There is just one form, using the first n coordinates of (xy,xz,yz). No internal direction of this cell lies in N.

### h=2

Above each label t there is a pair with N-coordinates b_t and b_t+d_t. The four nonzero d_t sum to zero. A repeated value forces two equal pairs of values d,d,e,e; d=e would represent one direction four times and is forbidden. Otherwise the four distinct values constitute an affine plane avoiding zero. The labels may be permuted at will, since all 24 permutations of a binary affine plane are affine.

Let V be the span of the four directions. For a fixed assignment of those directions to labels, the remaining invariant is

    ρ = ∑ b_t  modulo V.

Indeed changing one endpoint adds its d_t and these choices reach every sum in the coset. Adding an affine function of t to all b_t does not change the sum. Conversely if two assignments of origins have the same ρ, choose endpoints to make the sums literally equal. Their pointwise difference has zero sum, hence is affine on the binary two-space, and can be removed by a shear and a translation. This proves both directions, not just invariance.

Remove three of the four origins by an affine function. The span of the within-cell differences in N is then V enlarged by the remaining origin, whose class is ρ: the three zero origins at affinely independent labels supply the full complementary two-space on directions. Thus V and ρ must generate N. A noncentral affine plane of directions spans dimension three; d,d,e,e spans dimension two. Consequently:

* If s_i=5 then n=3. Either type is allowed. In the plane type ρ=0 modulo V, and in the repeated type ρ is the unique nonzero class.
* If s_i=6 then n=4. Only the plane type is possible and ρ is the unique nonzero class.

These statements concern the physical coordinates in E, not a further projection by W.

## 3. Relative types under the common linear map of N

For 5+5 both graphs have the unique form. For 5+6 the five-dimensional cell has either the affine plane or the repeated type while the other is a graph. The group on N is transitive on each direction pattern (a basis of the direction space and a noncentral origin for a plane, or an independent pair). After changing N the graph can be restored holding N fixed. This gives two types for each of 5+6 and 6+5.

For 6+6 the two four-direction sets are F=a+R and G=b+T, affine planes in a four-space N avoiding zero. Write r=dim(R∩T).

* If r=0, the two offsets are represented by nonzero elements of the other summands. Independent changes in R,T give one type, with one common direction.
* If r=2, R=T. In N/R the two nonzero offsets are either equal or different, giving two types with four or zero common directions.
* If r=1 put M=R+T of dimension three. Each affine plane is either inside M or outside it. Inside M there is only one translate of the given direction plane avoiding zero. With a fixed complement vector outside M, an outside offset is this vector plus an element of M, taken modulo the respective direction plane. Shearing the complement vector by an element of M adjusts both classes independently: M maps onto M/R ⊕ M/T since the kernel has dimension one. Thus there is one type per ordered inside/outside pattern. The two affine planes meet along a line if in the same coset of M, and are disjoint otherwise.

This gives seven ordered 6+6 types, hence 1+2+2+7=12 in total. The distinguishing invariants (ordered dimensions, repeated type versus plane, and relative types in N) are preserved by all allowed equivalences.

A plane using both cells must use two points of each by the cell bit. Its two pairs have the same direction in N. When one of the cells is a graph there is no such direction, so D is the sum of the two internal plane numbers. For 6+6 the directions in N occur once in their respective cells, so D is |F∩G|.

## 4. Literal representatives and checks

Run `python3 -BS models.py` with assertions enabled and compare to models.log. It prints all twelve ordered pairs as two lists of eight integers, binary bit zero least significant, using the low n bits for N and then 8−s_J bits for H_I and 8−s_I bits for H_J. For the nine-space the program adds 256 to the second list. In the two-point fibers it uses one representative of ρ at label zero, the other three origins zero. Model suffix a/b in mixed dimensions distinguishes the affine plane and repeated types; i/o in r=1 means inside/outside M. Literal finite checks include all unordered pairs (including cross-cell directions), four-point planes, the individual direction spans and all 511 nonprincipal character sums for each representative. In particular all twelve types really occur for the stated local conditions.
