# The unmarked 18-set determines the entire square field at two positive sites

Zhang, Yongxian

Use the four-direction charge-four square field W on twelve odd sites with two positive sites in L+226. Write W=1_P−1_M−2·1_I with |P|=2, |M|=10 and |I|=18. These statements concern different fields W, not different physical squares presenting the same W. No bound on the total number of independent 18-sets is assumed.

**Reconstruction.** The set I is independent: adjacent I sites each see both positives because 2d_I=d_P−d_M on I, contradicting the one-common-neighbor rule. For d=d_I, the integral transfer V=3+3W+(3 Id−A)1_I has charge three and squared norm 45. As in the [two-positive labelled-moments lemma](../2026-12-31-twelve-two-labelled-moments/), its entries lie in {−2,−1,0,+1}; the only specific absent shell needed for this is genuine 228. A positive double shifts to charge two and norm 28, necessarily unit, while a negative triple shifts to charge four and norm at most 38. Charge-two norm 22 is not discarded. The sets where V=−2 or +1 have total size six by (45−33)/2. On I one has V=0; on P, M and the ordinary W-zero sites one has V=6−d, −d and 3−d respectively. At a positive odd site V=τ−h with τ=d_O/2 and h=d_P, hence V≥0 since h≤1 and h>0 implies τ≥1.

For an actual W define u=|{p∈P:V(p)=1}|, m=|{x∈M:V(x)=−2}|, and a=|{x:W(x)=0,V(x)=−2}|. The last class has d=5, i.e. h−τ=1; h≤2 and 2τ≥h force h=2 and τ=1. Thus a≤2 by the common-neighbor bound, and a≤1 if P is adjacent. The classification outside I is now:

| d | signs of W | number |
|---|---|---|
| 0,1 | only −1 | 10−m in total |
| 2 | −1 or 0 | 6−u−a |
| 3,4 | only 0 | see below |
| 5 | 0 or +1 | u+a |
| 6 | only +1 | 2−u |

Indeed d=2 precisely at the m negative doubles in M and the positive exceptions outside O; the latter number is 6−u−a−m. Consequently for a **given actual I** the only possible disagreements between two candidate fields are on the two shells d=2,5: **these contain exactly six sites altogether**, with no difference of magnitude two possible. Any nonzero difference would be a balanced signed-unit vector z on at most six sites with Az=−4z. Each positive site would need at least four neighbors in the negative shore of size at most three. This is impossible. Thus I alone recovers W; an explicit decoder tests at most 64 choices followed by the mass and field equation. In particular the map from distinct physical W to their unlabelled 18-sets is injective. This argument makes no independent claim of existence for any row.

**Full degree histogram and binary witness.** On the 81 sites outside I let d_j denote the number with d=j. Since I is independent and every pair in it has two common neighbors, the three moments are 81,252,306 for 1,d,binom(d,2). Together with the classification these give the full row
```
 (m+u−2, 12−2m−u, 6−u−a, 36+3a+2m, 27−3a−m+u, u+a, 2−u).
```
Thus the graph on I and its exterior not only reconstructs W but determines u,a,m directly: first use d_6, then d_5, then d_0. More sharply, the locations of P are predetermined outside the d=5 class, and the only unknown M are within the d=2 class; exactly m must be marked there, exactly u among d=5. One may therefore test only binom(6−u−a,m)binom(u+a,u) assignments, at most 20 even before using the sharper exceptional-double bound. The graph-incidence identity A²+A=12 Id+2J implies (A+Id)1_I modulo two has even neighborhood count at every vertex; its complement is another such binary word, disjoint from I, of size d_0+d_2+d_4+d_6=33−4a, i.e. 25,29 or 33. The complementary binary word is not claimed to determine I.

On the previously established middle layers (t,k)=(3,2),(4,3),(5,5), H=Aσ/2−1_I and d_I=4+2W+Aσ/2 show 1_{H odd}=(A+Id)1_I modulo two. Apply the [unmarked binary inverse](../2026-12-31-twelve-middle-binary-inverse/) on those three layers: I determines W there as well, with the same distinction about square sources.

**Verification.** Run `python3 -IB verify.py` with no other files or packages. It enumerates all integer multiplicities of the three exceptional labels subject to the displayed counts, recovers all seven degree-shell counts by the three incidence identities, and checks both the six-station disagreement bound and the number of sign assignments using exact integers.
