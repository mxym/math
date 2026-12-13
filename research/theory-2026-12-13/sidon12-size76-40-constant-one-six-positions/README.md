# A six-position restriction and the twelve-index projection dictionary

Assume the [fourteen-position hypotheses](https://github.com/mxym/math/blob/169bd02b7e4f00eb0717e6f9e4c0699b196033ea/research/theory-2026-12-13/sidon12-size76-40-constant-one-fourteen-positions/README.md) with **cell sizes 12,12,8,8**. Thus this concerns a putative 76-point binary Sidon set in dimension twelve, width at most 45, nonzero sum g, polar rank ten, q(a)=0 at the nonzero radical element, split 36+40, rank two for the projected 40-side, λ=1/8, Z empty and L identically one.

**At least one of the two twelve-cells has projected moment rank four.** This deletes three of the nine marked positions for these sizes. Independently, we classify a relaxation of a single twelve-cell on the six-space, including repeated projected points. There are thirty affine types in this dictionary. These counts are not counts of feasible marked positions or lifts. No exclusion of the whole profile or of nonconstant L follows here.

## 1. The common radical

Use the [constant-one partition notation](https://github.com/mxym/math/blob/ba85260baf9fbd4bd3a06c7afe0cc5c08ce9acc5/research/theory-2026-12-13/sidon12-size76-40-constant-one-partition/README.md). On the six-space K* let s be the quadratic sign with sum eight, p=(1+s)/2, and J:K*→K its invertible polar matrix. The pairing on K is B(x,y)=⟨J⁻¹x,y⟩. The signed cell transforms vᵢ on the marked sheet ξ have magnitudes 0,4,8, and gᵢ=vᵢ/4 mod 2. The four selector flats

    Dᵢ = {t∈K* : t|_{Eᵢ}=aᵢ},        1_{Dᵢ}=gᵢ+p mod 2

partition K*. Their normal planes Eᵢ span a space R of dimension two or three with B of rank two there. The projected moment Mᵢ is the polar of gᵢ. Its rank is six exactly for isotropic Eᵢ, and four otherwise. Set rᵢ=|Dᵢ∩{p=1}| and Hᵢ={t: |vᵢ(t)|=8}. These sets are disjoint and Hᵢ⊆Dᵢ. Parseval gives

    hᵢ = |Hᵢ| = nᵢ + 2mᵢ − 13 + rᵢ/2,

where mᵢ is the signed count of unordered pairs of distinct indices projecting to the same point in this cell.

For clarity we repeat the common parity calculation from [the singleton analysis, §1](https://github.com/mxym/math/blob/6f5d2fd8076945ce9ccc7f060a5104c27e3f5aef/research/theory-2026-12-13/sidon12-size76-40-constant-one-singleton-shapes/README.md), without its size specialization. Summing vᵢ²=16gᵢ+64·1_{Hᵢ} and using ∑gᵢ=2+s as integers, Fourier inversion on K gives, with H the union and ŝ=8(−1)^Q,

    40δ₀ + 2ℓ⁻ = 32δ₀ + 2(−1)^Q + widehat{1_H}.

Here ℓ⁻ counts within-cell pairs with given projected sum, weighted by their sign products; it is odd everywhere on K by [projected occupancy](https://github.com/mxym/math/blob/ffd93177f65da3fcae5755227fe54bcf472d77d5/research/theory-2026-12-13/sidon12-size76-40-positive-repeat-cut-identities/README.md). Thus the transform of 1_H is divisible by four; comparing each entry with its value at zero gives XOR H=0.

Suppose now that both twelve-cells have isotropic normals. The possible sorted r lists by the partition proof are (6,10,10,10), (6,8,10,12), (8,8,10,10), with isotropic entries 8 and 12. Hence the eight-cell normals are nondegenerate. Necessarily R has dimension three. Write z for the nonzero vector in its polar radical. Every isotropic plane in R contains z, since otherwise it projects onto the nondegenerate quotient, and no nondegenerate plane contains z.

The two twelve-cell selectors disagree at z. Indeed, for different normals that is the only nonzero common vector, and disjoint selector flats require disagreement on their intersection. If their normals coincide, take the intersection of this common plane with one of the nondegenerate normals. Its unique nonzero vector is not z, and both twelve-cell selectors agree on it since both must disagree with the eight-cell selector there. They are distinct functionals on the common plane, so must disagree on z.

Each twelve-cell has odd hᵢ by Parseval, hence contributes a point in its own selector flat to XOR H. Their two contributions differ on z. Each eight-cell has zero contribution on z: for r=6 the high set is empty or an affine plane; for r=10 it is empty or a pair of sum J⁻¹n for some n∈Eᵢ by §§3–4 of the partition proof. Indeed magnitude eight in an eight-cell requires all eight signed terms to agree, so if nonempty this set is a coset of the annihilator of the affine direction. We have ⟨J⁻¹n,z⟩=0 since n∈R. This contradicts XOR H=0.

In the fourteen-position notation this deletes C88C at 01,24,36,57 and at both rows starting 03,14. The six remaining words are:

| selector labels | size words (C=12) |
|---|---|
| 0,1,2,3 | 88CC |
| 01,24,35,67 | 88CC |
| 01,24,36,57 | 88CC |
| 04,15,27,36 | 88CC, 8C8C |
| 04,16,27,35 | 88CC |

## 2. Exact domain of the local classification

Let Y be a multiset of twelve points on K, with binary sum zero, affine span K, moment M=∑ yyᵗ of rank r=4 or 6 and at most three coincident unordered pairs of distinct indices. In this section Y denotes just this local list. These conditions are necessary: the sum and rank follow as above, the coincidence bound from projected occupancy, and the full span because on the trivial sheet the energy bound ∑Fᵢ(t)²≤64 at nonzero t forbids an unweighted cell coefficient of magnitude twelve. The energy bound follows by squaring the four label extensions (all 0 or ±8 there) and inverting the four-character matrix.

Write G for the 7 by 12 matrix of columns (1,y), so rank G=7. Its dependency code C=ker G has dimension five, is even and contains the all-ones word. The upper row and left column of GGᵗ are zero by even size and zero sum, so rank GGᵗ=r. The intersection C∩C⊥ is the radical of the row space of G under the coordinate dot product; it has dimension 7−r. It is also the radical of C. Consequently a generator of C has Gram rank 5−(7−r)=r−2. Weight-two words of C count precisely the projected coincidences.

Take the first generator row of C to be all ones. Its columns then have the form (1,x) for a multiset V of twelve points x in the binary four-space. They affinely span, their sum in the four-space is zero by evenness of C, and the four-dimensional moment has rank r−2. Conversely every such V passing the weight-two bound gives a list Y by taking a basis of C⊥ starting with ones. The rank, sum, span and coincidence checks above run in reverse. Multiplicity is used on both sides.

Affine equivalence of the Y lists, permutation equivalence of C, and affine equivalence of the V lists are the same relation: once the all-ones first row is prescribed, a change of row basis retaining it acts by an invertible affine change on the remaining rows. This applies to both C and C⊥.

## 3. Exhaustive anchored enumeration

Choose an ordered affine basis among the distinct values in V. Normalize to A=(0,1,2,4,8), in integer bit coordinates. The seven remaining values are sorted; among the 54,264 possible initial six with repetition, the last is forced by zero sum and must be at least the sixth. There are 10,659 such tuples. The rank and weight-two tests leave 10,042.

We join normalized tuples by two types of changes:

* swap two adjacent members in the ordered anchor basis and renormalize;
* exchange an anchor a with one extra x when the affine coordinate λₐ(x) is one. The reset is y ↦ y+(a+x)λₐ(y); this interchanges a and x and fixes the other anchors. Only one occurrence of x is exchanged. An unchanged value can be skipped.

These are actual affine maps. Conversely, in a fixed V all bases of the augmented support columns are connected by such exchanges and reorderings. Given a target basis, take a target column absent from the current basis. Its expansion uses a current column outside the target (otherwise the target is dependent), which can be replaced. Repeating increases the overlap to five. Thus the connected components are exactly the affine classes, not merely a cover. The check program also rebuilds the normalized tuples for each representative by directly trying **all ordered bases** in its support, without the exchange search.

## 4. Counts for a prescribed moment

All alternating moments of a fixed rank are congruent by successive splitting of nondegenerate pairs. For fixed M let h be the order of its stabilizer in GL(K). For r=6 this is 63·32·15·8·3·2=1,451,520 by counting symplectic bases. For r=4 a stabilizer preserves the four-dimensional image and gives 720 choices there, six on the quotient and 2⁸ for the off-diagonal map from the quotient into the image, hence h=1,105,920.

For each class, let b be the number of ordered bases from the distinct values in V, l the number of normalized tuples in the class, and m(S) the product of factorials of multiplicities in a list S. An affine automorphism of V is fixed by its action on a basis. The ordered bases with the same normalized tuple are exactly one orbit of this free action. Hence there are b/l affine automorphisms of V. The coordinate permutation group preserving C has order (b/l)m(V); counting the same group on C⊥ gives the physical affine stabilizer order

    a = b m(V) / (l m(Y)).

Every affine automorphism of Y preserves M since translations leave the moment unchanged. No nonzero translation fixes Y: pairs {y,y+t} including multiplicities would give a sum of six pair matrices, of the form xtᵗ+txᵗ (the six ttᵗ terms cancel), of rank at most two. Thus among all Y in one affine class, those with prescribed M form a single orbit under the semidirect product of translations by the linear stabilizer, and division by translations gives exactly h/a classes.

| r | affine types | fixed M, 0 pairs | 1 pair | 2 pairs | 3 pairs | total fixed M modulo translation |
|---|---:|---:|---:|---:|---:|---:|
| 4 | 20 | 23,760 | 57,600 | 37,920 | 32,896 | 152,176 |
| 6 | 10 | 24,528 | 60,480 | 55,440 | 11,200 | 151,648 |

This classification is only for the data in §2. It does not allow independently moving two cells by arbitrary affine maps after their relative markings and positions have been fixed.

## 5. Replay

With Python 3.10 or later and assertions enabled, run in a fresh directory:

    python3 -BS seed.py >seed.log
    python3 -BS check.py >check.log

Compare both logs and edges.txt with the archived originals. Each edge row gives class ID, parent and child seven-tuples, then the five images of A under an affine map taking the full parent list to the full child list. In seed.log each row gives ID, (moment rank, coincident pairs, number of weight-four and weight-six dependencies), extras, anchored count, affine stabilizer order, fixed-moment translation count and twelve actual K values in a representative (its moment is not normalized). The direct check reconstructs all dependency words on the physical lists as well as the ordered-basis orbits.
