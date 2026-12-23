# Unit long-pair axes at the two farthest distances of a 337 slot

Zhang, Yongxian

There is no rank or missing-shell hypothesis. The station-vector and charge conventions are in [the six-QQ transfer](2026-12-24-same-slot-six-QQ-low-fields.md). The neutral nonzero norm minimum 14 is in [the short support packing proof](../short-support-packing/README.md). Fix the root p, an independent four-set Q in its neighborhood matching, its four mates M, and the six remaining near vertices T. Every remote site is labeled by its actual two near parents. QQ and MM mean the six sites of each type, with the near sets Q,M themselves excluded. Set the signed coordinate array
```
U=1_Q−1_M+1_MM−1_QQ.
```
It need not be a field. Exchanging Q and M changes its sign. For the actual cross-component pair b,b' in the six-QQ transfer, let X=D_Q+2d_p-b-b', r=||b−b'||²/2, and assume X is unit. Its shores P,N have size m=38−r. Recall X is positive on Q, negative on M and zero elsewhere in N[p]; QQ never contains a positive. Define
```
t=|QQ∩N|, t'=|MM∩P|, ell=|MM∩N|;
d_Q=Σ_{s∈Q}deg_P(s), k_Q=|{x∈N:N(x)∩Q=∅}|;
d_M=Σ_{s∈M}deg_N(s), k_M=|{x∈P:N(x)∩M=∅}|.
```
The negative sites dominated by Q account for 16+d_Q incidences, with just the t marked QQ sites counted twice; dually the positives dominated by M account for 16+d_M incidences with t' repeats. Thus t=r−22+d_Q+k_Q and t'=r−22+d_M+k_M. Necessarily d_M≥2ell. Since X·U=8+t+t'−ell and U²=20,
```
||X−U||²=6(28−r)−2(d_Q+k_Q+d_M+k_M−ell) ≤6(28−r).
```
In particular r=28 implies X=U and r=26,27 gives a coordinate cost at most 12 from this same center. A physical r=28 unit axis therefore rules out any r=26 or 27 **unit** cross-pair in either the same slot or its mate: normalize the sign on the mate slot and subtract fields; their distinct norms ensure a nonzero neutral integral field of cost at most 12, impossible.

**Unique root and actual global price at r=28.** Assume X=U. Its four near positives Q are isolated within P: a remote MM vertex has two parents in M and no Q. The analogous four M are isolated in N. The common-neighbor capacity also bounds the internal positive and negative degrees on the remote halves by one. In fact, for any y in MM, each of the four nonadjacent pairs y,s (s in Q) has only two common neighbors. The two M parents of y use two of these eight places (their mates in Q). If h=deg_P(y), the vertex y needs h+4 negative neighbors; two are its M parents, and the remaining h+2 lie in QQ. Each such QQ neighbor uses two more of the eight places. Hence 2+2(h+2)≤8 and h≤1. Swapping signs proves the negative version. Both shore graphs are matchings, with the same edge count e (cross-edge count from either shore is 40+2e).

At a zero site z put h_z=deg_P(z)=deg_N(z) and n_j=# zeros of height j. Double count the unordered pairs in the positive shore of 10 sites: all vertex common-neighbor counts total 90−e. The positive vertices contribute zero because their internal degrees are at most one. The negative vertices contribute 60+8e since they have positive degree 4 or 5 and 2e of them have degree 5. Thus the zero-site contributions are
```
Σ binom(h_z,2)=30−9e,     Σ h_z=100−4e,    |Z|=79,
n_0=9−5e−Σ_{j≥3}binom(j−1,2)n_j.
```
Here the second equality subtracts 2e internal and 40+2e opposite-shore incidences from 140. Each of the six near vertices of T is blind: its mate is in T, and QQ and MM have only their two specified parents. Since p has height four, the displayed identity forces e=0, n_0=6 and p the unique zero of height at least 3. More precisely (n_0,n_1,n_2,n_3,n_4)=(6,48,24,0,1).

Given an oriented actual 020 field of this type, recover p as the unique high zero, and Q as its four positive neighbors. Then X,p,Q recovers F and the unordered chosen pair of short-19 components by the equal-midpoint rectangle in [the all-slot inverse](2026-12-24-any-337-slot-charge-four-pair-two-roots.md). There is thus at most one selected ticket per oriented actual 020, or two per underlying line (its two mate slots). The upper bound can use just the independent-shore fields of the height distribution above rather than the entire directed N020 inventory. It does not assume that the mate itself supplies any pair.

**At r=27 the axis is also unique across a fixed mate pair of slots, up to the indicated reversal.** Normalize either input to the orientation Q positive. In its original orientation t,t'≥5, d_M+k_M≤1 and hence ell=0; QQ has no wrong sign either. These facts and both exact incidence identities survive reversing a mate input. Put A=6−t and B=6−t', each 0 or 1. The errors of the normalized field from U are all units, and there are 1+A+B of each sign: missing QQ sites are positive errors, missing MM sites negative errors, while the 7 remote positives have 1+B new members and the 7 remote negatives have 1+A new members. For A=B=1 (squared error 6), the positive errors lie in QQ and MT, the negative ones in MM and QT: both sets of d,k vanish, hence every extra positive has one M parent and no Q parent, and vice versa for the extra negatives. For A=1,B=0 (error 4) the new positive lies in MT or TT (no Q parent), and the two new negatives lie in QT or QM (one Q parent); at most one of the latter is in QM since d_M≤1. A=0,B=1 interchanges positive with negative and Q with M. When A=B=0 the squared error is 2.

Compare two normalized fields. Two errors of size 6, or of sizes 6 and 4, have no opposite signs at any site, so their difference costs at most 12. For 4 and 4 errors of the same type there are likewise no opposite signs; for opposite types, an opposition is possible only on QM or TT, at most once on each class (the preceding QM bound, and the unique new extra point of the relevant sign on TT). Their difference thus costs at most 4+4+4=12. If one error has size 2, it has just two nonzero coordinates, permitting at most two oppositions, hence at most 2+6+4=12 as well. The nonzero neutral minimum 14 forces the two fields to coincide. This is unique axis per mate pair at r=27, not yet uniqueness of the root for a fixed 022.
