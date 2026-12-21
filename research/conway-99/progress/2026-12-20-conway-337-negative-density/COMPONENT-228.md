# Component transfers under the absence of signed-unit 228

Zhang, Yongxian

Let b be a signed-unit 337 of a putative SRG(99,14,1,2). Suppose unit 026 is absent for the component contact bounds, so each of the two original positive sites p,q has at least two neighbors in each whole negative component S. Write r=|S|, e=e(S), and x,y for the p- and q-contact counts in S; then x+y=2(e−r). The transfers themselves use only these explicit parameters and preserve eligibility. In particular they hold either globally or within a single fixed extension with the corresponding eligible absences.

Put D=3I−A, d_p=De_p, and F=2(b+1)+D1_S. The [multiple-mark formula](DENSITY.md) gives charge r−12 and squared norm
```
280−48r+21r+2r²−14e.
```
On a negative i in S, F_i=1−η_i, where η_i is its number of neighbors in {p,q}; on an outside negative it is zero. At p,q it equals 4−x,4−y; on any old zero z it equals 2−h(z) with h(z)=|N(z)∩S|. The following [short-shell facts](../../unpublished-neighbor-sieve/short-shell-moments.md#when-the-nonzero-labels-must-all-be-signed-units) are used: every neutral cost-20 field and every charge ±2 cost-28 field is signed-unit.

* **At (r,e)=(10,13), −F is a 228.** Its charge is two, cost 28. The root entries of F impose x,y≥3 and their sum is six, hence x=y=3. The three positive vertices of −F consist of the c common p,q contacts in S and precisely 3−c old zeros of height three. All old zero heights are in {1,2,3}. Thus with no eligible 228 a ten-site component has at most twelve edges.
* **At (r,e)=(11,14), skew contacts produce a 228.** If x,y differ, their sum six and lower bounds two force (2,4) up to interchange; name p the root with x=2. Then −F has charge one, cost 29 and value −2 at p. Thus g=−F+d_p has charge two and cost 29+23+2(7(−2)+2)=28, a genuine 228. Its positive set consists of p and precisely two old zeros with height 3+[z∼p]. Consequently if 228 is absent, every eleven-site component has equal root contact counts: e≤14, and e≤13 would force x=y=2.
* **At (r,e)=(12,16), F is a signed-unit 020.** Its sign sets have ten vertices each. If two positives i,j of any signed-unit 020 are adjacent then f−d_i−d_j has charge −2, squared norm 20+36−28=28, hence is a 228 after negation; similarly for its negative side by negating f. Therefore if 228 is absent, both signs of F are independent. All far negatives in S belong to its positive sign (η=0), so the far subgraph on S is edgeless. Every old zero adjacent to a far S-vertex must have h≥2; every component triangle must have distinct exclusive p- and q-contacts with its third vertex far, as a single common contact would leave an adjacent far pair. We do not assume F is unavailable: it is a required 020 on this slice.

**A global three-component consequence.** In the absence of both 026 and 228, if a 337 negative shore has three components and any one has size ten, their sizes must be (10,12,13) and their internal edge counts respectively (12,16,17). In particular the twelve-site member has only isolated far negatives. Indeed all components have size ≥8. The other size pairs adding to 25 are (8,17), (9,16), (10,15), (11,14), (12,13). For the first four pairs, the [prior edge bounds](COMPONENTS.md) give maxima 10+22, 11+21, 12+20, 14+18: the use of 12 instead of 13 at a ten-site member follows from the first transfer. These pairs span at most 32 edges; adding the ten-site member's at most 12 cannot reach the required 45. For the last pair the individual maxima 16 and 17 force all equalities.

No rank assumption is needed. The conclusions do not exclude 228 in general, all ten- or eleven-site components, the size split (10,12,13), or all three-component shores.
