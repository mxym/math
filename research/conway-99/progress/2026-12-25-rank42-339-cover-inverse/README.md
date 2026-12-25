# Genuine inverse prices for 339 co-occupancy: no double-edge intersection-four or five core

Zhang, Yongxian

Assume the same N412, (M,S)=(0,1), rank-42 det-49 selected face as the [joint 339 cover theorem](https://github.com/mxym/math/commit/85840752be65cf4ca0b5b79464e69ef840c971af). Its n335 and n344 count actual signed-022/three-333 covers of the two intersection patterns (3,3,5), (3,4,4), respectively. They are not shell names. Let J_{k,e} count **unordered actual pairs of distinct equitable 33-sets with intersection k**, whose common k-set induces a matching of exactly e edges. Other induced graphs cannot occur in these covers. This does not price the other intersection size in the same absolute-angle bucket.

Then
```
 n335 ≤ 3 J_{5,0} + 2 J_{5,1},
2n344 ≤ 9 J_{4,0} + 4 J_{4,1}.
```
Neither type admits a completion from its intersection-four or five core if the common set has two internal edges. For a common four-set with one edge, its price is at most three if the unique triangle tip of this edge sees exactly two members of the four-set. If the tip belongs to the union of the two 33-sets, its price is zero. The latter also applies to a single edge at intersection five. These are necessary upper bounds, not assertions of existence or a contradiction for N412.

## Physical fibers

Fix one pair T,U with B=T∩U of size 4 or 5. A completion is uniquely specified by its signed q: the third centered mark is −q−r_T−r_U. The entire B lies in its positive shore, the rest of its positives are in T△U, and its eleven negatives are outside T∪U. These assertions follow from three-set occupancy at **each actual vertex**. Thus no two candidate q have an opposite-sign overlap; in particular their inner product is at least |B|. The signed shores of 022 induce matchings of at most two edges and every such edge has its triangle tip in the opposite shore.

If k=5, T and U meet W in three points each. In particular q·r_T=q·r_U=−8 and all candidate q have the same signed residual direction. Distinct candidates have actual inner product eight, by the [022 spectrum and congruence](https://github.com/mxym/math/commit/e7decc2f3b99480a1afae017de665fb3720a699b). If k=4, the two mixed products are −7,−8 or −8,−7. Candidates of the same orientation again have inner product eight; opposite classes have perpendicular residue lines and inner product seven. These bounds apply equally to q meeting T,U in either order; there is no independent sign choice left.

## Short actual integer fields, not fractional packing bounds

Consider any subset of m=u+v completions, with u of the first and v of the second orientation (v=0 for k=5). Write Q for their sum, t=−1_T, t'=−1_U, and D_B=sum of the individual station fields. Then Q²=8m²+14m−2uv, Q·D_B=7km, D_B²=2k²+21k−14e. The two mixed products of Q with t,t' are −8m,−8m for k=5 or −7u−8v,−8u−7v for k=4. Both t,t' have product −k with D_B. All fields used below have the form Q+at+bt'+Σ c_i d_i, followed by folding charge using the constant field. The checker reads these exact products and the actual coordinates on B. The short charges excluded here are quoted from the face assumptions (including 121,125,127,224,335,444, and neutral 024).

* With k=5,e=0, four candidates give the charge-one field Q+t+t'−D_B of square 27, forbidden. Three candidates with e=1 give Q−D_B folded to charge four of square 34, below the floor. With e=2, a *single* candidate makes Q−t−t'−D_B of absolute charge two and square 24, forbidden.
* With k=4,e=0, the maximal orientation populations not excluded by the listed necessary short fields are (9,0), (7,1), (3,2), and their interchanges. For example (3,3) forces 125, (4,2) forces 127, (8,1) forces charge-four square 34, and (10,0) forces 444. A larger population contains one of the forbidden subsets.
* With k=4,e=2, one candidate gives the charge-one, square-21 field Q−t−t'−D_B after folding (and, if needed, choosing the positive-charge orientation). Thus the entire two-edge fiber is empty.
* With k=4,e=1, let z be the triangle tip of the common edge, outside T∪U as it must be a negative of every q. Let j=|N(z)∩B|=2,3,4. Mixed populations containing (2,1) or (1,2) would give folded Q−D_B of square 44 and absolute charge four. For a single orientation, use Q+t+t'−D_B+d_z when (j,m)=(2,4) or (3,5); it has absolute charge three, square 35. At (j,m)=(4,5), use Q+t+t'−D_B−d_i−d_l for the two edge endpoints i,l; its neutral square is 24. This proves the claimed 3/4/4 prices. The same Q−t−t'−D_B−d_z even excludes k=5,e=1,j=5 with just one candidate (absolute charge three, square 27).

Each (3,3,5) cover has exactly one distinguished intersection-five pair, and each (3,4,4) cover exactly two distinct intersection-four pairs. These multiplicities explain the two global inequalities. In particular the [earlier same-339 product](https://github.com/mxym/math/commit/85840752be65cf4ca0b5b79464e69ef840c971af) obeys 2Σ_g m_g p_g ≤12J_{5,0}+8J_{5,1}+9J_{4,0}+4J_{4,1}. A small right-hand side would limit co-occupancy, not by itself exclude all 339s.

Run `python3 -I -B verify.py`, Python standard library only.
