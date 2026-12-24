# A single raw 020 deficiency with arbitrary 024: B ≥ 11,839; a global disjoint 020 price

Zhang, Yongxian

At native rank 38 of SRG(99,14,1,2), assume the raw neutral G016,G020,G026 vanish, **with arbitrary G024**. Then the actual 337 count B satisfies B ≥ 843941271446/71287623 > 11838 and hence **B ≥ 11839**. There is no hypothesis about 018, H, G123, G444 or automorphisms. Combined with the alternative allowing arbitrary 020 ([1ab45b03](https://github.com/mxym/math/commit/1ab45b035e91a086dea7af6c6bd957ea045b463c)), the full B=G016=G026=0 branch forces both true raw 020 **and** true raw 024, not just at least one.

**One 024 axis has at most nine eligible 018 line pairs.** Choose one orientation d of a real raw neutral cost-24 difference. An unordered pair of actual 018 lines of absolute product 6 gives a unique unordered split d=x+y into two genuine oriented 018s, once its unoriented difference axis is fixed. Write z=x−d/2=(x−y)/2 as an unoriented real line, z²=12, z⊥d. For a different split d=u+v, the products x·u and x·v sum to 12, and each has absolute value at most 10 and is not of absolute value 5,8,10 by the three raw absences. Neither summand is ±x. Thus the only possible splits are 3+9 and 6+6. Consequently the centered vector lines have pairwise products 0 or ±3. The analysis here counts pairs of actual fields, not merely formal residue vectors.

Modulo seven the centered lines remain nonzero, have square five and are perpendicular to the nonisotropic cost-24 d (square three). The original square-determinant six-space has perpendicular five-space of nonsquare determinant. Scale its bilinear form by 1/5, obtaining a square five-space, hence the standard diagonal dot product. Its selected lines now have norm one and mutual products 0 or ±2, with +2 exactly real centered +3 and −2 exactly real −3. No two projective residue lines coincide since their cross product is not ±1. No triangle with three nonzero product signs can have positive sign product: flipping signs would make all three real products +3, so the corresponding actual summands d/2+z would be three different genuine 018s of pairwise product 9. This contradicts the [unconditional no-A3 theorem](https://github.com/mxym/math/commit/425a2f87682fcbc846af7e9514f94cea7c994593). All sign choices of z are available by interchanging a split.

The companion `axis24.py` enumerates the allowed five-space lines exactly. Briefly, let α be the size of a maximum all-orthogonal subset. Its orthonormal basis may be sent to the first α coordinate axes by Witt's theorem; its orthogonal complement has square determinant. If α=1, all pairs have nonzero product. Switch signs to make products to the first −2; the negative triangle condition forces every other product −2. The Gram 3I−2J has rank at least n−1, so n≤6. Otherwise 2≤α≤5. Enumerate all F7 norm-one lines (one sign by the first nonzero entry), with first α coordinates 0,±2, not all zero. Compatibility tests pair products and the signs on every triangle including a basis site. For extra lines with no edges among them there must be at least that many touched basis axes, or the maximum orthogonal family could be enlarged. The recursion then tests the triangle sign condition with previous extra lines as well. The table lists (α, admissible individual extra candidates, maximum total):
```
5  20   9
4  20   8
3  62   7
2  182  8
```
Thus there are at most nine unordered pairs for each *unoriented* true raw 024; the table is a necessity result, not an assertion that nine can be realized.

**Ramification of a bad pair.** In the [four-sector proof](https://github.com/mxym/math/commit/fd33df8d7eaaf23e442cc1645ef252b7f9384f5a), use the same notation H, a, k_i, S_i, e_H. The four-sector diagonal calculation is unchanged. Between the two Hadamard blocks the signed ordinary cross-product may now be +1 or −6, each exceptional −6 reducing the cross sum by exactly seven. Denote their number at H by b_H. The 028 reverse estimate still holds: the competing 4+10, 5+9 and 6+8 complementary splits are all forbidden, the last by G020. The same squared norms give
[
 e_H+(1/\sqrt2)b_H \ge [(3+\sqrt2)a^2/4 -21a]/14.
]
Each actual exceptional angle-six line pair has distinct nonorthogonal residues with squares four and product ±1, so their native two-space has determinant 16−1=1 (mod 7), anisotropic. For both lines to be eligible at H this plane must be perpendicular to H. Its orthogonal complement is a nonsingular square four-space, now split, with precisely 2(7+1)=16 maximal singular planes. For example there are (7+1)^2 projective singular points in the hyperbolic quadric, each on two lines, and eight points on each line. Thus no pair is charged at more than sixteen actual H, not 400. The total supply is at most mean(b_H) ≤ 16·9G024/(2·17200)=9G024/2150. The factor two divides out the two orientations of d.

Let K=(3G028+297C028)/4300, the previous upper bound on mean(e_H). Let A=437/396<(3+sqrt(2))/4, and 99/140>1/sqrt(2). The two global physical prices used by the certificate (t=76 and 78) are
[
 K+\frac{99}{140}\frac{9G024}{2150}
      -\frac{(2At-21)G018/86-At^2}{14}\ge0 .
]
This uses a²≥2ta−t² and mean(a)=G018/86; no per-plane lower bound on a is needed. The original two hash-checked inputs, and 39 positive and 53 equality prices on the full 138 coordinates, give exactly B ≥ 843941271446/71287623. Reproduce with `python -I axis24.py` and `python -I verify.py /path/to/original/data-directory`; the latter uses precisely the pinned `atlas.json.gz` and `unres.json.gz` from the previous proof. They require only Python's standard library.

**No-global-absence formulation.** In the graph on actual 018 lines, delete any vertex cover of the edges with absolute ordinary product 5,8,10, of size D. All remaining pairs have the restrictions used in the argument (including the axis24 proof when both endpoints are retained). The two t-specific prices weaken by (2At−21)D/(14·43). Writing the raw equalities G016 and G026 with their actual signs gives on the *whole* rank-38 domain
[
 B+(15172632/720077)D+(4651167/720077)G016+
 (754867/1440154)G026\ge843941271446/71287623 .
]
In particular on B=G016=G026=0 the only possible such edges have absolute product 8, so D ≥562. Every maximal matching yields a cover of twice its size: there are therefore **at least 281 pairwise vertex-disjoint pairs of 018 lines** producing raw 020. The other theorem independently forces 303 disjoint pairs producing 024; these two matchings need not be disjoint *from one another*, nor do all the pairs in a matching give different raw difference axes. No full graph or full rank exclusion follows.
