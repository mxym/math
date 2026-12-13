# A joint two-bank bound for a pair of Hill 45-subsets on a common 18-cut

Author: Zhang, Yongxian.

## Local theorem

Take a cap in PG(6,3). In two distinct hyperplanes choose two 45-point subcaps with these properties:

* The common projective four-space K has exactly 18 cap points. Both chosen subcaps contain all 18.
* Each chosen subcap is contained in a Hill 56-cap of its own hyperplane and meets each projective four-space there in at most 18 points.

Then **the two other hyperplanes on K contain together at most 42 cap points outside K**. This is a bound, not an assertion of sharpness. No solid bound is assumed on those two other hyperplanes. Extra points of the original cap in the two chosen hyperplanes can only impose further restrictions.

Thus, in a 118-cap, two such 45-subcaps cannot occur if the two chosen hyperplanes have sizes at most 46 each: at least 118−18−28−28=44 further points would be needed. Actual widths 45+45, 45+46 would need totals 46 and 45 respectively, not both 46. In those two cases if every width is at most 46 then the individual lower bounds are respectively 18 and 17. Neither individual threshold is the basis for the theorem.

## Relative coordinates

Use the full fixed-parent enumeration of mxym/math 1d44672d654a9d98e9f58776f1d36d38206d8190. Its original verify.py, delete.cpp and verify.log are pinned here byte for byte. An 18-cut lies on a 20-cut of the parent. The 58,520 choices of that cut and its omitted pair reduce to 13 flags by checked full-parent maps. Each flag admits either two or eight possible 27-point banks, with positions fixed. Map the first subcap to one of these presentations. A linear coordinate change on its six-space extends to the full seven-space by completing a basis.

For clarity, the point sets in the shared projective four-space are denoted by K₀ (18) and D (20). The common five-dimensional vector coordinates are obtained by dropping the first nonzero coordinate of the fixed cut normal p. For a point not on K, first normalize its p-evaluation to one, then drop that coordinate. This gives the list A of 36 affine parent labels. In each retained flag the program checks all 121 projective directions, with the 18 true points fixed. Exclude each real point, every secant point, and all points on any eight-point solid in K. The remaining directions are precisely D∖K₀. The full D itself has solid maximum eight and is a cap. Hence both parents have this same D under any actual identification on K, because their directions are 20-caps with solid bound eight. The two missing directions are never used as actual points.

Normal indices 0, 2 and 8 occur in the representative flags. For every ordered pair of these charts joint.py enumerates all linear maps taking one D onto the other up to overall sign:

| From / to | 0 | 2 | 8 |
|---:|---:|---:|---:|
| 0 | 160 | 160 | 0 |
| 2 | 160 | 160 | 0 |
| 8 | 0 | 0 | 720 |

The ten two-point solid sections of D form a perfect matching of its points. Therefore matched points must map to matched points. Build a basis from D, favoring points with known mates and spans containing more points. At each step try every unused target point (or its forced mate if applicable) and both signs, with just the first sign fixed. Require independence, and test each newly spanned point of D against actual membership, injectivity and forced pair incidence. At full rank directly check equality of the 20 images and the target D. Thus neither a numerical cut spectrum nor a mere abstract point permutation substitutes for a matrix.

Each of these 1,360 maps M satisfies M(A_source)=u+ε A_target for some vector u and ε=±1, by direct comparison on all 36 labels. The other global sign just negates both u and ε. For each ordered flag pair, every map identifying the actual 18 points is also checked to carry its whole bank list onto the target bank list after subtracting u and multiplying by ε. In particular we have not assumed that normalizing the two flags independently fixes their relative gluing. A source transverse vector mapping to f+v, with v in the shared space, can be replaced on the target side by f′=ε(f+v+u): the image of each exterior point is then projectively f′ plus its target label. The first transverse vector e is unchanged. The remaining two rays are both retained with this single choice of f′.

## Joint bound and direct certificates

Write f for the resulting second transverse vector. The fixed exterior banks U,B on e,f have 27 entries each. In the remaining rays e+f and e−f, the labels lie respectively in

    C = F₃⁵ ∖ (U+B),       Z = F₃⁵ ∖ (U−B).

These exclusions are exactly the other two points on each line joining one fixed point from each bank. Use distinct colored vertices for C and Z even at the same label. Join vertices in the same ray if their difference has direction in K₀. Join opposite vertices c,z when −c−z∈U or z−c∈B: adding the two full vectors cancels f and gives −e+c+z, while subtracting the second from the first gives −f+c−z. Every edge therefore precludes simultaneous selection. A partition into cliques bounds the total chosen by the number of parts. There is no assumption of independent attainability on both rays.

