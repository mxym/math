# Exact maximum with any affine order-five symmetry for binary Sidon sets in dimension twelve

**Theorem.** Suppose a Sidon set in V = F₂¹² is invariant under an affine transformation of order five. Its maximum possible size is **66**. More precisely:

| Dimension of the ambient fixed flat | Moving dimension | Exact maximum |
|---:|---:|---:|
| 0 | 12 | 66 (previous result) |
| 4 | 8 | 64 |
| 8 | 4 | 23 |

The fixed flat is a property of the acting transformation, not the subset of its fixed points lying in the Sidon set. No symmetry is assumed for the extra points in the stronger completion statement below.

**Completion and classification (fixed dimension 4).** Suppose a binary Sidon set contains twelve full moving orbits for such an action. Their 60 points form one of exactly two affine-equivalence classes. In each case the only individually addable points anywhere in V are four fixed points; all four can be added together. Thus every Sidon superset of such a core lies in its unique maximal 64-point completion. The completions also form exactly two affine-equivalence classes. This is not a classification of arbitrary 60- or 64-point sets, and does not resolve the unrestricted maximum in dimension twelve.

## The three actions

A binary Sidon set means that the sums of its unordered pairs of distinct points are all different. Affine transformations preserve this condition. Every affine transformation T of order five has a fixed point: take the sum of x, Tx, …, T⁴x for any x. An affine map commutes with an odd sum in characteristic two, and T permutes the five summands. Translate this fixed point to zero. The linear map then splits into its fixed space and a moving summand, since X⁵−1 is squarefree over F₂. The nontrivial factor is irreducible of degree four (2 has order four modulo 5). On the moving summand we can therefore use F₁₆ coordinates with scalar action by a primitive fifth root λ. The moving dimension is positive and divisible by four; this gives exactly the three cases above.

