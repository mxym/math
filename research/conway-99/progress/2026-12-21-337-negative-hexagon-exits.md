# A negative six-cycle must send two exits toward a missed 337 root

Zhang, Yongxian

Let b be a true 337 field on a hypothetical SRG(99,14,1,2), with positive roots p,q. Let T be an induced chordless cycle of six negative sites. If q misses T, there are **at least two edges from T to old negative neighbors of q outside T**, and their endpoints in T are distinct. In particular at least two sites of T see p. This conclusion needs no further type absence, no assumption on the rest of the negative cycles, and no rank condition. All site changes also work in a fixed maximal extension.

## A neutral norm-40 double bound

Write d_x=(3I−A)e_x and D_T=Σ_{x∈T}d_x. For a field f of charge a, <f,d_x>=7 f_x+2a, ||d_x||²=23, and ||D_S||²=21|S|+2|S|²−14e(S). Every neutral norm-40 field f has the following properties.

* A site x with f_x≤−4 would give f+d_x charge one and squared norm at most 40+23−56=7, below its absolute signed-sum floor 11.
* If f_x=−3, then f+d_x has charge one and norm 21, and is a true unit121. Every other coordinate is unchanged or smaller under the shift, so f can contain no other site of value ≤−2.
* If there are three sites of value −2, choose their triple S. Then f+D_S has charge three and norm 37−14e(S). Its absolute signed-sum floor 33 forces e(S)=0. At norm 37 it must be a true 337 by the [short-shell classification](../unpublished-neighbor-sieve/short-shell-moments.md), but all three sites of S become positive. This is impossible.

The same statements hold for positive magnitudes by reversal of sign. In particular for any four sites outside an induced negative six-cycle, whenever their coordinates are 1−h_i with h_i their cycle contact counts (as happens at old zero sites in the shift below), one has Σ h_i≤10: there is either at most one h_i=4 and all others at most two, or at most two h_i=3 and the others at most two.

## The exit count

Set f=b+1+D_T. Its charge is zero and its squared norm is 70−3·6+2·6²−14·6=40. Its value is +1 on T and is 1−h_T on old zero vertices outside T. The four old zero neighbors of q are outside T and collectively provide at most ten contacts to T by the preceding bound.

Since q misses every x∈T, each pair q,x has exactly two common neighbors. Every such common neighbor lies outside T. It is either one of the four old zero neighbors of q or an old negative neighbor of q, because p and q are nonadjacent. Thus the total number of edges in question is precisely twelve minus the contacts from q's four zero neighbors, and is at least two. A site x∈T has negative degree 2+d_{\{p,q\}}(x)≤3 since it misses q, and already uses two negative edges on T. Hence two counted edges cannot leave the same site x, regardless of the negative girth. Both such sites must see p.

Under the additional hypothesis that the negative shore has girth at least six, the exterior endpoints are distinct as well: a negative exterior endpoint adjacent to two cycle vertices would make a shorter cycle using a shortest arc of T, which has length at most three. If T has exactly two p-neighbors, its total negative exit stock is two, both exits are accounted for, and they both end in the negative neighborhood of q. If unit121 is absent (globally or within the chosen extension), the four q-near zero contact counts in this equality case are exactly (3,3,2,2), since a count four would produce the unit121 in the first part. Without that absence one may also have (4,2,2,2). Neither equality profile is asserted to occur.
