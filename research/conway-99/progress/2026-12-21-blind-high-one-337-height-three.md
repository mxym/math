# Blind/high-one 337 roots force the norm-20 difference to have height at most three

Zhang, Yongxian

Let a signed unit 337 pair b,b+f have the same positive roots p,q in an SRG(99,14,1,2), and let f=1_S−1_R have independent ten-point shores, with b negative on S. At a zero of f write h for its common number of neighbors in each shore. Assume h(p)=0,h(q)=1. No rank, symmetry, or triangle hypothesis is used. The root pair is nonadjacent. To see this, an adjacent positive pair P would give −(D_P−b) of charge one and cost 21, with two adjacent negatives at P. The cost-21 shell is unit: shifting a positive double down gives neutral cost at most 12, and shifting a negative double up gives charge two of cost at most 20. A unit charge-one cost-21 field has five positives and sixteen negatives. If its positive shore has m edges, its negative shore has m−1 edges by the two degree sums. Counting positive-pair witnesses on negatives gives 12+4m≤20−m, so m=1 and there is no negative edge. This is a contradiction. The height conclusions below do not require other marks absent; the inverse-count corollary has the additional common-negative-hat hypothesis stated there.

Let c=b−A1_S+3 1_R+1 be the symmetric charge-four midpoint of cost 60. With D_x=(3I−A)e_x, put u=c−D_p. The midpoint has c(p)=2, c(q)=1. Thus
```
charge(u)=3,   u²=60+23−2(7·2+8)=39,
u(p)=−1,       u(q)=+1,       u|_(S∪R)=0 .
```
The support assertion follows from independence and p's height zero. At an exterior point x other than p one has u(x)=b(x)+1−h(x)+[x~p]. At q use b(q)=+1 and h(q)=1 in the same formula.

The defect sum Σu(x)(u(x)+1)=39−33=6. Since q is +1, there is no entry +2 or ≤−3, and all positive entries are +1. If u(v)=−2, the field t=u+D_v has charge four and cost 39+23+2(−14+6)=46. Its defect sum is only 46−44=2, used up by t(v)=+1. Hence u has no negative neighbor of v and every positive entry of u is adjacent to v. Its eigen-equation there gives Σ_(w~v)u(w)=−6−4(−2)=2, so there are exactly two +1 sites, both adjacent to v; the defect then leaves exactly one negative double in the whole graph. In particular v misses p and sees q.

These identities imply:
* No exterior point has height ≥4. If it misses p its u-value would be ≤−3, and if it sees p its u-value would be ≤−2 at a neighbor of the negative p.
* Every height-three point adjacent to p is a zero of both original 337s: a common negative would make it a forbidden −2 neighbor of p. Each height-three point not adjacent to p is the unique negative double, is a zero of both inputs, and is adjacent to q. There is at most one such point. Thus all but at most one height-three point belong to the four zero neighbors of p.
* Every original zero neighbor of p has height ≥1: at a blind such zero u would be +2. A blind neighbor of p is therefore negative in both inputs and has u=+1.

There is a cross-root price when the lone remote height-three point v exists: fix f and p. Every possible height-one second root q must be adjacent to that same v, which depends only on f,p. Extend h by zero on S∪R. Then 2h=(A−4I)1_(S∪R), hence Ah=20−5h on exterior sites. The sum of heights on N(v) is 5, so at most five of its neighbors have height one. If both common neighbors of every candidate positive pair are negative in its 337s (in particular when 026 is absent), the [fixed-P uniqueness for total root height ≤1](2026-12-21-same-positive-337-low-contact-single-use/README.md) applies; then, each such q accounts for at most one unordered pair of 337 fields. Thus this case contributes **at most five exchanges for that fixed f and p**, regardless of the number of 337 markings globally. This conclusion does not bound all blind/high-one exchanges by five when the remote height-three point is absent.

## An arbitrary second-root height

The absence of height four only needs one blind positive root; the other positive root need not have height one. In fact the same field u=c−D_p of charge three and cost 39 still has u(p)=−1. A coordinate at most −3 shifts up to charge four of cost at most 32, impossible. A coordinate −2 cannot be adjacent to p: its station shift has charge four and cost 46, so the new +1 at that coordinate leaves no allowance for a negative double at p. It follows by the displayed exterior formula that a height-four point other than the two roots is impossible, whether near or far from p. If the second root q itself had height four, its six exterior neighbors would all have height zero (their height sum is 20−5·4=0). Since the exterior count satisfies H0+H3+3H4=9, they would exhaust the height-zero sites, including p, contrary to the two roots being nonadjacent.

Thus an independent norm-20 difference with a height-four site supports no same-positive 337 exchange with even one blind root. More generally in the presence of a blind root p, every nonroot height-three point near p is a common zero, and at most one nonroot height-three point far from p can occur: the latter is a common zero and gives u=−2. Two such doubles cannot coexist, because shifting either would leave the other nonunit in addition to the new +1 on cost-46 charge four. When q does not have height one, these arguments do not say that q sees a remote height-three point.