The dimension-zero case is the [previous single-fixed-point result](https://github.com/mxym/math/blob/cce623c3c2bea7732f84c5f0b3b18d7336006950/research/theory-2026-12-12/sidon12-fixedfree-order5-exact66/README.md). Its witness is the known norm-circle 66-set with its center.

Each moving orbit has a fixed label h and five moving vectors λⁱv on one F₁₆-ray. Its ten internal pairs all have fixed-label sum zero. Two orbits on the same moving ray therefore cannot both occur, even with different labels: twenty distinct sums would be needed among just fifteen nonzero vectors. This argument applies to both remaining dimensions.

In fixed dimension eight there is only one moving ray. At most 18 fixed points are possible by the known dimension-eight Sidon maximum; see [Czerwinski and Pott, Table 2](https://www.aimsciences.org/article/doi/10.3934/amc.2023054). This gives 18+5=23. The verifier builds 18 fixed points (zero and the 17th roots of unity in F₂₅₆) and adds an orbit in a complementary four-space, checking all actual pairs. Even without the dimension-eight input, elementary pair counting would give at most 23 fixed points, more than sufficient for the combined bound of 66.

## Fixed dimension four: find a large bank of labels

Write the space as F₁₆² ⊕ F₂⁴. At most six fixed points can occur, by the fifteen nonzero pair sums available on the fixed space. Eleven moving orbits or fewer therefore give at most 61 points. Otherwise keep exactly twelve moving orbits; discarded points need not be restored symmetrically. We prove the completion statement for these 60 points.

Denote by b(h) the multiplicities of their twelve fixed labels. Some affine hyperplane H of F₂⁴ contains at least eight of the twelve, counted with multiplicity. Indeed, if every affine hyperplane contains at most seven, it contains between five and seven by complementation. Each nonprincipal binary character sum W(u) of the multiset then has absolute value ≤2. Parseval gives

    16 Σ_h b(h)² = 12² + Σ_(u≠0) W(u)² ≤ 144 + 15·4 = 204.

A repetition would imply Σ b(h)² ≥14, impossible. But if there are twelve distinct labels, the four missing labels lie in an affine hyperplane (their affine span has dimension at most three), so the opposite hyperplane has eight labels after all.

The fixed-label-zero sector of pair sums has 255 nonzero moving values. The twelve orbits already consume 120 of them internally. Each pair of equal labels on different orbits consumes 25 more. Hence there are at most five pairs of repeated labels, also among any chosen eight.

Choose any eight of the labels on H, allowing repetitions. An affine transformation of the fixed factor makes H the labels 0,…,7. The verifier generates all multiplicity vectors of length eight summing to eight with at most five equal-label pairs. It retains the lexicographically least image under all 1,344 affine permutations of H. These consist of a translation and an ordered independent triple of vectors of F₂³; each extends to the fixed factor. This gives 14 patterns. It is not required that the eight labels exhaust H's contribution.

## Exhausting the moving coordinates

We use ρ⁴=ρ+1 and λ=ρ³ in F₁₆. A vector (x,y) is packed as x+16y, each field element represented by its binary coefficients, constant term first. There are 17 moving rays, with representatives (1,0) and (t,1) for t ∈ F₁₆, and three possible phases 1,ρ,ρ² on each ray. Thus there are 51 moving orbits before specifying the fixed label.

Order the eight marked positions by decreasing label multiplicity and then increasing label. Their first three rays are distinct. An invertible F₁₆-linear map takes those rays, in order, to (1,0), (0,1), (1,1): rescale the first two independent vectors using the nonzero coefficients of the third. A common scalar then puts the first orbit in phase 1. Test all phases of the other two and all moving orbits for the remaining five positions. Only within consecutive equal labels in positions 4 through 8 are orbit IDs required to increase; this permutes interchangeable positions and does not sort across the normalized triple.

For each surviving eight-orbit bank:

1. Allow all four remaining labels to be inside H. All legal candidates with labels 0,…,7 are available for this recursion.
2. Otherwise, mark any one orbit outside H. A linear shear of F₂⁴ fixing H pointwise sends its label to 8. Try all moving orbits for this mark. For the last three allow **all sixteen** fixed labels, including additional labels in H or equal to the outside mark.

Each recursion adds candidates in increasing order in its own list. Its only cuts are insufficient remaining candidates or pair-sum collisions. There is no presupposed maximal section or cap bound.

**Exact mask invariant.** The verifier constructs internal and cross-sum masks by expanding actual pairs, and checks that every used orbit is present in full without any repeat. Different orbits on the same moving ray are handled by their overlapping internal masks. All other cross pairs have nonzero moving component as their rays differ. Each mask bit represents five literal moving sums, with the fixed-label sum retained as a separate index. For a new orbit the two internal bits enter sector zero, then the five cross bits against each old orbit enter the corresponding XOR sector. An overlap is precisely a repeated actual sum. At each node a candidate stores the entire mask that would result from its insertion. Later candidates are retested against this new selection before descent. Thus the recursion covers exactly the legal choices in its ordered lists.

There are 34,336 normalized eight-orbit banks and 7,488 terminal sixty-point leaves with markings and possible repetitions. These numbers are not counts of affine classes. At **every** leaf the verifier checks all 1,770 physical pairs, marks all existing points and all 34,220 sums of three distinct points, and scans the full 4,096-element space. An outside point extends a Sidon set precisely when it is not such a triple sum. Exactly four points survive, each with moving coordinate zero. A fresh simultaneous 2,016-pair test passes on all 64 points. This precludes even one more moving orbit and proves the claimed unique completion without assuming symmetry of extra points.

## Two explicit models and checks of equivalence

In each pair below the first integer encodes the moving representative as above and the second is its fixed label. Include all five moving multiples of each representative, with the label unchanged. The four listed additions are fixed labels with moving coordinate zero.

    A: (1,3) (16,3) (17,5) (72,5) (19,6) (31,6)
       (67,7) (25,7) (23,8) (74,11) (41,14) (30,10)
       additions: 8,10,11,14

    B: (1,0) (16,1) (17,2) (72,3) (44,4) (77,5)
       (78,6) (37,7) (23,8) (33,14) (41,11) (45,12)
       additions: 9,10,13,15

To prove coverage, the verifier exhibits and tests an affine map from A or B at every leaf. On the moving factor it first applies one of four Frobenius powers, then a nonsingular F₁₆-linear map. If u,v,w are the transformed vectors of any three ordered distinct seed positions, put

    d = 1/det(u,v),     e = d·det(w,v)/det(u,w).
    L(x) = (d·det(x,v), e·det(u,x)).

The vectors u,v are independent and d,e are nonzero; this map sends the three rays to the normalized rays in order, with u sent to (1,0). The resulting orbit support indexes possible maps, not equivalence claims. For each possible match the verifier fits a map on the fixed factor by translating one corresponding label to zero on each side and extending the resulting linear correspondences by XOR. It requires an actual bijection on all 16 labels, checks all linearity equations, applies the full affine map to each of the 60 physical seed points and checks exact equality with the leaf, then checks the four additions as well. The numbers covered by A and B are 2,112 and 5,376. The argument only needs successful maps for all leaves, not a claim that every affine equivalence has this form.

For inequivalence, an arbitrary affine map preserves the maximum absolute nonprincipal Walsh coefficient of the set indicator. Direct computation over all 4,095 nonzero frequencies gives A versus B values of **30 versus 20** at size 60, and **32 versus 16** at size 64. These distinguish the models even with unrestricted affine changes. Any invariant 64-set in this fixed dimension must have at least twelve moving orbits, so this also classifies the optimizers.

## Verification and scope

```sh
sha256sum -c SHA256SUMS
g++ -std=c++17 -O3 verify.cpp -o verify
./verify
```

Leave assertions enabled. The terminal line must read

    COMPLETE patterns=14 banks=34336 leaves=7488 A=2112 B=5376 addable=4 jointly_Sidon=64

[Transcript](VERIFICATION.txt). The input hash and exit status are recorded by the runner. The dimension-four proof and its two classes require no external catalogue. The other two dimensions use the cited inputs. No claim is made that these examples are new as individual sets, that all 66-point optimizers are classified, or that 66 bounds arbitrary binary Sidon sets without this symmetry.
