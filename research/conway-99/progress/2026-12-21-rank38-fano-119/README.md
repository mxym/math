# Two additional rank-38 five-support exclusions from Fano populations

Zhang, Yongxian

The branch assumptions in this note are graph-wide at rank 38. No conditional triangle counts, native-H populations or earlier lower bounds on 337 are used by either dual.

1. For the proposed support {020,125,127,230,337} the 100 positive ordinary station multipliers and seven absence equalities give G014≥208342597326697628926256477/563911775680650973196528, so there would be at least 370 oriented graph Fanos. Because 024 is absent, absolute nonzero inner products 1 and 2 between distinct Fano lines are impossible; only 4 can occur. The [one-angle theorem](../2026-12-21-rank38-fano-upper-support/README.md) works for any single nonzero actual absolute angle s∈{1,2,4}: multiply the native bilinear form by 2/s mod 7. Products become 0,±2, and the six-dimensional discriminant remains square since its determinant acquires a sixth power. Thus G014≤52, a contradiction.

2. For {020,024,125,127,337}, 128 positive ordinary multipliers and seven absence equalities give G014≥2114543697845567193184075378527302/5820767166289203830408010106571, hence at least 364 oriented Fanos. Here 230 is absent, so angle four is impossible and all actual pair products belong to {0,±1,±2}. We give a bound of 340 (and, with one further real Gram calculation, 274), again a contradiction.

## Two-angle Fano packing

Use the previous rank-38 reduction to the six-dimensional nonsplit orthogonal space over F7 and to nonzero isotropic vectors; real Fano fields have squared norm 14 and lie in the real −4 eigenspace of dimension 44. On our palette the mod-seven product vanishes exactly when the real product does. Three physical Fano lines cannot be pairwise orthogonal. If a single native image is zero, all other fields therefore have pairwise nonzero products, and they occupy distinct projective directions; the polynomial bound below leaves at most 127 total lines in that case. Two zero images preclude any further line.

For the anisotropic plane with Q(x,y)=x²+y², a point set with all nonzero pair differences of squared length in {2,3,4,5} has at most six points. Translate one point to the origin and enumerate incompatible differences among its 32 candidates. Counts by compatible subset size 0 through 5 are 1,32,312,1104,1280,288, and size 6 is impossible. This is the full finite computation needed in planes.py.

Suppose first that some orthogonal physical pair has linearly independent nonzero native images. A fixed nonzero Fano line f has at most 13 orthogonal neighbors: these are mutually nonorthogonal, and after quotienting f-perp by span(f) they remain isotropic in a four-dimensional minus space. If there are multiple neighbors, none can project to zero and no two project to the same projective direction. Pin one of them, e. Orient each other neighbor to e·w=1 or 2. In a fixed-value class the vector difference lies in e-perp, and its norm is that of the difference of its two anisotropic tail coordinates. Hence the native product is −Q(t−s)/2, so tails have all squared distances in {2,3,4,5} and no repeats. This gives 1+2·6=13.

Pin the independent orthogonal pair f,g, making them the two first directions in two separate hyperbolic planes. No other physical line is perpendicular to both. At most 12+12 extra lines are perpendicular to one. Orient any remaining line to product 1 or 2 with f; the product with g has four possibilities. In each of the eight resultant classes the components on the dual hyperbolic directions are fixed. As before, the product of two is −Q(t−s)/2. There are at most six tails, each of multiplicity at most two by forbidden orthogonal triples. In total there are at most 2+12+12+8·6·2=122 lines, i.e. 244 oriented fields.

Otherwise, all physical orthogonality happens within a repeated native projective direction. Each direction has at most two fields. Select one representative of each direction, say n in all. They have no zero pair products. For each representative u, the polynomial P_u(x)=((u·x)²−1)((u·x)²−4) vanishes at all other chosen representatives but not at u (native isotropy). Hence their restrictions to the isotropic vectors give n linearly independent functions. Degree-four homogeneous forms in six variables have dimension 126, of which at least 21 vanish on the null cone as multiples of its quadratic form by an arbitrary homogeneous quadratic; degree-two forms similarly give at most 21−1=20 dimensions. With the one-dimensional constant space this bounds n≤(126−21)+20+1=126. This upper bound needs only divisibility of the listed forms by the quadratic, not that it generates the full finite vanishing ideal.

For each doubled direction choose actual orientations f,g with native g=λf, λ≠0. If λ=±1, reduction is injective on {±1,±2}, so g·h=±f·h in real numbers for every other direction h. If λ=±2 then f·h must be ±1 and the real ratio is ±2; if λ=±3 then f·h must be ±2 and the real ratio is ∓1/2. In every case, for a fixed double there is one real multiplier μ with this property simultaneously against all other fields. The vector g−μf is nonzero since f,g are physically orthogonal and both have norm 14. These normals for the m doubled directions are mutually orthogonal, giving m≤44. Thus n+m≤170 lines or at most 340 oriented fields, already sufficient.

Optionally, in each doubled pair project the field of larger surviving squared norm off all the normals. Its squared norm is at least 7: the two projected squared norms are 14/(1+μ²) and 14μ²/(1+μ²). A singleton retains squared norm 14. For representatives from different blocks the projections do not change their mutual products since every normal is perpendicular to all other blocks. Hence the n-representative Gram K has rank ≤44−m, trace ≥14n−7m, and tr(K²)≤196n+4n(n−1). Cauchy–Schwarz gives (14n−7m)²≤(44−m)(196n+4n(n−1)). On 1≤n≤126, 0≤m≤min(n,44), the maximum n+m satisfying this integer inequality is 137 (n=126,m=11). Thus the sharper **G014≤274** holds for this actual {1,2} palette; it is not automatically a real bound for a differently scaled physical palette.

## Scope and replay

Together with the prior 117/126, this gives **119/126** of the exact-five supports at rank38 with no018 and no026 excluded; six without121 and one with121 remain. All seven require 127 and 337, and no conclusion is drawn here about larger supports, other ranks, or graph existence. The two stricter floor checks use only ordinary source station rows and the seven named exact zero rows. Replay verify.py (optionally against the matching full canonical 138-basis chart) and planes.py. Package SHA256 f467a264a492101ab9886f3dec8d70783581e3a7ee0ec19eb080ddd35dbd7c49.
## Remaining seven supports

All rows include 337. The other four members in the specified twelve-type selection are:

```
016 020 024 127
016 020 125 127
016 024 127 230
016 125 127 230
016 127 226 230
020 125 127 226
020 024 121 127
```

An independent replay matched all 182 selected forms against the canonical 138-coordinate station chart. The two rational bounds, all planar compatibility counts, and the integer real-Gram maximization were reproduced.
