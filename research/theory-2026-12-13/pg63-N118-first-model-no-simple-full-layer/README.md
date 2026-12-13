# No simple full layer at any of the thirty 16-cuts

Author: Zhang, Yongxian.

Assume a 118-cap in PG(6,3) with all four-spaces of size at most 19. At infinity take the specified 46-point H of (0,21201328,55), and the projection R with rows 000001, 000110, 012122, 101002. This includes the other seven presentations using their verified transport to the first one. The kernel of R is spanned by a=010120, b=122000, both actual points at infinity. Use the actual thirty projective directions h for which hR annihilates sixteen points of H.

**No layer hR x=r consists of exactly 27 affine points with distinct R-labels.** Together with the one-double exclusion at mxym/math 97259d0 this proves that any such layer with exactly 27 affine points has at least two doubled sites. This does not assert that a layer with 27 affine points exists. Neither result requires a bound on the number of doubles in the other layers or the affine moments.

## Normalization and search

This supplement includes the unchanged common.py, groups.json, sweep.py and cover.cpp from mixedouter.tar.gz (SHA256 26a368afa86f12b2b2d41af2890ee2ef2b6c79055210d252d3feae4b96ad5207). plain.py uses the same verified physical section S of R and the same nine distinct shifts ia+jb in each fibre, index 3i+j. Translate the whole affine set once to put the layer in residue 1, preserving forbidden differences, sums of triples, and every width bound used. The projected layer now contains every one of the 27 labels in this residue. Translate the entire affine set further by a single element of ker R so that the first label in lexicographic order has lift S(y₀). There is no doubled centre in this test. All nine shifts at the next label y₁ are tried. A direct rejection means that the difference of those two actual points represents an actual member of H.

For every other choice these two points are fixed and 25 singles remain. Unlike the original one-double call, their labels are distinct. In particular, −x₀−x₁ may be a candidate in a third fibre, so it is explicitly excluded from the initial domains. A native input includes the physical coordinates of both fixed points and all 25×9 possible lifts. The native code uses two fixed physical points, not equality of their projections. It tries every shift at the next remaining single, suppresses forbidden differences to H and triples together with either fixed point or an already chosen other single, and rejects any strip exceeding the bound 19 including the fixed and infinity contributions. The 121 strip directions and their three translates are as in mixedouter. No phase restriction is imposed.

Every completed inner layer A of 27 points must leave room for 45 outside points in the other two layers. Start with all 486 physical possibilities in those layers, remove points whose differences to A represent H, and partition the survivors into cliques of the conflict graph with edges [u−v]∈H or −u−v∈A. Each clique has capacity one. A partition of size less than 45 rules out the leaf, while a failure to find one would halt as unresolved. The independent-fibre shortcut remains disabled.

The first run tests 0120. The other run tests all other 29 actual directions. The 270 second-lift choices give 46 direct rejections and 224 native searches. They visit 2,568,138 nodes. Only 0120 and 1102 have surviving inner layers (15,120 each). All 30,240 leaves have a cover by at most 39 cliques. No node limit or unresolved outcome is accepted.

## Reproduction

Python 3.10+ and g++ supporting C++17, from the unpacked directory:

    sha256sum -c SHA256SUMS
    python3 -B plain.py > first.out && cmp first.out one.log
    python3 -B plain.py --rest > rest.out && cmp rest.out rest.log
    python3 -B witness.py > direct.out && cmp direct.out witness.log

The independent witness.py uses the explicit positive local 0120 layer from mxym/math 8ce9f4a89384a5cdba085ae7f554b3449b58caab. It translates all points by 000120, checks every pair, triple, projected label and strip, and recovers lift code 1 for the second label after fixing code 0 for the first. It tests the 729 physical vectors directly, recomputes the 61 exterior vertices, and independently partitions them into 35 cliques recorded in full. This is a positive inner layer and a negative extension test, not a 118-cap.
