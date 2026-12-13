# Negative rank-one Gram on an exterior point under balanced 19-pencils

Author: Zhang, Yongxian.

## Statement and first reduction

Let X be a 118-cap in PG(6,3) with hyperplane maximum ≤46, four-space maximum ≤19, every 19-pencil of widths 46,43,43,43 and each solid inside any hyperplane of width at least 45 containing at most eight cap points. Its Gram cannot be −zzᵀ for an **exterior** projective point z. The actual-point case was excluded separately in mxym/math ec5effe6aec386d7e668e31e077ad0330d592749. No exclusion of the positive exterior sign or overall bound is asserted.

Suppose otherwise. As in that result a 19-cut exists by 977bec411913bbafca5c80ba271e1417ec586772 and 92162703444d8415f28a9fb41fb99e075b82ef40. Fix a 46-section H on such a cut. Every hyperplane of width w with normal n has w≡118+(n·z)² mod 3. Every width-46 or width-43 hyperplane contains z; hence every true 19-cut contains z. This uses z as an ambient point, not as a member of the cap.

Write W for the normals of true 19-cuts of H, V for those of 18-cuts, and Z for the projective points annihilated by W. The nonempty set Z contains z. In particular the linear rank of W is at most five. Apply only the **local** census of 58d4729b75a1dc59b6e25ee5e62e624f46211404 (n46-rank118.tar.gz SHA-256 88a31617aae8a69e77de01030291c5c0be257ecf246bcb17b2cdd3605f37faeb). Its hypotheses are met: a distinguished 19-cut, no 20-cut and no nine-point solid in this 46-section. The 22 deficient-rank rows of low.log suffice; nothing about a nonzero exterior sum is needed.

For every row frames.py reconstructs all 46 points, tests all 364 projective normals and obtains:

| Number of rows | W | V | Points of Z | Of them in X | 18-cuts avoiding each exterior choice of z |
|---:|---:|---:|---:|---:|---:|
|12|8|72|4|2|72|
|1|10|105|1|0|105|
|6|12|69|1|0|54|
|3|20|90|1|1|not applicable|

The last three rows give no possible z. The rank census may give more than one presentation of the same section; no row is discarded merely from having the same spectrum as another.

## Which 18-cut to use

For any true 18-cut K of H avoiding z, the other three widths sum to 126, all 2 modulo three since their hyperplanes avoid z. Thus they are (44,41,41) or (44,44,38) up to order. Choose a 44-section G. The proof in ec5effe6 applies unchanged to G: it has no 19-cut by the pencil widths, hence no solid of size ten by 44+3·10>4·18. A nine-point solid would trigger 9c49ea31a1be2b985644e2912ab9472818efc830, since H is clean and K has size 18, forcing a width at least 47. Consequently G has the eight-point solid bound. Both H and G themselves have Hill containment by add49445486c2b428dcb3683525174fd72d747e7 (component hill44 SHA-256 2a98dbca86afaec383cf0ffdfbb861cef8a3e693335a347c9d491b23c3ee2490). The two remaining banks require 118−18−28−26=46 points in total.

**Eight W.** Z is a line containing actual points a,b and two exterior points. Every true 18-cut avoids both exterior points. Choose one actual a. Every 19-cut in H contains a, so H∩X with a removed is a 45-subset with four-space bound 18. The complete marked-left transport of ec5effe6 applies to this subset **and a** inside the same Hill parent of H. It selects a genuine 18-cut avoiding a. This cut automatically avoids z by the 72-direction check above, so the width-44 conclusion applies. The four-left certificate of that result bounds the remaining joint size by 42. Here a is only the actual point used to relax a conflict graph; it is **not** the Gram point z. The original total requirement is still 46. We use the finite local certificate, not the theorem assuming a negative Gram on an actual point.

**Ten or twelve W.** No a is removed at all. The seven rows have one possible z each. The supplied groups.json from 5b5421cf4e198aa8faf39171ecad2d2df6d49f89 is used merely to propose maps; no lift hypothesis or earlier conclusion is inherited. The script starts with an actual section in each group and uses the verified generators of the Hill parent to carry a cut avoiding z into normal 000001 with the pair of holes (2,k) in the standard Hill ordering. For all seven rows the resulting six-by-six matrices are stored in left.json. They are checked for full rank and for mapping the **entire** 46-point set and the actual marked exterior z to the indicated targets. The pullback of the selected last-coordinate normal is tested directly on each input. The representatives are:

| W count | k | Ten-deletion mask of H in the 56 | z in this chart |
|---:|---:|---:|---|
|10|3|10133099250319884|120002|
|12|6|103200852052|102021|

These are genuine projectivities on H, extendible by completing a basis. The marked z has nonzero final coordinate in both targets but is not one of the 28 cap points outside K in H.

## Joint checks for the last two rows of the search

Both targets have the same full Hill parent and actual K as the corresponding k in ec5effe6. Hence by its complete relative identification (using the chart maps of 2db5593d4e13f0815ca68272076e45c6ec20d687), the right bank of 26 can be taken in the very same signed and translated 36-list after choosing the right transverse generator. This change does not move H. The full right lists depend on k, not on the choice of the left bank: the actual 18-set extends uniquely to the common 20 directions under the solid condition, and all right masks with four-space maximum 18 were kept. The original bank logs for k=3,6 are included with unaltered hashes; no 12-flag list is needed here.

Use all 28 points of the left bank P and all 26 of each right bank B. In the two remaining rays the pools lie in the complements of P+B and P−B. Forbid pairs within a ray whose difference has direction among the **actual 18**, and across the two rays c,d forbid −c−d∈P and d−c∈B. These are secants with fixed points, so a partition into such cliques bounds the selected total.

| k | Full right list | Maximum parts | Pairs within all cliques checked |
|---:|---:|---:|---:|
|3|772|40|20,498|
|6|1,170|40|30,559|

Both bounds are below 46. cert3.json and cert6.json give [right deletion mask, pool sizes C and D, lists of clique indices] using the lexicographic first pool followed by the second. The independent direct.py tests all 1,942 records by building the pools from actual seven-coordinate secants and checking a fixed collinear point for every clique pair.

## Reproduction

Python 3.10+ with assertions:

    sha256sum -c SHA256SUMS
    python3 -B -S frames.py > geom && cmp geom frames.log
    python3 -B -S join.py > pairs && cmp pairs join.log
    python3 -B -S direct.py > pts && cmp pts direct.log
    sha256sum -c SHA256SUMS

The old rank census, gluing, marked-44 result and right-bank enumeration are cited dependencies, not repeated here. The stored low.log, two bank logs, groups.json and imports from ec5effe6 are unchanged.
