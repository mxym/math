# An edgeless binary eight-word costs at least sixteen native 123s

Zhang, Yongxian

Let eight distinct original-native Hoffman 22-cocliques of a rank-38 Conway graph have zero binary indicator sum, with **every pair meeting in eight stations**. Write n_j for the number of physical stations contained in exactly j of these named sets. Then n₄≥16. Moreover these n₄ sites inject into the genuine original-native charge-one cost-23 fields, with their pair products equal to the station-field products (2 for a distinct nonedge and −5 for an edge). Consequently **the edgeless singleton-graph shape of a native eight-word is absent on the entire kw support**, whose whole native 123 population is at most fourteen. The other three eight-word shapes are not excluded by this statement. In the numerical consequence, kw means precisely genuine 018,024,026,230.

**Population and two-mark cap.** These are actual cocliques, not signed finite residues. The binary relation gives even station multiplicities. Each named set has 22 sites and each pair shares 8. Put a=n₆, h=n₈, b=n₄. Total and pair counts give b+3a+6h=34. For each label i the number in that set and its seven pair-overlap counts give n₄,ᵢ+2n₆,ᵢ+3h=17. Triples of native sets meeting in eight have at most four common stations, by the [eight-word source and its triple-intersection reference](https://github.com/mxym/math/commit/fe65e8a63abf11157345f9ca0fe4b5a711d2c2de). Hence 4b+20a+56h≤224, or a+4h≤11.

For any specified mark consisting of two labels, its population is at most four. Indeed the scaled centered Gram of the eight cocliques is H=18I+4J; a station mark of weight k has row y with entries 9·mark−2. Projection energy is (32+45k)/18−4(9k−16)²/900, i.e. 169/25 at k=2. If m stations have that mark, their sum projects with squared norm m²(169/25). The actual scaled station Gram has diagonal 28 and off-diagonal 1−9A≤1; hence m²(169/25)≤27m+m², giving m≤4. No assumption about the full native dimension was used.

**A missing pair of labels.** A six-site omits exactly two labels i,j. None of its neighbors can hit the six labels it contains, since they are cocliques. Each omitted coclique contains exactly four of its neighbors (Hoffman equality), and a neighbor's mark has even size. Thus these are the very same four neighbors, all of mark exactly {i,j}. By the preceding cap there are exactly four such stations. A second six-site with the same missing pair would share all four neighbors, exceeding the global maximum common-neighbor count two; hence a given missing pair occurs at most once.

If a>0 take a missing pair ij that occurs. Let d_i count six-sites whose missing pair contains i, and let B_i be the subset of four-sites that lie in label i. The one-label equation gives |B_i|=17−2a+2d_i−3h. The eight points common to i,j comprise the four two-sites, |B_i∩B_j| four-sites, a−d_i−d_j+1 six-sites, and h eight-sites. Subtracting gives d_i+d_j−|B_i∩B_j|=a+h−3. Therefore
~~~
 b ≥ |B_i Δ B_j| = 28−2a−4h.
~~~
Combining with b=34−3a−6h gives a+2h≤6 and b≥16. If a=0 then 4h≤11 so b≥22.

**Why every four-site costs a different genuine field.** At such a site x let M be its four labels. Define X=½(Σ_{i in M} C_i−Σ_{i outside M} C_i), using ordinary 0/1 indicators. This is an integer neutral field by binary parity, and native since twice it is native and 2 is invertible modulo seven. Its squared norm is 28 by the indicator Gram 14I+8J, and X(x)=2. For d_x=(3I−A)e_x the charge is −1, the norm squared is 23, and d_x·X=14. Thus Y=X−d_x has charge +1, norm squared 23, and Y(x)=−1. By the [original-native norm-23 classification](../2026-12-20-rank38-vsquare-shortfield/README.md) it is genuine: a positive-mass literal −dᵤ has only values −3,0,1.

Let U be the real span of the seven contrasts C_i−C_j. We have X∈U and X·(C_i−C_j)=14(1_{i in M}−1_{j in M})=2d_x·(C_i−C_j). Hence Y=(2P_U−I)d_x, where P_U is ordinary orthogonal projection. The same orthogonal transformation applies at **all** four-sites, even those with identical membership marks. It preserves their full Gram matrix, and so gives distinct genuine fields. The [kw seventeen-layer exclusion](https://github.com/mxym/math/commit/351f0967d4c2aef4923a3f5ae00f5d3bf5446686) and its cited original prices give S≤14 throughout kw, less than n₄. On another palette this is an explicit actual inventory condition, not a blanket eight-word exclusion.

Run `python3 -IBu verify.py`. Only the Python standard library is needed. The checker recomputes the projection cap, the entire 70×70 four-mark Gram identity, and the possible integral aggregate counts after the proved missing-pair condition. A surviving aggregate row does not assert a graph.

