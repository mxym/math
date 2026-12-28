# One whole shore determines every neutral signed-unit field through norm 30

Zhang, Yongxian

Let A be the adjacency matrix of a putative SRG(99,14,1,2). A signed-unit charge-q field Z satisfies AZ=−4Z−2q·1; put m=|P| and n=|N|=m+11q. Throughout, “the same shore” means the identical **entire** positive set. No rank or palette assumption is made.

**Theorem.** If q=0 and m≤15, the positive shore uniquely determines the negative shore. Thus the 2T signed orientations of T genuine 026 axes have 2T *different actual 13-shores*. At B≤5000 in the rank-38 second entrance the known [T≥84,912 price](https://github.com/mxym/math/commit/96295b3470a15b8c02ff0a11e2cd293eeec44d59) requires at least 169,824 distinct such subsets. Likewise each actual 028/030 shore has a unique completion. These are supply requirements; an independent upper bound on the number of such subsets is not proved. This is a different statement from recovering a charge-one 125 from fifteen *of* its negative points.

**Degree and wedge price for all charges.** Consider two distinct fields with the same P, with negative shores N,N'. Their difference f=1_{N'}−1_N is a neutral signed-unit field; let s be the size of each of its shores, e the common number of internal edges per shore, and w the sum over both shores of binom(d,2) for internal vertex degrees d. Then
```
7e+w ≤ s²−(22−2q)s+99+2m−n.
```
In particular the right hand side for two true 234s with the same six positives is (s−9)²+2: every difference with s≤11 has independent shores (a nonzero neutral field has s≥7). For two 337s sharing their whole positive pair it is (s−8)²+4; some small-s specializations there were already known and are not counted as new.

To prove this put K=supp(f) and h(x)=|Γ(x)∩f⁺|=|Γ(x)∩f⁻| off K. At a core vertex of same-shore degree d the opposite-shore degree is 4+d, giving the same e on each shore. On exterior sites the first moment is 10s−4e. For the second binomial moment apply A²=12I−A+2J to the positive-shore indicator. On all sites its squared neighbor-count sum is 12s−2e+2s²; subtract the internal positive degrees squared and the squares of 4+d on the negative shore. This yields
```
Σ_ext binom(h,2)=s(s−7)−9e−w.
```
Let H0 be the exterior blind count and X=Σ_(h≥3) binom(h−1,2). Since the exterior size is 99−2s, the two moments give H0+X=s²−19s+99−5e−w. Write W=N∩N', of size n−s. At a core station consider the original field zero there. Its core neighbors contribute −(4+d). Hence its number of exterior P-neighbors minus exterior W-neighbors equals 4+d−2q. Sum on one f-shore to find Σ_P h−Σ_W h=s(4−2q)+2e. Now Σ_P h≤2m+X since h−2≤binom(h−1,2) for h≥3, and Σ_W h≥n−s−H0. Substitution proves the displayed price without any cutoff on h.

**Neutral uniqueness.** Take m=n≤15. Nonzero f has s≥7. For s=7 its Fano support has exterior height at most one. For s=8 an ordinary 016 has height at most two. These are the geometric Fano and [ordinary-footprint](https://github.com/mxym/math/commit/15f0bc9b01b46e2d40b339f8d3bd6207000a6563) theorems. But Σ_P h≥4s+2e cannot be reached with at most 15 such sites. For 9≤s≤13 the right hand side (s−11)²+m−22 is strictly negative.

Only s=14,15 remain. Put z=1_P+1_N+1_{N'} and K0=3I−A+J/9, seven times the real orthogonal projector on the −4 eigenspace. All three indicators have the same image under A+4I. Thus zᵀ(A+4I)z=9(4m+2e_P), where e_P is the number of edges of the fixed positive m-shore. Since Σz=3m and ||z||²=5m−2s,
```
zᵀK0 z=m(m−1)−14s−18e_P ≥0.
```
For m=14,s=14 this is already negative. At m=15,s=15 it forces e_P=0 and K0z=0. The three sets are disjoint, so z is the indicator of their 45-point union; any outside vertex must have five neighbors there by K0z=0, but its three shore counts are equal since all three indicators have the same (A+4I)-image. Five is not divisible by three.

Finally at m=15,s=14 the same inequality forces e_P=0 and zᵀK0z=14. The integral vector u=K0z=7z−3(A+4I)1_P+5·1 has zero sum, square 98 and residues u≡z−1 modulo 3. Here z has 55 zeros, 43 ones and one two. The least-square coordinate representatives for u are 55 copies of −1, 43 zeros and one +1, of sum −54 and square 56. For any such representative r and integer u≡r modulo 3, u²−r²≥u−r (check both nearest steps, then convexity). Summation therefore forces squared norm ≥56+54=110, a contradiction.

Run `python3 -IBu verify.py` for the integer checks. The arguments are combinatorial and apply without a graph search, automorphism hypothesis or existence of any particular candidate.
