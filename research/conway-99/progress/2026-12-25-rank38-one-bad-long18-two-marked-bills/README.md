# One bad source in a long eighteen: only two real angular bills and 168 Fano positions

Zhang, Yongxian

These necessary conditions apply in **all four rank-38 entries**, without any forbidden color. Fix a long eighteen T of genuine 337s with the same positive nonedge P and exactly one bad source b. Write H={h,k} for the common neighbors of P; h is negative in b and k is the missing (zero) hat. The [full-color 18-source theorem](https://github.com/mxym/math/commit/4d5548d86879125c336c6c4e3d4cf07bf07bc21f) supplies the neutral field X=ΣT−8D_P−D_H+4·1, zero on P and k, negative on h, with D_i=(3I−A)e_i. The two possibilities now require:

|W|X|real marked 026 G|location of b in the native frame|
|---|---|---|---|
|36|true signed 018|X·G=−6|one of the six same-oriented triple groups|
|38|oriented Fano|X·G=−4, **not −6**|the **unique double group**, not any triple or the four-group|

At 38 the missing hat k and the two roots P all belong to the Fano's 70 one-neighbor-per-shore sites Y. Each **oriented** Fano allows precisely 168 square positions satisfying this test (a necessary placement, not necessarily a source). At 36 at most 378 square positions per oriented 018 pass the zero-root/negative-hat test. For fixed P and X, every one of the 153 two-deletion shadows of each T is private within that class.

### Why the fee is to actual marked 026

The [true transport](https://github.com/mxym/math/commit/90192cc1292fc874d2fc74e13051d9da7da40d02) is G=b−D_P−D_k. It is not an unrelated raw shell point: P and k form the marked P3 component on its negative shore, recovering P,k and b. For a neutral X one has X·D_i=7X_i, so X·G=X·b. Across different native lines all long exchanges in either frame have radius 19; on the same oriented line of multiplicity n they have radius 21. The physical formula for a member c is X·c=5−2(n−1)−7[c bad]. At W=36, n=3. At 38 the original four-group prohibition leaves n=2 or 3 for b. We next eliminate the latter using the ordinary Fano geometry, not residue signs.

### The actual Fano-root calculation

Write S+,S− for the seven-site signed shores, Z for the fifteen blind sites and Y for the other seventy. On the Fano each signed site sees four of the opposite shore and ten Y, each Y sees one of each sign and three Z, and each Z sees only Y. Both S+∪Z and S−∪Z are real Hoffman 22-cocliques; see the [unrestricted Fano root census](https://github.com/mxym/math/commit/a00dc81a96d0fcedc78604fb3ce306c58bd49415). The roots are zero in X and adjacent to h∈S−, hence are in Y. For any c in T let (u,v,w,y) be its number of negative sites in (S+,S−,Z,Y). In particular v≥1 as h is negative for every c. Summing Ac=−4c−6·1 on S+ yields 4u−42=−4v+2−y. Thus
~~~
      y=44−4(u+v),        w=3(u+v)−9,       X·c=v−u .
~~~
Also u+w≤19 and v+w≤19: if a 22-coclique C contained 20 negative sites, then c+1_C would have charge one and squared norm ≤37+22−2·20=19, below the charge-one minimum 21 (both roots lie in Y, off C). If c=b in a triple group, then u=v+6 forces (u,v,w,y)=(7,1,15,12), putting all 22 points of S+∪Z among its negatives. This is impossible. For b in the double group, u=v+4 leaves precisely (5,1,9,20); the next solution uses 21 negatives in that coclique, and any larger v needs more than 15 blind sites. In particular h is its **only** negative on S−.

For the other seventeen c the three possible products are 3 (one source), 1 (twelve), −1 (four). Each has u+v odd, so w lies in {0,6,12}. The actual sum of all w is fixed from ΣT=X+8D_P+D_H−4·1 on the 15 blind stations. P contributes six blind-neighbor incidences, h none. If k is blind D_H has blind sum +3, giving precisely 60+8·6−3=105 negative incidences. But each good c then contains k negatively, so each has w≥6, and b itself has nine: the minimum would be 111. Therefore k lies in Y, its blind sum is −3, and the actual blind incidence total is **111**. Among the seventeen good sources, the numbers using zero and twelve blind negatives consequently agree.

For fixed h∈S− (seven choices), k must be a nonadjacent Y site with both common neighbors in Y. Its unique S+ neighbor must be one of the three points t not adjacent to h. Each such t sees ten Y, exactly two of them also adjacent to h (the two common neighbors of the nonedge h,t lie in Y). This leaves 3(10−2)=24 choices. Conversely for every remaining choice the two common neighbors of h,k are both in Y (no blind neighbors at h and no shared signed neighbor), and are nonadjacent by λ=1. They recover P. Each pair P so counted has exactly one common negative signed site h; hence the 7·24 square positions are distinct.

### Counting the two real fee classes rather than the ambient shells

For an oriented signed 018 field without assuming Fano geometry, any negative station h with d negative neighbors has 4+d positive neighbors and 10−2d zero neighbors. The induced graph on N(h) is a perfect matching by λ=1. At least max(0,3−2d) matched pairs have both ends zero; subtract them when counting the possible **nonadjacent** zero pair P. Thus there are at most 42 possibilities at each of nine h, giving ≤378 per oriented 018. No shape or number of such 018s is presupposed.

For central packing, if two T at fixed (P,X) share 16 sources then their two omitted fields have equal ordinary sum. These 16 fix at least five of the six orthogonal native lines, and the sixth is determined as their orthogonal complement. The ordinary sum fixes the missing unordered *signed* native labels since a nonzero sum of two signed independent-basis labels specifies them. A distinct physical pair with the same sum would split the original 19 or 21 diagonal into two legs. If its labels differ (19), the same-label leg has radius ≥14 (native cost14 excluded) and the orthogonal-label leg radius ≥12. If identical (21), both legs are ≥14. This contradicts conservation of the diagonal on binary negative supports, as in the [all-color 17 private-shadow proof](https://github.com/mxym/math/commit/3c153be6f6eb2e99a09d80f9858573bb4c4a633c). Sharing seventeen implies equality directly. Thus, writing V16(P) for all long sixteen subsets of this fiber, 153 times the number of T at fixed P,X is at most V16(P).

As a whole-graph corollary let K be the number of different root pairs admitting any one-bad long eighteen, U18,U14 the numbers of **oriented** true 018/Fano fields, and H26 the number of real oriented 026s with a marked negative P3. Then
~~~
                     K ≤ min(H26, 378 U18 + 168 U14, D6 + D4).
~~~
Here D6 counts physical pairs (G,X) of the indicated marked 026 and signed 018 at product −6, D4 the pairs with Fano at product −4, including in each bill only pairs with the proven zero-root and hat pattern if desired. Each G recovers its root pair uniquely. The bound counts *positions*, not all seventeen- or eighteen-subsets on them, to which the separate shadow bounds apply. No numerical shortage or whole-branch contradiction is claimed.

Reproduce with `python3 -I -B verify.py` (standard library).
