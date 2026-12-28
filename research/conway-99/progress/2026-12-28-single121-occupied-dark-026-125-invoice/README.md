# Occupied-dark product-one reflections: distinct genuine 026/125 receipts

Zhang, Yongxian

Let an ordinary signed-unit 016 field f cross an actual centered 121 direction w on an edge pq of a hypothetical SRG(99,14,1,2). Use the large, unconditional [single-center bound and physical cone](https://github.com/mxym/math/commit/63ec87200346086344be5a11706f4f241b24866a); there is no rank, palette or second-center hypothesis. Orient f(p)=1, f(q)=−1, and w·f=1. Put d_i=(3I−A)e_i, a=(d_p−d_q)/2, F=a+w−f and T=a−w−f. The [product-one forward translation](https://github.com/mxym/math/commit/cd7be8268d3502be75bf12a1c012447c63881d5d) makes F genuine signed-unit 026. Its reverse T has squared norm 30.

**Theorem.** If f occupies a dark x, choose s=−f(x). Then Dₓ=sT−d_x is a genuine charge-one signed-unit 125 (coordinate sum 11, squared norm 25). The actual unoriented 026 F together with this actual 125 determines the physical edge, source, direction and marked occupied dark, uniquely. Thus if I₁ counts all singly or doubly centered product-one incidences and I₁,₀ the ones with no occupied dark, then
```
   ∑_{product-one incidences} d ≤ # {actual 026/125 pairs of absolute product 4},
   I₁,₀ ≤ # {actual 026/030 pairs of absolute product 4},
   I₁ ≤ # {actual 026/125 pairs, |product|=4}
           + # {actual 026/030 pairs, |product|=4}.
```
Here d is the actual number of occupied darks, not the number of reflected fields. The second inequality is the [empty-dark inverse](https://github.com/mxym/math/commit/f4dd789aba3f0ee4e91b207338a2792c89d268e6). No claim is made that every formal pair is realizable or that every product-one incidence is impossible.

### Algebra and the possible two-core exception

A genuine center is zero at p,q and their common cap, ±1/2 on their separate 12-tip wings, ±1 on the two alternating triples of its dark 6-cycle, zero elsewhere. Each wing tip sees exactly one dark point, always of opposite center sign, and every dark sees two tips in each wing. All these signs refer to w, not 2w. Its norm is 12. On the roots a takes ±2, on the respective wings −1/2,+1/2, elsewhere zero. One has a²=14, a·f=7, a·w=0; d_i²=23, sum d_i=−11; and d_i·v=7v(i) for any neutral −4 field v. Since F is unit, an occupied dark has f=w. The only doubles of T are at these darks; T(x)=2s. Consequently sum Dₓ=11, Dₓ²=25 and Dₓ(x)=−1; it has values +1,−1 in some order at p,q. The shifted field satisfies A Dₓ=−4Dₓ+2·1.

There is no coordinate Dₓ(y)≥2. If it is ≥3, Dₓ−d_y has coordinate sum 22 and norm at most 10, impossible. If it is 2, the new field has norm 24, sum 22, and coordinate −1 at y. Since t(t−1)≥0 for integer t, this consumes the entire excess of two: every other coordinate is 0 or +1. Thus y sees x and the root where sT=−1. It is neither root, nor the cap (no cap-dark edges), so it is a tip of that latter root. Its w-sign is opposite to w(x)=−s, hence w(y)=s/2, and its a(y)=s/2 too. Its ordinary value if nonzero has sign s. Therefore sT(y)≤0 and Dₓ(y)≤1, a contradiction.

If Dₓ is not unit, its remaining possibility is Dₓ(y)=−2 at another dark y, with y nonadjacent to x, f(y)=w(y)=s. This y is the unique point on the opposite dark triple not adjacent to x. Then H=Dₓ+d_y is neutral, norm 16. It must be signed-unit: if H(i)=±2 its sign-normalized translate by −d_i has sum 11 and norm 11 but entry −1 at i, contrary to equality; larger absolute entries give norm below 11. Orient h=sH, so
```
   h=T−s d_x+s d_y,   h·f=4,   w·h=1.
```
Both f,h agree on p,q,x,y, two of each sign. These are *all* their intersections. Indeed an independent triple U of common positives would give z=f+h−∑_{i∈U}d_i of mass 33, norm 29+2(f·h)=37 and values −1 on U, forcing norm≥39; reverse signs for three common negatives. This is the arithmetic in the [three-site flag lemma](https://github.com/mxym/math/commit/af7ac969e8c13f046eed682e4e1757759b592b76), and does not require a common neighboring root. There are already four agreements, so product four now excludes any opposition. Every other dark if occupied would be adjacent to exactly one of x,y, the one of opposite sign, yielding h=−f there by the displayed identity. Thus only x,y are occupied. Their four common sites induce just the edge pq. The field h is a distinct genuine ordinary 016 with the same through edge, oriented center and two occupied darks. Reversing all neutral signs interchanges s; take x negative, y positive for the finite census.

### Complete elimination of that exception

We use the unique signed ordinary-016 C8-deck nucleus and [full centered role table](https://github.com/mxym/math/commit/fa23d04808c2b8d328ae8c8455d560633db9d71f). At any point off one nucleus its mask on the sixteen sites must be one of 113 admissible masks: equal numbers from each shore, the neighborhood-of-a-point matching, and pair codegree capacities. This can also be proved by directly generating the entire 16-bit universe; see native.py. No requirement that an admissible mask is individually achievable is used.

Recreate all native center placements with product one. Demand that the only occupied darks are opposite in sign and physically nonadjacent; check at every native coordinate that h=T−d_x+d_y is f on the four common points and zero elsewhere. Exactly two native role strings survive. Their root own-shore degrees in F are both 2, read on the three ordinary tips at each root. The same holds for F_h=a+w−h. Write e for either of the respective actual common two shore-edge totals of one of these genuine 026s. For any true balanced field with 13-point shores P,N, letting d denote own-shore degrees, t the number of neighbors in each shore at a zero point, the identity A²+A=12I+2J gives
```
 5e + ∑_{i∈P∪N} binom(d_i,2) + ∑_{i∉P∪N} (t_i−1)(t_i−2)/2 = 21 .
```
The roots alone contribute two wedges, so 2≤e≤3. A zero has t≤5: each of its t positive neighbors has at least four negative neighbors, at most one itself among the zero's neighbors (local matching), and each of the 13−t negative nonneighbors of the zero can see at most two of those t positives; hence 3t≤2(13−t).

Independently choose the two native charts, allowing either simultaneous sign choice on the second nucleus. Identify p,q,x,y and no other vertices. In the unknown private 12×12 adjacency matrix require each row and each column to be an admissible 16-mask, agree literally on the common four sites, and obey the centered degree capacities and the identity f+h=a−w−d_x+d_y. The latter at a private or exterior site is evaluated from its two root and two occupied dark adjacencies and its center role. An exhaustive row search, with exact column-domain intersections, retains 6,148 marked 28-site boards after physical pair-codegrees and native role budgets. Their exact symmetries (signed native graph automorphisms, optional exchange of f,h and simultaneous sign reversal) give 818 representatives. The full labelled boards are generated before taking this quotient. The initial core contains exactly two named internal edges on each of the four signed 026 shores; this is checked plate by plate.

For each remaining exterior site, take simultaneous masks on f and h, agreeing on their four shared points, all unfilled physical roles, and enforce the same linear field identity. Required quotas are the residual role populations, every named pair's remaining common neighbors, and every nongeneric named site's remaining counts into each role. An empty incidence column for a required positive quota excludes 711 boards; 100 further boards have exact integer separating weights; seven need a second step.

For five of the latter, attach the four missing dark sites as two per sign. The two full triples must induce a 6-cycle; the four distinguished darks cross in one of exactly two physical matchings as x,y are the missing opposite pair. (Here the four distinguished darks are the four **new** sites.) Inspect each feasible pair of full footprints, permitting equal masks for different sites, the mark equations, pair capacities, and actual 026 remaining edge budgets at all four arms. This yields 130 literal 32-site boards on these five parents. The same quota system on all 32 sites, with every possible exterior mask on the two nuclei and four new darks, eliminates all 130.

For the other two exceptionally difficult 28-site boards use all 28 singletons and the eight residual physical role classes (cap, four wings, two darks, generic). Both 026s are constant on every atom, with known support on each original nucleus. At each possible named or outside vertex of an actual graph retain its exact 36 neighbor counts D_i. For a nongeneric role the entire role signature is fixed; for a generic vertex its cap adjacency c is 0 or 1, its two wing-neighbor counts are 2−c each, and center balance fixes the signed wing counts in terms of the two dark counts. We enumerate them all. A nonroot member of a signed 026 shore can have at most one own-shore edge other than its possible adjacency to the matching root, since two of the at most three edges are already distinct edges at that root. For atoms S,T the exact equations used are their sizes, reciprocity and
```
  ∑_v [D_S(v) D_T(v) + 1_S(v)D_T(v)] = 12|S∩T| + 2|S||T|.
```
Add the sum of own-shore degrees = 2e on each of the four signed shores. Every combination of e_F,e_H in {2,3}² is independently checked. No floating point feasibility assertion is used in the verifier.

### A 026/125 pair pays just once

Orient D to charge +11 and choose the sign of F giving (sF)·D=4; this holds since F·T=(a−f)²−w²=4 and F(x)=0. Form B=sF−D=2s w+d_x. Its −2 sites are exactly the other two darks on x's sign. The +1 sites are x, the two opposite darks touching x, and the eight positive tips of s w which do not touch x. Each of those two opposite darks sees one of the −2 sites by the alternating 6-cycle; each of those eight tips sees precisely one of the −2 sites by the unique dark-parent rule. In contrast x sees neither. Thus x is intrinsically identified from B as the sole +1 with no neighbor of value −2. Recover s w=(B−d_x)/2. The 24 half-value tips recover the two physical roots as the only vertices with more than four neighbors among them: a third vertex can see at most two neighbors of each root. Order the two roots by the signs of the chosen 026 and recover the oriented ordinary source from the forward translation. Consequently the same actual pair cannot pay another marked dark, source, edge, or centered direction.

### Reproduction

Run `python3 -IBu verify.py` in this directory, with the Python standard library only. It regenerates native role strings, all marked two-core boards before quotient, complete physical masks, and all required right-hand sides, then evaluates signed integral prices on all columns using arbitrary-precision integers. A positive separating gap, not merely failure of a solver to find a point, is required.

### At most two occupied darks and a negative-product 125 pair

For each occupied x, the theorem makes Dₓ unit. Another occupied dark with the same f-sign as x is nonadjacent to x and gives Dₓ=+2 there. An opposite-signed occupied dark not neighboring x gives Dₓ=−2 there. Both are impossible. Hence d≤2, and if d=2 the two darks x,y are adjacent and oppositely signed. Their charges are both normalized to coordinate sum +11 and satisfy
```
                Dₓ+Dᵧ=−d_x−d_y,       Dₓ·Dᵧ=−7.
```
Indeed the signed T terms cancel, d_x·d_y=−5 on the physical edge xy and (d_x+d_y)²=36. In the sum, value −2 picks out exactly x,y and value +2 their unique common neighbor. Thus the minority negatives of the two fields agree at exactly x,y, the positives agree at exactly that one cap, and the product −7 forces ten oppositions (five of each sign order). The edge xy here is the **dark edge**, not the original paid edge pq.

Independent maintainer-side full cold replay exited 0: 6,148 labelled boards / 818 representatives, 711 absent + 100 priced + 7 expanded, all 130 H32 boards and both exceptional 28-site parents / four budgets each. Column occurrences 560322 /170335 /96728 exactly matched the independent worker replay.
