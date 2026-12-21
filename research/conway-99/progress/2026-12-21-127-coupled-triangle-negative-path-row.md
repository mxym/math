# A coupled triangle / negative-path census at raw 127

Zhang, Yongxian

Assume genuine018 is absent. Count physical graph-wide flags in raw charge-one norm-27 fields: \(T_{--+}\) denotes triangles with two negative singles and one positive single, \(T_0\) triangles with two positive singles and one zero; \(P_3^+,P_3^-\) denote the all-positive and all-negative induced path flags. Let \(U_{226}\) be the **graph-wide** count of genuine 226 fields, and \(Z_t\) its t-negative-hat subpopulations. Then
\[
 \boxed{T_{--+}-P_3^- \ \ge\ Z_1+2\sum_{u\ {\rm true226}}m(u)
          =P_3^+ + T_0 -2Z_2,}
\]
where \(m(u)\) is the same number of internal negative edges in each exclusive wing for that field. Equivalently,
\[
 T_{--+}-P_3^- -T_0-2P_3^++2U_{226}\ \ge\ Z_1.
\]
Thus this last purely raw/native-row combination has graph-wide lower bound 597 on the final rank-38 six-type face with the separately proved \(Z_1\ge597\). This is a necessary new census row, not a claim that the face has become infeasible.

## Physical proof

In a genuine 127 \(f\), a negative edge contributes exactly one \(T_{--+}\) precisely if its unique triangle cap is positive. Its negative graph consists of isolated stars and paths of order at most four by the [general theorem](2026-12-21-127-all-negative-paths-stars.md).

* In a three-vertex negative path, the middle sees four positives, and its two negative neighbors each see at least three. If both incident edges lacked positive caps, the two outer vertices would each see at least three of the four positives missed by the middle, hence share at least two positive neighbors, in addition to the middle. This is impossible.
* For a four-vertex negative path \(a-b-c-d\), both outer edges have positive caps. If \(ab\) lacked one, the three positive neighbors of a would lie outside b's four positive neighbors. Since c's four positive neighbors share at most one with b, their intersection with those three neighbors of a is at least two. Then a,c have two positive common neighbors and the common negative b, impossible. The opposite outer edge is symmetric.
* In an isolated negative star all three edge caps are positive. Its existing nonpositive fold \(w=-f-D_W-\mathbf1\) disallows an outside f-zero with two star contacts, and no outside negative touches the whole component. Its edge caps cannot be other star vertices since there is no negative triangle.

A three-path component uses one negative induced path, a four-path uses two, and the star uses three. Other components use none. Thus every genuine f has \(T_{--+}(f)\ge P_3^-(f)\).

For the positive-P3 subtype, there is a strict extra flag. Its \(B_z\) link edge always has positive cap z. If it is isolated, it contributes a triangle with no path. Otherwise its whole negative component is a three-path with **both** caps positive by the [343/450 injection proof](2026-12-21-226-single-hat-sharp-343-450-inventory.md): the second cap must have been positive for the shorter genuine 450 output to remain unit. Hence every such f has \(T_{--+}(f)\ge P_3^-(f)+1\). Under no018 a nonunit raw 127 is a 226 with one positive station removed. As recorded in the [negative flags proof](2026-12-21-127-native-negative-flags-single-hat.md), its negative singles form a matching, and its \(T_{--+}\) flags are exactly the surviving \(m(u)\) internal opposite-wing edges. Each u has two pivots. Summing gives the first inequality. Finally \(P_3^+=2Z_0+Z_1\), \(T_0=2Z_2+2Z_{1,1}+2Z_{2,1}\), and \(U_{226}=Z_0+Z_1+Z_2\); these yield both rearrangements.

## 138-coordinate rank-38 reading

Use the canonical physical atom index of the [station atlas](2026-12-21-rank38-five-support-54/README.md). The raw 127 shell has nonzero residual norm (its discriminant is \(9\cdot27-11\equiv1\pmod7\)), so all the following are W atoms with graph-wide multiplicity factor 344 and no original zero-class subtraction. For a triangle of three vertices there are 231 physical triangles and three distinguished sign placements, giving factor \(693\cdot344=238392\). For an induced three-path there are \(99(\binom{14}{2}-7)=8316\) physical paths with center specified, and identical endpoint signs introduce no additional factor; the factor is \(8316\cdot344=2860704\).

| Count | Physical raw 127 marks | Canonical W orbit tuple | Graph-wide coefficient |
|---|---|---|---|
| \(T_{--+}\) | triangle \((-1,-1,+1)\) | \((-6,76,0,2,2)\) | \(238392\,\mathrm{atom3726}\) |
| \(T_0\) | triangle \((+1,+1,0)\) | \((-7,81,1,1,2)\) | \(238392\,\mathrm{atom3643}\) |
| \(P_3^-\) | induced path \((-1,-1,-1)\), center slot 1 | \((-5,61,2,1,2)\) | \(2860704\,\mathrm{atom3101}\) |
| \(P_3^+\) | induced path \((+1,+1,+1)\), center slot 1 | \((-7,81,2,1,2)\) | \(2860704\,\mathrm{atom2633}\) |

In this expression only, return the stable 138 chart's \(u(2,26)\) native unit coordinate to its graph-wide normalization by multiplying it by 344. This is not an original-isotropic 226 row and not a claim that every extension has the same population. The new inequality can therefore be added as written without auxiliary hat variables when a lower bound on \(Z_1\) has already been certified.


An independent read of the raw atlas index confirmed all four W rows and their printed T2/T3 labels.
