# All double-Hoffman hits: the unsigned parity support fixes the 337

Zhang, Yongxian

This applies to the full four-family problem, not to a missing-color face. At any rank, take a true 337 b with its nonadjacent positives p,q, selected anchors u,v from 016, 018, or 026, and both actual mixed fields equal to the negatives of 22-coclique indicators:
```
 b+u=d_p-1_C,   b+v=d_q-1_D.
```
Set e=u+v with its actual sign. Only the unordered physical pair {p,q} is part of the proposed inverse; the two cocliques need not be ordered. The two cocliques are distinct: p∈C\D and q∈D\C, and u(q)=v(p)=−1; these endpoint facts are proved at 8ae8e07. Apart from opposite overlaps at p,q, every common signed support site is a same-sign overlap. Their number is k=m+n+r−27, where |u|²=2m, |v|²=2n, r=|C∩D|. The previous short-Hoffman hit prices are not added to the new price.

**Unsigned-Hoffman support lemma.** For any two distinct 22-cocliques C,D of the ordinary graph, T=C△D alone determines their *intersection* J. Indeed, suppose another pair yields the same T and intersection J'. One has |J|=|J'|=22−|T|/2. The set J' is independent and has no neighbors in T, since every member of T belongs to one of its two cocliques. Put L=C\D,R=D\C. Both L∪J' and R∪J' are actual independent 22-sets. Their nonzero oriented indicator difference equals 1_L−1_R, the same as for C,D. The unconditional pair-Sidon theorem for 22-cocliques (research/conway-99/unpublished-neighbor-sieve/shared-norm-18/global-coclique-sidon.md) forces J'=J. This does not assert that the orientation or the individual shores are unique: they are not needed.

Now H=d_p+d_q−e equals 2b+1_C+1_D. Consequently the odd-coordinate support of H is precisely T, and
```
                 b=(H-1_T-2·1_J)/2 .
```
Thus for each fixed *oriented* e and each *unordered* physical pair of roots there is at most one source b, for every coclique intersection and every combination of the three neutral families (including 026/026). No uniqueness of the u+v decomposition is required. If the signed labels instead of b itself are counted, choose one neutral anchor per slot once and for all; otherwise the uniqueness statement does not count a multiplicity of alternative labels on the same b.

**A per-root filter, including 026.** At p, the u-negative neighbors are exactly its four b-zero neighbors, and u has no positive neighbor there. Set a_p equal to the number of v-negative neighbors of p. If such an x were b-negative, then v(x)=d_q(x)+1−1_D(x) could not be −1: outside N(q) this is nonnegative, while inside N(q) one has x outside D because q belongs to D. Thus all these sites are b-zero and hence u-negative, making them negative doubles of e. They can be neighbors of q OR belong to D; it is not necessary that they be neighbors of q. Since v(p)=−1, it has 4+a_p v-positive neighbors. These cannot meet the four u-negative sites since p,q are the only opposite overlaps. Accordingly each root has e-value zero and the profile at p is
```
 +1: 4+a_p,     −1: 4−a_p,      −2: a_p,      +2: 0.
```
At q exactly the same statement holds with its own a_q, the number of u-negative neighbors of q. Each parameter is at most four; they are not asserted equal. Common b-zero neighbors belong to both negative-double lists but need not exhaust either. If v is 016 or 018 then a_p=0 by v's independent negative shore; if u is small then a_q=0. If e is a signed unit both are zero regardless of families. Filter the candidate physical root pairs by their two valid profiles, without enforcing equality of the parameters.

**Unit outputs k=0.** Here e is a true unit 2s field, s=m+n−2, and both roots are at height exactly four. For any such actual e let h4(e) count its height-four zero sites. Let E be its number of internal edges per shore and W the sum of its two within-shore wedge counts. At its zeros the exact identity
```
 Σ_x (h(x)-1)(h(x)-2)/2 =s^2−19s+99−5E−W
```
follows by counting same-shore pairs (zero-site sum of binom(h,2) is s(s−7)−9E−W), zero-site heights (sum 10s−4E) and zero-site cardinality (99−2s). Hence 3 h4(e)≤s²−19s+99−5E−W. The price is the **number of actual unordered nonadjacent pairs of height-four zero sites**, at most binom(h4(e),2), not a multiplicity of ordered hits or of neutral decompositions. For mixed 016/018 r=10, s=15, h4≤13; for 018/018 r=9, s=16, h4≤17. The older 016/016 r=11 price is stronger: e itself determines the roots by the unique 016 decomposition (91bb072). For 016/026, 018/026, 026/026, k=0 occurs respectively at r=6,5,1: the unsigned-support inverse also covers these previously unpriced small-r classes.

**Caution.** Pair uniqueness is not shell absence. A final global contradiction still requires a bound on actual admissible e and their physical root pairs, plus the other (non-Hoffman or singly anchored) cases.