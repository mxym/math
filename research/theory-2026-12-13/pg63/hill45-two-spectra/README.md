# Two spectra for 45-subsets of a Hill cap with four-space bound 18

Author: Zhang, Yongxian.

## Local result

Let G be a 45-subset of a Hill 56-cap in PG(5,3), meeting each projective four-space in at most 18 points. The following table lists, in the fixed parent, **all** possibilities for the spectrum and for the Gram form B=Σ_{x∈G} xxᵀ over F₃. The choice of sign of each point is immaterial. The normal rank is the dimension of the span of the normals of the actual four-spaces meeting G in 18.

| Form | Width : multiplicity among 364 four-spaces | Normal rank | Subsets in this parent |
|---|---|---:|---:|
| 0 | 0:1, 9:55, 15:198, 18:110 | 6 | 56 |
| ttᵀ with [t]∈G | 8:33, 9:11, 11:12, 14:66, 15:66, 17:132, 18:44 | 5 | 10,080 |

In the first row G is obtained by deleting an 11-point hyperplane section of its parent and each point of G is off 66 of the 18-cuts. In the second row the 18-cuts intersect in exactly the point [t]; each of the other 44 points of G is off 27 of those cuts. In particular the rank-one exception really occurs in the local problem. The table does not give numbers of projective equivalence classes.

For transfer outside a given parent one may invoke *Local Hill containment down to 44 under the eight-point solid bound* (mxym/math add49445486c2b428dcb3683525174fd72d747e7, component hill44 SHA-256 2a98dbca86afaec383cf0ffdfbb861cef8a3e693335a347c9d491b23c3ee2490) **when every solid in the section has at most eight points**. Our enumeration does not classify arbitrary 45-caps without the containment input.

## Complete flags, not a sample of two completions

There is a true 18-cut. Otherwise the point columns give a ternary linear [45,6] code with minimum distance at least 28. They span because no four-space contains G. The Griesmer lower bound on length is 28+10+4+2+1+1=46. To see the bound, take a word of minimum weight d and puncture its support. A word independent of it, after addition of a suitable multiple, has at most floor(2d/3) nonzeros there by averaging the three choices. It therefore retains at least ceil(d/3) nonzeros. The residual code loses exactly one dimension, and iteration gives the bound.

The fixed parent consists of the normalized six-tuples in verify.py, indexed lexicographically starting at zero. The program directly obtains 308 cuts of width 20 and 56 of width 11. The 18-cut necessarily comes from a 20-cut, with two prescribed omissions in that cut and nine more in the complementary 36 positions. The 308·190=58,520 choices of (parent cut, pair of omissions) are partitioned into 13 orbits by four displayed invertible matrices checked to preserve the full parent. The generator action on cuts is recovered from equality of the entire 20-subsets. Breadth-first closure under finite permutations is sufficient; no completeness of the automorphism group is assumed.

At each representative delete.cpp lists all completed 11-bit deletion masks. Every full 20-cut must lose at least two points and this condition is sufficient. At the first deficient cut branch on the smallest additional selected bit of that cut, excluding all earlier eligible bits on that cut. Bits outside it remain available. If all demands are met, branch freely in increasing order. Pool and deficit checks discard only impossible branches. A row already satisfied remains satisfied when more points are deleted. Thus the output lists each solution exactly once. Numerical bit i refers to Hill point i. Input SHA-256, true completion line, each returned mask, Gram rank and the distinguished point when present are logged; ROW lines precede the corresponding REP receipt.

Three representative flags have two completions each, all of the first type. The remaining ten have eight completions each, all of the second type. The script checks every spectrum, matrix, point, normal rank and avoidance distribution on these 86 outputs. The four generators carry all properties to the original flags. Weighting by the actual flag orbit sizes gives 6,160 and 443,520 flagged completions; division by their respective 110 and 44 distinguished cuts gives the table.

## An application and its live exception

Suppose X is a 118-cap of PG(6,3) whose ambient Gram matrix is aaᵀ+bbᵀ for **two distinct actual cap points** [a],[b]. Let G now denote a 45-point hyperplane section as above. For instance its four-space bound follows if every ambient four-space has at most 19 points and all four-space pencils of size 19 have widths 46,43,43,43. Also assume all companion widths on the 18-cuts of G are ≤46.

For a defining normal n of the hyperplane, (n·a)²+(n·b)²=118−45=1 in F₃, hence exactly one of a,b lies in G. Call it b. Use G as infinity and the outside cap point a as affine origin, with representative (0,1). The 73 exterior points are (x,1), including that origin. Comparing the blocks of the ambient Gram matrix gives Σx=0 and

    Σ xxᵀ = bbᵀ − B.

Here b uses its first six coordinates. On every actual 18-cut normal p of G, pᵀBp=45−18=0. Thus the counts nⱼ of exterior labels with p·x=j obey

    n₁−n₂ ≡ 0,   n₁+n₂ ≡ (p·b)²,   n₀+n₁+n₂=73.

* If p·b ≠ 0 the residues are (0,2,2). The companion widths 18+nⱼ sum to 127. If none were 44 or 45, the residues and upper bound 46 would give widths at most (42,41,41), summing to just 124. Hence at least one companion of width 44 or 45 is necessary. This applies on 66 distinct cuts of the first type, and on 27 of the second when b≠t projectively. Companions on distinct cuts are distinct since a companion's intersection with the fixed hyperplane is unique.
* If b=t in the second type, there is **no** such cut. Removing the affine origin leaves 72 labels of sum zero and zero quadratic moment. Their three counts on each of the 44 cuts are all multiples of three. The corresponding widths before removing the origin have residues (1,0,0), so the previous argument does not apply. We do not exclude this case.

This application is not a general statement for other ambient forms and is not a new bound on the global maximum.

## Reproduction

Use Python 3.10+ with assertions, GNU C++17 and a processor with POPCNT.

    sha256sum -c SHA256SUMS
    python3 -B -S verify.py > replay && cmp replay verify.log
