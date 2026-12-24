# A negative-triangle test for every 337 that pays an expensive 016 key

Zhang, Yongxian

Work in a hypothetical SRG(99,14,1,2), with actual signed fields. Let P be the number of distinct true 337 fields with at least one expensive ordinary 016 key, and A0 the count of their paying positive ends. Thus A0=P+2K with K the real matching of doubly paying fields in [the distance-14 theorem](https://github.com/mxym/math/commit/1778d50b0ad4d39bcb357d79137d51f99e638139). P, not A0, is the indicator count used below. Write B for the whole 337 population and Θ for the total number of all-negative host triangles over them. Then the following hold simultaneously:

    8P + Θ ≤ 10B;            168P + 36Θ ≤ 296B;           126P + 30Θ ≤ 242B.
    If unit 026 is absent, 5P + Θ ≤ 7B.

For example B=100000, Θ=800000 implies P≤1587 and A0≤3174, whereas the first inequality alone would give P≤25000. These are inventory-dependent cuts, not an assertion that Θ must be large.

## Why a paying field has at most two negative triangles

For a paying incidence, let f be the oriented unit 016, p its positive root, C the Hoffman coclique so b=d_p−f−C. The root neighborhood has four f-negative zero sites Q and ten b-negative sites U. The latter induce three disjoint edges and four isolated vertices. Outside the neighborhood the remaining 25 b-negatives split as 18 members of C and the seven f-positives other than p, denoted X. Both parts are independent. Every all-negative triangle must contain exactly one U site: no edge inside U can belong to a negative triangle since p is already its unique common neighbor. Thus the other two sites are one x in X and one s in C. Each x has exactly two common neighbors with p (they are nonadjacent). Across all x these are 14 incidences, of which 4·3=12 are on Q because each of the four f-negative neighbors has exactly three further f-positive neighbors. The remaining **two** incidences are real U–X edges. Each can occur in at most one host triangle. Hence t_b≤2 for every b counted by P. Also at most one of its two roots is bad (its four zero neighbors contain a mate edge), so d_b≤1 there. Each U–X edge has a different deficient X endpoint: in the actual C8 support the other seven positives meet the root's opposite neighbors in one or two sites, not zero.

The [negative triangle theorem](2026-12-20-337-negative-triangles.md) gives t≤10 for arbitrary b and t≤7 without unit 026, immediately proving the elementary two bounds. All such triangles are vertex-disjoint and both positives touch each triangle exactly once.

## Joint integer price on the whole population

For each b abbreviate t=t_b, d=d_b, a=number of 0,0 mate pairs at the two positives, c=number of pairs of negative triangles in contact, and j=1 if b is in P and 0 otherwise. The previously established [040 flag/contact ledger](2026-12-24-unrestricted-337-negative-triangles-lost-slots/README.md) gives
     
    k=2c−td,  x=t(t+1)/2+a−31−c,  v=x+max(x,0),     Σk≤0,  Σv≤0.

Here k comes from reflecting each ordered contact at its first negative triangle into a bad-root flag; v comes from the two exact transfers of zero triangles and noncontact negative-triangle pairs to the same actual raw 040 stars. These are constraints on the same fields, not on freely chosen populations. Both proofs work without assuming any mark type absent. Their full pointwise necessary box has 0≤t≤10, 0≤d≤2, d≤a≤2d, max(0,5t−45)≤c≤min(t,t(t−1)/2). Marking j=1 is allowed only for t≤2 and d≤1, by the present test. Allowing every configuration in that box can only weaken the conclusion. Over its 366 tuples the exact pointwise inequalities are
     
    168j + 36t ≤ 296 + k + 2v,         126j + 30t ≤ 242 + k + 2v.

Summing proves the two joint bounds. In rank 38 their triangle total is Θ=231·344·atom3959 in the original 138-coordinate chart (the label T3,W,(−3,37,1,1,1) is an all-negative host triangle of a positive-charge 337; there are 231 *unoriented* host triangles). This is exactly the direction in the preceding published ledger.

There is a simultaneous, more local bad-root refinement. Write D=Σd_b and D_P=Σ_(b in P)d_b. At a positive root use n_i for the count of its negative-negative mate edges having i endpoints covered by negative triangles. For good roots t≤7+n2 and for bad roots t≤10−n1; and the original injection gives 2Σ_good n2≤Σ_bad n1 (see the negative triangle theorem). If b belongs to P, at either good root the first bound can be decreased by at least five, since t≤2 and n2≥0. At a bad root one can decrease the second by at least six since n1≤t≤2. The latter incidence bound holds because each negative triangle meets the given positive exactly once and its triangles are disjoint. Keeping that same injection when summing gives

    2Θ + 10P + D_P ≤ 14B + 3D.

This does not replace the old measured D by the number of its 0,0 mate pairs.

## Reflection injects the triangle charge into a different real Hoffman incidence

Each negative triangle S of a paying b contains exactly one C site s, one U site u, and one X site x. Write C also for its indicator and D_S=(3I−A)1_S. The real reflection c=−1−D_S−b is a true 337 and S stays negative. On a Hoffman set the station d_i has scalar 3 or −4 depending on membership. Consequently C·D_S=−5 and C·c=−22+5+17=0. Its C-negative sites include s and p, distinct: s stays negative and p touches S, so the old positive p becomes negative. The zero scalar and the two-positive ceiling force c to have **both positives and exactly the two negatives p,s** in C.

Among these negatives only s is covered by a negative triangle of c. Indeed the two positives lie in C and so miss p and s. Therefore each of p,s has exactly two negative neighbors. The original p must touch S (and that contact remains a negative neighbor in c). If p were in a negative triangle, its two negative neighbors would already be used by that triangle, which is disjoint from S; it cannot be in S since distinct p,s in C are nonadjacent. This proves uniqueness. Thus given the real (c,C) one identifies s by its negative triangle, the triangle itself is unique, and p is the other C-negative; reversing the reflection then gives b and f=d_p−b−C. In particular
     
    Σ_(actual paying ends (b,p)) t_b ≤ # physical (c,C) of the above (2+,2−) signature.

The right side may restrict to exactly one covered C-negative and the other touching its triangle. This is disjoint as a **pair inventory** from the original (1+,18−) receipts; it is not an additional supply of 337s or an assertion that their overall count is small.

## What must be paid when the triangle count is low

The three b-zero members Y of C are f-negative and nonadjacent to either b-positive. Each y in Y sees six b-negatives and eight zeros. Its negative neighbors are four X members (its f-positive neighbors, since p misses y), and exactly two U, none of the 18 in C. On the seven mate pairs at y, the number of zero-zero pairs equals one plus the number of negative-negative pairs. A negative-negative mate edge here must join U to X: X is independent, and a U-U edge already has the distinct common neighbor p. Its unique cap y uses one of the same two physical U-X edges allotted above, and an edge already lying in a negative triangle cannot be used. Since the three y lie in an independent set, no zero triangle is counted twice. Thus the number z_C of all-zero triangles touching C satisfies
     
    3 ≤ z_C ≤ 5−t_b.

Every 337 has z=31−a−t_b zero triangles, so at least 26−a avoid C. At least 14−t_b are remote from both b-positives by [the private-wing count](2026-12-24-unrestricted-337-remote-zero-wing-cover.md), giving at least nine zero triangles that avoid C **and** both positive-root neighborhoods.

For a zero triangle T let q=D_T−b, a genuine oriented neutral norm-40 output. This is a signed unit precisely for remote T. If T avoids C then C·q=−12+17=5; if T touches C then C·q=−5+17=12. For fixed q each marked positive triangle determines b. For a q from given b its other positive triangles are negative triangles of b anticomplete to T (on the exterior blind set q=−b, and no other positive of q can touch T). Thus a q from that b has at most 1+t_b positive triangles. From each b∈P choose just one paying C. If U40[H5] denotes the actual *oriented signed-unit* 040 fields having a positive triangle and some physical Hoffman set with scalar five, then

    U40[H5] ≥ 9 Σ_(b in P) 1/(1+t_b).

Indeed the reciprocal weights summed over all preimages of a fixed q cannot exceed one. One may count all paying ends instead, with the reciprocal also divided by the number of paying ends of that b. The choice of C is only a canonical witness; it does not create additional q counts.

There is also a strong distinct *raw* singleton stock, including near triangles. Fix a negative triangle S in b and reflect to b_S. Every zero triangle T of b anticomplete to S is a negative triangle of b_S distinct from S. Hence there are at most nine such T per S (at most six without unit 026). If q=D_T−b has more than one positive triangle, another such triangle S is negative in b and anticomplete to T. A union bound over at most t_b such S gives at least 26−a−9t_b of the zero triangles avoiding C for which q has just one positive triangle. Its unique positive triangle recovers T and then b from q alone, so contributions of different b are truly disjoint. Let W40[H5,1] denote the actual *oriented raw* 040 fields with this singleton positive triangle and admitting some real Hoffman set of scalar five. Then
     
    W40[H5,1] ≥ Σ_(b in P) (26−a_b−9t_b);
    if unit 026 is absent the 9 may be replaced by 6 and a_b=0.

For example, if all such b are triangle-free and 026 is absent, there are at least 26P different such raw fields; they are not claimed to be signed units. The general 040 triangle ledger and these H5-filtered subsets refer to the same physical 040 inventory, so cannot be added just because their descriptions differ. Neither the present negative-triangle price nor Θ=0 by itself gives a complete rank-38 contradiction.

## Standard Node / JavaScript replay

```javascript
let n=0,min1=Infinity,min2=Infinity,eq1=0,eq2=0;
for(let t=0;t<=10;t++)for(let d=0;d<=2;d++)for(let a=d;a<=2*d;a++)
for(let c=Math.max(0,5*t-45);c<=Math.min(t,t*(t-1)/2);c++)
for(let j=0;j<=Number(t<=2&&d<=1);j++){
  ++n;const k=2*c-t*d,x=t*(t+1)/2+a-31-c,v=x+Math.max(0,x);
  const s=296+k+2*v-168*j-36*t,z=242+k+2*v-126*j-30*t;
  min1=Math.min(min1,s);min2=Math.min(min2,z);eq1+=Number(s===0);eq2+=Number(z===0);
}
if([n,min1,eq1,min2,eq2].join()!=='366,0,6,0,7')throw Error('state or margin mismatch');
console.log('PASS 366 local tuples; minimum slacks 0,0 with 6 and 7 equality tuples');
```
