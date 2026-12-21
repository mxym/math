# Short negative 127 flags for the single-hat 226 stock

Zhang, Yongxian

Work graph-wide under absence of genuine 018. No rank or negative-triangle condition is assumed. Count physical raw 127 fields and the following marked configurations, counting a path once with its two ends unordered and any triangle once:
* \(P_3^+\): induced paths of three positive singles;
* \(P_3^-\): induced paths of three negative singles;
* \(T_{--+}\): triangles on two negative singles and one positive single;
* \(T_0\): triangles on two positive singles and one zero.

For true226 use \(Z_t\) for the t-negative-hat populations on the nonadjacent positive pair, and \(Z_{t,1}\) for the subpopulations with one internal negative edge in each exclusive wing (the usual \(m=1\)). Then
\[
 T_{--+}\ \ge\ Z_1+2Z_0+2Z_{1,1}+2Z_{2,1}
      \ =\ P_3^++T_0-2Z_2 .
\]
This is a necessary three-station inventory row, not a numerical upper bound or a full-face contradiction.

**Pure versus nonunit negative flags.** Under no018 every nonunit raw 127 is uniquely \(f=u-d_q\), with u a true \(226\) and q one of its two positives; the only nonsingle in \(f\) is the negative double q. See the [raw 127 mass classification](2026-12-21-226-single-hat-127-paths.md). All u-negative neighbors of q become zero in f; u-zero neighbors of q become positive; no outside position changes. Thus the negative single graph of f is the induced graph of surviving u negatives. The u-negative graph consists of isolated far negatives, isolated matching edges on exclusive negatives, and paths of order three centered at the negative common hats. Every common hat is adjacent to q and so is removed; hence the negative single graph of the nonunit 127 is a matching. In particular \(P_3^-\) is the entire **true** 127 census of negative three-path flags.

More precisely, a surviving negative single edge has both endpoints outside \(N(q)\). It cannot contain a hat, far isolated negative, or q-exclusive negative. Its endpoints are therefore p-exclusive u-negatives, where p is the other positive. These retain precisely the \(m\) internal exclusive-wing edges, and the unique cap of each is p, still positive in f. Thus each nonunit pivot contributes exactly \(m\) to \(T_{--+}\). As the two pivots have the same \(m\), all nonunits contribute \(2\sum_u m=2Z_0+2Z_{1,1}+2Z_{2,1}\). Independently, every genuine 127 carrying a positive three-path has the unique \(B_z\) negative link edge with positive cap z; hence the true 127 contribution is at least \(Z_1\). The displayed rearrangement uses \(P_3^+=2Z_0+Z_1\) and \(T_0=2Z_2+2Z_{1,1}+2Z_{2,1}\), the latter by a marked edge reflection. At a raw 127 positive edge \(xy\), the involution \(g\mapsto d_x+d_y-g\) keeps both positives and exchanges a zero triangle cap with a negative-double cap; its charge and norm remain \(1,27\). Therefore \(T_0=T_{-2}\) in the notation of the [127 wedge count](2026-12-21-226-141-127-wedge-price.md). At a nonunit pivot the latter counts the \(t+m-1\) original zero-zero link pairs, with two choices of the pivot in each 226. This gives \(T_0=2Z_2+2Z_{1,1}+2Z_{2,1}\). The latter identities keep their raw flag meanings; they do not confuse stations per eligible extension with graph-wide incidence.

**Raw affine equivalents of the two higher flags.** A raw charge-four norm-50 field with an induced \((+1,0,+1)\) path is transformed into a raw 127 with all three marks \(-1\) by subtracting its three station marks. The path has norm 53 and its station product with the old field is \(15+8+15=38\), giving \(50+53-76=27\) and charge one. The centers/ends have station values 1 and 2 as required. Adding the marks is the inverse, since the station products of the three \(-1\)'s in a charge-one field are each \(-5\). The graph-wide marked flag on the 450 side therefore equals \(P_3^-\); it can mix different 450 unit/double profiles and their flags must not be called the sharper genuine inventory.

A raw charge-three norm-43 with a triangle on a positive edge and negative cap similarly subtracts the two edge stations to a raw 127 triangle \((-1,-1,+1)\). The station cost is 36 and the two station products are 13, giving \(43+36-52=27\); the cap receives \(+2\). The inverse adds the stations at its two negative singles. This exactly equals \(T_{--+}\), again not just the special genuine 343 type.

For comparison, raw neutral032 marked at an induced \((+2,-2,+2)\) path is exactly the \(P_3^+\) flag: add the middle station, getting cost \(32+23-28=27\), and invert by subtracting that middle station. This is a relabeling of the same physical flag, not an independent numerical bound. No mixed-double condition beyond the three marked signs is imposed on the raw correspondence.
