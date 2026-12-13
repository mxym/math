# Positive exterior Gram: separation of the ten/twelve types and a uniformity gate

Author: Zhang, Yongxian.

## Scope and claim

Let X be a 118-cap in PG(6,3) with hyperplane maximum ≤46, projective four-space maximum ≤19, pencil widths (46,43,43,43) on every true 19-cut, and at most eight points in each solid of every hyperplane of width ≥45. Suppose its Gram over F₃ is zzᵀ with z an exterior projective point.

1. All width-46 sections have the same type W10 or W12, indexed by their number of 19-cuts.
2. On any width-46 section H take a cut of size 18 **missing z**. Its three companion hyperplanes all have width 42. In coordinates with H at infinity the 72 exterior labels have counts (24,24,24) on that direction. The same counts hold on the 19-cut directions by pencil balance. Together this gives 115 directions for W10 and 66 for W12. For W12 there are fifteen additional 18-cuts through z; this result does not assert uniformity there.

The result is conditional and does not exclude either type on its own.

## Input and separation

For a hyperplane with normal n and width w we have w≡118−(n·z)² modulo three. In particular each width-46 or width-43 hyperplane contains z, and so does their intersection in every 19-pencil. The fixed low-rank census of mxym/math 58d4729b75a1dc59b6e25ee5e62e624f46211404 and 8fd4c7254c46258e6d9f2fa546dfc3513da6414e applies to every H of width 46, as explained in 1110cc46aab76fc57c44ecae3732da4168e77900: each has a 19-cut, and all 19-cuts there have the common point z. The twenty-cut rows have an actual common point only, and the eight-cut case is excluded by 1110cc46. All here and below use the solid bound inside H; it need not be assumed globally.

Reconstruct the seven remaining rows. Each has a unique common projective point, exterior, so there is no choice of placement for z in that row. For every cut containing z count its actual points and its secants through z, by testing whether either other point of a pair's line equals z. The W10 row gives exactly the pairs (19,0),(16,0),(10,0), with multiplicities 10,90,21. Every W12 row lacks 10 entirely on these cuts, and every size 16 or 19 cut through z there has at least two such secants. Distinct 46-sections meet in a four-space through the **same** z. Its actual point set and secant count cannot depend on the section, so the two types cannot coexist.

## The off-z 18-cuts

Fix such an H and an 18-cut K in it missing z. If any companion had width 45 it would have no 19-cut by the pencil hypothesis. Both H and this companion lie in Hill parents by the solid bound and local Hill containment (add49445486c2b428dcb3683525174fd72d747e7, hill44). The left section here is the entire 46-set; **no deletion is made**. The right side is a 45-subset of four-space maximum 18. The common four-space meets each parent in a 20-set by the Hill spectrum 11/20.

We reuse only the actual gluing theorem and bank inventory from 1d44672d654a9d98e9f58776f1d36d38206d8190 and 2db5593d4e13f0815ca68272076e45c6ec20d687, not the older 45+45 numerical bound. Specifically, each 20-cut and pair of missing points can be put in one of thirteen flags by full-parent maps. In each flag the actual 18 common points have just the two indicated available extensions subject to the cap and solid bound. The second parent thus uses the same full 20 directions. All relative projectivities of those directions matching the actual 18-set carry the entire right bank inventory to the inventory at the chosen flag, after one common affine translation and possible sign. This last freedom is absorbed by the choice of the right transverse vector f and does not act on the left bank or the common subspace. The gluing verification concerns the common directions and the **right** banks; it does not require the left 46-set to have four-space maximum 18.

The script starts with the original chart of each row. It uses basis(g) from frames.py to identify its Hill parent. The full-parent generators are checked and their words on 58,520 flags tabulated afresh. Pull each distinguished (cut, omitted pair) back to a flag by the inverse word. Check the entire transported 46-set and pull back the chosen normal to its original chart. The output flags.json is indexed by low-row key and then lists original normal index, assigned flag and full left deletion mask. The flagged normals equal the explicitly computed off-z 18-cuts, giving 105+6·54=429 incidences. Only identical (flag, left mask) pairs are merged for the next step, leaving 171 cases. The conflict graph no longer uses the mark z.

## Residual capacity

In each case pair the 28 actual affine labels U on e with each of the two or eight 27-point banks B on f. This makes 1,344 pairs in total. The two other rays e+f and e−f are kept distinct. On them the candidate sets are C=F₃⁵∖(U+B) and Z=F₃⁵∖(U−B). Indeed one point from each of U,B determines a line whose two remaining points have those labels. Within either remaining ray, a pair with difference along a true K point conflicts. For c on e+f and d on e−f there is a conflict when −c−d belongs to U or d−c belongs to B, by taking the sum or difference of the two full vectors. Partition the colored candidates into cliques of these forbidden pairs. This is an upper bound, not a test of separate attainability.

joint.json lists [flag,left deletion mask,zero-based right index,|C|,|Z|,cliques] with vertices in lexicographic C order followed by lexicographic Z order; right indices refer to the flag's sorted rows in verify.log. The independent direct.py uses neither the signed formulas nor the clique generator. It rebuilds all 73 fixed points in seven projective coordinates, forms every actual cross-bank secant, checks the two pools and their full partition, and checks every within-part pair against the fixed points by actual projective collinearity. There are 38,535 pair checks. The numbers of cliques have histogram

    32:184, 33:64, 34:9, 36:227, 37:318, 38:387, 39:155.

Every count is ≤39, whereas 118−18−28−27=45 more points are required. Thus no such companion has width 45. Each companion misses z since its intersection with H is K. Its width is therefore divisible by three and at most 42. The three widths sum to 118+3·18−46=126, forcing all to be 42. Subtracting the 18 common points gives the claim.

## Verification

Use Python 3.10+ with assertions in the unpacked directory. The included rank and deletion logs and earlier relative-gluing results are pinned inputs. Neither the original low-rank census nor the older 45-bank generation is being counted as rerun.

    sha256sum -c SHA256SUMS
    python3 -B -S off18.py > first && cmp first off18.log
    python3 -B -S direct.py > second && cmp second direct.log
    sha256sum -c SHA256SUMS