All 3·2²+10·8²=652 ordered bank pairs are covered. The histogram of numbers of parts is

    31:51, 32:21, 33:8, 34:32, 35:11, 36:71, 37:56, 38:172, 39:142, 40:86, 42:2.

The file cliques.json gives [flag, first index, second index, |C|, |Z|, diagnostic status, cliques]. Indices are zero-based in the sorted deletion-mask lists of verify.log; vertices are the lexicographic C list followed by the lexicographic Z list. The independent direct.py re-creates both pools by actual seven-coordinate projective secants, using neither the above signed formulas nor the clique constructor. In all 652 cases it checks the vertex partition and a real projective collinearity for every pair in each part.

As a separate positive-control diagnostic, joint.py checks the C bank alone for targets 17 and 18, using forbidden K₀ differences and affine zero triples. Its recursion splits on a candidate, excluding it or including it while adding the edges for all newly forbidden triples; each color bound partitions the current candidates into forbidden cliques. A node limit is an error. In 396 cases even 17 fails, 144 allow 17 but not 18, and 112 allow 18. Both first successful sets are printed explicitly and all positive sets are checked directly. The joint proof does not use the diagnostic statuses.

## Application: the common-point case of the rank-one 45-section

The following assumptions are additional. Take a 118-cap with hyperplane maximum ≤46 and four-space maximum ≤19, in which each true 19-cut has pencil widths 46,43,43,43, and every hyperplane of width ≥45 has at most eight points in each solid. Suppose its ambient Gram is aaᵀ+bbᵀ for two distinct **actual cap points** [a],[b]. Let G be a 45-point hyperplane section with b the common point of all its 18-cuts in the rank-one case of 1d44672d. These conditions are not claimed in general.

Every true 45-section avoids 19-cuts by pencil balance. Such sections, and any 45-subsets of 46-sections used below, lie in Hill parents by the solid hypothesis and *Local Hill containment down to 44 under the eight-point solid bound*, mxym/math add49445486c2b428dcb3683525174fd72d747e7, component hill44 SHA-256 2a98dbca86afaec383cf0ffdfbb861cef8a3e693335a347c9d491b23c3ee2490. A hyperplane of width 46 or 43 contains both a and b: its normal n satisfies (n·a)²+(n·b)²=0 in F₃. Thus every true 19-cut contains both by the pencil hypothesis. Also G does not contain a.

On any of the 44 true 18-cuts of G a second 45-section is impossible by the local theorem. A 46-section there is equally impossible: remove a from it, retaining the whole 18-cut while destroying every 19-cut in that section. It now has the required 45-subcap, and the two other rays still need 45 actual points in total. Deleting a is only a relaxation for constructing the conflict graph, not an additional available point.

Use G at infinity and a as affine origin. As in 1d44672d the 73 exterior labels have sum and Gram zero, and removing their origin leaves 72 labels L with the same two properties. For each actual 18-cut p the three counts of L with p·x=j are all multiples of three, by their total, first and second moments. The corresponding companion widths are 19 plus the first count and 18 plus each other count. They have residues 1,0,0, so 44 is impossible too. With widths at most 43, each count is at most 24 after rounding down to a multiple of three. Hence **all 44 directions have counts 24,24,24** for the same 72 labels.

One explicit consequence: project labels in L modulo b. None projects to zero and no two have identical projected vectors, by the forbidden direction b and the affine origin. The 44 directions obtained by projecting G∖{b} projectively are called the first class. The 11 omitted Hill points give the second class; the remaining 66 projective directions form the third. For all 80 retained rank-one rows, direct.py checks their disjointness and that a projected point of the three classes is annihilated by respectively 17, 8 and 14 of the 44 cut normals. These transport under the original projectivities. Let x,z be the numbers of labels in the first two classes. Then

    17x + 8z + 14(72−x−z) = 44·24,    hence x−2z=16.

Each first-class projective direction has at most one label. Indeed, writing g for its actual lift in G, opposite nonzero projected labels would lift to g+i b and −g+j b with i,j both nonzero (the origin excludes direction g). If i=j their difference is along g; if i=−j they complete a line with the origin. Thus x≤44. This is a necessary condition, not an exclusion of the common-point case or an improved global bound.

## Reproduction

Python 3.10+ with assertions, GNU C++17 and POPCNT for the optional original flag replay.

    sha256sum -c SHA256SUMS
    python3 -B -S joint.py --full > replay && cmp replay joint.log
    cmp cliques.generated cliques.json
    python3 -B -S direct.py > check && cmp check direct.log

Omit --full only to skip rerunning the original pinned 45-subset enumeration.
