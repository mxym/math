# An outer double on a 337 component-pair ticket cannot meet two slot vertices

Zhang, Yongxian

No rank or absent-shell condition. At an actual slot (p,Q) choose one genuine occupant of each component of the graph on 337 fields with half-distance at most 19. For two different representatives b,b′ write r=||b−b′||²/2 (20≤r≤28), and F=d_p−1−b−b′ as in the same-slot ticket theorem (eec4d172). The pair (F,p) recovers the unordered component pair. We count **marked outer sites** q, not arbitrary decompositions of F. If F(q)=−2 outside N[p], q is the second positive of one field and a zero of the other. F(q)=−3 means a common second positive. Let c=|N(q)∩Q|; since p and q are nonadjacent, c≤2. Let M be the four mates of Q in the link of p.

Set X=F+D_Q+d_p+1=D_Q+2d_p−b−b′. It is neutral with norm 76−2r. Indeed (D_Q+2d_p)²=128, (D_Q+2d_p)·b=50 for each source and (b+b′)²=148−2r. Its value at p is 0; on N(p) it is +1 on Q, −1 on M, zero elsewhere. At q it equals F(q)+1−c. If this is at most −3, then f=X+d_q has charge one and norm at most 76−2r+23−42≤17, contradicting the unconditional minimum 21. Thus:

* An outer −2 of F has c≤1. In particular the whole two-touch branch is absent, including r=20,21; a price through 228/230 for it is unnecessary.
* A common secondary positive (F(q)=−3) must have c=0. This does not assert that either kind of non-touching second root is impossible.

**One touch.** Suppose F(q)=−2, c=1. The two common neighbors of p,q are s∈Q and z outside Q. They are not mates in N(p), since adjacent sites have just one common neighbor. Write β=[z∈M]. Now f=X+d_q has charge one, norm 71−2r, value +1 at q and 0 at p. In N(p) its positive sites are the three Q minus s, each +1. The negative mass there is five, with β entries −2; s is zero and sees q. Write m for the total positive mass of f. The number of length-two walks from p to the positive part counted with mass is 2m−3. A negative near site y of absolute mass j contributes (Af_+)(y)=(Af_-)(y)+4j−2≥4j−2. The negative sites consume at least 10+2β, and s consumes at least one more. Thus m≥7+β, as also follows from the general four-opposite-edge star transfer (2026-12-24-unrestricted-slot-low-complement-transfer.md). The near negative doubles give the further cost
```
71−2r = ||f||² ≥ (2m+11)+2β ≥25+4β.
```
Consequently r≤23 for β=0 and r≤21 for β=1.

**A physical inverse at all the remaining distances.** Fix f and a zero point p with this required near profile. A candidate q gives a positive hit on a near-zero site, namely s; its other parent z is negative in f (−1 if β=0, −2 if β=1). Thus q determines s even before Q is known, and Q is s plus the three near positives. This recovers X=f−d_q, then F and the actual selected component pair. Distinct tickets at fixed f,p therefore consume distinct positive hits at near-zero sites. The budget is at most
```
(2m−3)−(10+2β) = 2m−13−2β ≤47−2r−4β.
```
For r=20,21,22,23 this gives respectively 7,5,3,1 marks per eligible physical (f,p) when β=0, and 3,1,0,0 when β=1 (the last two distances are impossible). Each physical eligible root has three genuinely distinct near-positive sites; also there are at most floor(n(n−1)/3) such roots per f if n is the number of positive sites, since each pair of sites has at most two common neighbors. The signed, marked inventory is stronger than pricing every raw field this way.

**Improved two boundary prices.** At r=23, β=0, m=7 and f is a true 125. All the two-walk inequalities are exact, so s is the only zero neighbor of p seeing a positive and it sees q alone. Nonslot decompositions and multiple outer doubles are therefore not overcounted: (f,p) fixes the physical mark. If e_P,e_N are the internal edge counts of its seven positive and eighteen negative sites, then e_N=e_P+3 by cross-degree counting. Put L=Σ_P binom(d_P,2)+Σ_N binom(d_N,2). For j(x)=|N(x)∩P| one has exactly
```
 Σ_{f(x)=0} binom(j(x),2) = 12−5e_P−L.
```
Indeed all positive pairs cost 42−e_P in common-neighbor counts; the positive sites consume Σ_P binom(d_P,2) and each negative consumes binom(2+d_N,2)=1+2d_N+binom(d_N,2). Hence the total marked r=23 one-touch tickets are at most Σ_{true 125} floor((12−5e_P−L)/3), in particular at most 4 per true 125.

At r=21, β=1, m=8 and f has just one nonunit entry, the negative double z. Set g=f+d_z of charge two, norm 29+23+2(2−14)=28. All raw 228 fields are genuine: subtracting a station at any positive double would give charge one cost at most 15; adding a station at a negative double gives charge three cost at most 31. Its three positive sites in N(p) are z and the two old near positives other than the mate of z. In fact z∈M, so its mate lies among the old three Q positives (not s). They form an independent set, because the only near neighbor of z in N(p) is its mate, now zero. These are all g's positives by the mass and norm. At p the value is −1. There is at most one host vertex adjacent to all these positives: two such roots would have three common neighbors. Pick z as one of the three, recover f=g−d_z and p; the saturated two-walk bound again leaves a unique hit (s,q). Thus the β=1,r=21 sector uses at most three marks per genuine 228 with independent positives having a common negative neighbor. No absence of other 228 signatures is inferred.

All prices above count a ticket once for each eligible q. Two possible outer −2 sites on the same F,p therefore give two marks, not two unmarked pairs. Use the bounds for actual marked pairs (or select one such q to pay a pair), and do not add them to a different price for the same component repetitions.