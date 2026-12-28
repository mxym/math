# Only one 016 may omit a given cap on a same-shore diagonal

Zhang, Yongxian

Throughout the rank-38 fourth branch (with or without 228 or 230), fix a physical nonedge p,q with its two common neighbors A,B. Orient every ordinary physical 016 line that takes the same nonzero sign at p,q positively there. Let a,b,s count sources using as negative sites only A, only B, or both. Then
```
a <= 1,   b <= 1.
```
In fact the local proof only needs the absence of true 026 and the all-rank ordinary 016 deck/angular input. In particular the no-230 hypothesis used in earlier station prices is not imposed. This is not a branch exclusion.

**Missing-cap shift.** Suppose f and g both omit A and use B. At A both vanish (A is adjacent to positive p, so neither can be positive there). Their signed product is j. Set U=d_p+d_q-f-g. Its charge is two, U(A)=-2, and its squared norm is 26+2j: the three terms are 50,32+2j,-56. Hence U+d_A has charge three and norm 29+2j, since the station has square 23 and d_A.U=7(-2)+4=-10. For j<=2 this is at most 33; the sum is -33, so equality would force only 0 and -1 entries, while its A-coordinate is +1. Thus j>=3. Three is excluded by the ordinary angle-three theorem with no genuine 026, and absolute inner products of distinct ordinary 016s are at most four.

**Why four cannot rescue two one-cap sources.** The established [square transfer](https://github.com/mxym/math/commit/7c0df399) can be used: with the two shared positives p,q a whole square would use both caps. Here is a short direct proof on just these sources. At j=4 their norm-24 neutral difference is unit (a signed double would shift to charge one of norm at most 19, below its minimum 21). Thus exactly four sites are shared, all with equal signs. By the three-same-mark bound the common positives are p,q and common negatives B,z. Since A is omitted, z cannot neighbor both p and q. If it neighbors just p, form
```
H=d_q-d_z-f-g,       H^2=42+40-56=26.
```
Here q is nonadjacent to z. At q,z,p,B the values are respectively +1,-1,-1,+1. Off these stations the common-support condition gives |f+g|<=1. At a neighbor only of q both parents are nonpositive (the correction has sign -1); at a neighbor only of z both are nonnegative (correction +1). Thus H is unit everywhere: a forbidden genuine 026. The case of only q is identical. If z neighbors neither root, it is the unique negative of each deck with this property: a deficient positive pair has one common negative B, six singly attached negatives, and one unattached negative. In the canonical 8+8 016 incidence the cap B and unattached negative z have **two** common positive neighbors, neither root. The other deck supplies at least one further common positive (indeed two), since f,g have no other common positives. This exceeds the physical two-common-neighbor limit for nonadjacent B,z. The 16 named deficient pairs on both shores and the cap/blind intersection are checked below. This proves the two one-cap bounds.

**Pure-red stock.** Let Q0 count unordered pairs of unoriented physical 016 lines at absolute angle two which in an acute orientation have two agreements on the **same** shore and no oppositions. This counts actual one-root flags of the q=0 *parent-pair type*, not all genuine 230s, nor a claim that the associated field has no second root of another type. The pair has no other common support sites. Thus its unique same-sign repeated cell is one physical diagonal p,q, and each source must occupy a different cap: each deck contributes at least one of the two real common neighbors, and sharing either is impossible. Each source is single-cap there; for each of its eligible p,q only one line can occupy the opposite single-cap class. The C8 deck has eight deficient pairs per shore, sixteen in total. Charging each pair to both of its sources gives
```
2 Q0 <= 16 D,     Q0 <= 8 D,
```
where D is the number of unoriented actual 016 axes. More precisely Q0<=sum ab over all nonedges. In the full physical same-shore table also a+s,b+s<=5, sum(a+b)=16D, sum(s)=40D, so replace 0<=a,b<=5-s by 0<=a,b<=min(1,5-s). This leaves 21 integer (a,b,s) triples rather than 91. With D<=259 on both whole-fourth survivors the unconditional bound is Q0<=2072. The associated rooted 230 has positive p,q and the two other positives are its two parents' unattached negatives, since no other common support exists and N(p),N(q) already cover both parent caps. The two extra sites need not be asserted adjacent or nonadjacent.

Reproduce: `python3 -IB verify.py`. The small verifier checks the integer shift, all labeled cap/blind positions of the ordinary 016 incidence, both directions of sign, and the tightened table. It does not assume a numerical LP optimum is realized.

