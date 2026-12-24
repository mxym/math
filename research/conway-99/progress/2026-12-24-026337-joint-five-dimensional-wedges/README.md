# A five-dimensional obstruction couples actual Fano and 016 stars at the same norm-26 center

Zhang, Yongxian

On the whole of rank 38 let M=U026/2+B count the projective true norm-26 centers and E_r their distinct unordered pairs at projective half-distance r=26−|x·y|. Define J as the true Fano/Fano wrong-corner invoice at dot −4 from [the original shared endpoint proof](https://github.com/mxym/math/commit/b20b01ba1434b052a6ee5c87dff89a9b750e0dfd). Then
```
E_{≤17} + e E9 + j J ≥ (s M²−d M)/2
s = 14224887589431655000829/15007663060000000000000000
d = 1651135152193852571800083487/45022989180000000000000000
e = 261654569102347002080845543/525268207100000000000000000
j = 6495528839983/12500000000000 .
```
If 018 is absent, E9=J=0. In particular no018/no337 forces at least **994882 actual different unoriented 026-line pairs at r≤17**, using M≥69080. The preceding whole-pool certificate gave 947916. The three-axis physical parity bound then requires at least 331628 actual distinct long sums. No rank or face is excluded.

**Actual wedge inventory.** Orient each center x once. An incident r7 or r8 step has a unique actual Fano f or 016 u with x·f=7, x·u=8 and other endpoint x−f or x−u. Use F and D for these two step types. For each star let f,d count its steps, and let W_{tu,b} count its unordered pairs of steps of half-norms t,u and signed product b. Write A_r=2E_r/M and B_{tu,b}=2 average W_{tu,b}. For r=t+u−b the two endpoints of any wedge are at this very projective distance; their close-oriented difference recovers both unoriented true axes by [Fano/016 support Sidon](../2026-12-24-all-016-sidon/README.md). As in the original proof there are at most two choices of central vertex only when b=0, otherwise one. Thus
```
sum_{t+u−b=r} B_{tu,b}/(1+[b=0]) ≤ A_r .
```
The sum is over all three colors together. In particular no r10 edge can be charged both as FF with b=4 and DD with b=6. For the FF,−4 term one can simply set aside its actual B=2J/M, not count it again as a supply. The allowed physical absolute products for FF, FD and DD are contained in {1,2,4}, {0,1,2,3,4,6}, and {0,1,2,3,4,5,6,8}; the sources for these actual angles are given in the [short-parity certificate](https://github.com/mxym/math/commit/f431ebd7e66a099a1d78e5dbec0bc9221a69ff70). None requires the absences mentioned in the numerical corollary.

**Five-dimensional test at the actual center.** The [corrected native rank-38 space](https://github.com/mxym/math/commit/6e86cbb901839bf12fc67c7ccff0d379bec836b3) is a six-square nondegenerate space over F7; x has squared norm 5. Its nondegenerate five-dimensional orthogonal complement has nonsquare determinant class. The projected steps are f and u'=u−3x, since 5^{-1}=3 and x·u=1 mod7. Their norms are 0 and 6. Projected FF and FD products stay b; DD products become b−3. In particular five F steps whose every pair has b=+4 are impossible: their Gram 4(J−I) has square determinant 4^6. Likewise five D steps with all b=+6 have projected Gram 3(I+J), determinant 6·3^5 a square. It is nonsingularity and the *class* that contradict the embedding, not nonsingularity alone.

Call a pair of steps cheap if FF with +4, FD with −3, or DD with b in {−2,6,8}. A clique of cheap pairs cannot contain three F and three D, nor four F and two D. In these cases the FF and FD entries are fixed at 4 and the DD entries modulo seven have three choices 2,3,5 each. The verifier diagonalizes the resulting 27 and 3 Gram matrices over F7: every one either has rank greater than five or has rank five with square nonzero determinant for its nonsingular part. This necessary test does not presume independence of every projected step. It follows that each cheap clique obeys f+min(d,3)≤5. Delete an endpoint from each noncheap pair in a whole star. Since the expression drops by at most one per deletion,
```
W_noncheap ≥ f + min(d,3) − 5 .
```
Also if U counts the bad FF pairs b≠4 and V the good ones, the FF good graph is K5-free. Its complement has at least f−4 edges by deleting endpoints, and Turán gives V≤3 f²/8. Equivalently 2U≥2f−8 and 2(3U−V)≥−3f.

**Four F steps restrict actual D phases.** If a good FF four-clique exists, it spans a nondegenerate four-space. For any D adjacent to those four at all b=−3, the Gram projection onto this four-space has all four coefficients 5 since 4(J−I)(5,5,5,5)^t=(4,4,4,4)^t mod7. Its squared norm is 3. In the remaining line of x-perp the residual has squared norm 6−3=3, so for two such D the residual product can only be ±3, even if the two finite images agree. Their original DD products are therefore b≡3+3±3≡2 or 3 modulo seven. Write T for FD pairs with b≠−3 and X for DD pairs with b≡2,3. All but at most T of the D steps pair as required with these specific four F steps; if there are h such D, X≥binom(h,2)≥h−1. Thus T+X≥d−1 in this case. If there is no good F four-clique, (f−4)²+U≥1. Both cases imply
```
T+X ≥ min(d,5)−1−4[(f−4)²+U].
```
The elementary integer bounds (d−3)_+≤(d−1)(d−2)/6 and (d−5)_+≤(d−3)(d−4)/6 follow for all nonnegative integers (in the growing range the differences have two consecutive integer roots). They linearize the two clipped degrees in terms of W_DD and d.

**Exact price.** In the verifier, lin and wcoef give the negative-inequality coefficients (linear incidence and twice-unordered B respectively) for 7 nonnegative prices. In order these are the f−4 and Turán FF bounds, the cheap-clique deletion inequality, the four-F phase inequality, two degree moment bounds, and one real projection bound. For a positive integer weighting (p,q), write h=p f+q d. The identity h²=sum(weights²)+2 sum_incident_pairs weights_i weights_j and
h²≥(2k+1)h−k(k+1) give the degree rows (p,q,k)=(2,1,12),(3,1,16). For the real row let weights=(8,7), H=sum(t weight) and use norm(sum weights*step)²≥H²/26 and H²≥921H−460·461. Their normalized constant deficits in the given order are
```
8, 0, 32/3, 134, 156, 272, 460·461/26.
```
For example the fourth linear row is −56A7−4A8 and its positive wedge entries are 1_FDexception+1_DDrare+4·1_FFbad+8·1_FF+(1/3)1_DD. This is just twice the last displayed inequality after using f²=f+2W_FF.

The code takes an exact positive rational linear combination of these rows and ten real/finite positive kernels, checks all 25 off-diagonal norm/residue cells, and absorbs each remaining positive wedge coefficient at most once across its compatible endpoint colors; it separately prices the true forbidden-in-no018 FF,−4 term. It recomputes s,d,e,j and the ceiling with rational arithmetic. The independent finite Gram enumeration is small and no optimizer, downloaded artifact or numerical square root is used to replay the proof. At M=69080 the printed exact lower bound is 2239626363027617155457357802871/2251149459000000000000000, increasing thereafter. Run `python3 -I verify.py`.