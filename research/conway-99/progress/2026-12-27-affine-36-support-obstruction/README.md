# A 36-site affine support obstruction with six neutral modes

Zhang, Yongxian.

**General support theorem.** In any SRG(99,14,1,2), let X be a set of 36 vertices containing some closed neighborhood N[p] and supporting six real neutral −4 modes. Then X cannot also support a signed-unit integer field s of charge one and squared norm 23 whose six positive sites are independent. The remaining seventeen negative sites automatically span exactly one edge: the equations A s=−4s−2·1 give 36 edges from the positives to negatives, and counting at the negatives gives 34+2e_Q=36. No modular rank, palette, involution, or uniqueness of s is used for this general statement. Write H=X∖{p} in its proof.

Application: this is the selected rank-42 determinant-49, no-Fano, N333=412, (M,S)=(0,1), E=C=212 face. In the single-anchor sector (u,m,n,r)=(35,1,36,6), the exceptional site p has at least one ordinary neighbor. Together with the [seven-mode bound](https://github.com/mxym/math/commit/2719bdab8805e6d7369a50ac80a589ea624e69c1), r6 requires t≥1, r7 requires t≥3. Neither sector is closed.

## An extra +3 eigenvector on the complement, not an extra −4 vector on X

Suppose the general support theorem's hypotheses hold. Write H=X∖{p}, O the other 63 sites, U=N(p)⊂H, R=H∖U. The signed-unit charge-one field s is supported on X by hypothesis. For the E212 application this follows at t=0 from the empty set of ordinary negatives under the ordinary involution. Its six positive sites P are independent, and its seventeen negative sites Q span one edge. The pre-existing six neutral −4 directions W are supported on X as well. The native column d_p=(3I−A)e_p is now supported on X, orthogonal to every global +3 eigenvector and independent of W because its coordinate sum is −11. Thus restrictions to X of global +3 vectors lie in a subspace of dimension at most 36−7=29. The global +3 space has dimension 54, so **at least 25 independent +3 vectors vanish on X and are supported on O**, rather than the unmarked lower bound of 24. This applies whether or not s−d_p lies in W.

For q=(A−3I)1_X−4·1, put e=e_X and a=s_p. We have q_p=7, ||q||²=14(126−e), q·d_p=q·s=49 and ||s+d_p||²=50+14a by the [scalar reduction](https://github.com/mxym/math/commit/2719bdab8805e6d7369a50ac80a589ea624e69c1). The true integer fields q−2(s+d_p) and q−3(s+d_p)−1 have charges −4 and +3, with squared norms at least 44 and 33: for an integer field its squared norm is at least the absolute value of its coordinate sum. No missing-shell assumption is needed. Their squared norms are, respectively, 14(126−e)+4(50+14a)−392 and 14(126−e)+9(50+14a)−621. Therefore e≤102,109,113 for a=−1,0,1. All seven edges matching U give triangles through p: T=T_X≥7 and T_H=T−7.

Apply the published [two-sided exact spectral and walk test](https://github.com/mxym/math/commit/c0fe6fcebbdf39e748ff21b2f5270a08248b6055) with n=36, six supported −4 modes and the enhanced complementary +3 multiplicity of 25. Both the Hankel and the walk constraints receive the same multiplicity change. The preliminary outward-rational fourth-moment test gives a valid T-cap for each possible e, never exceeding 31. The checker traverses every T≥7 below this cap and every e up to 113, then applies the appropriate cap for a. The only spectral survivors have e=108,…,113. There are 16 (e,T) pairs and exactly 19 (e,T,a) systems: three at a=0 and sixteen at a=1. The script regenerates the minimum and maximum M_X=Σ_(x∈X) d_X(x)² for each pair; all intermediate M are kept.

## A positive integer contradiction at all 19 systems

Classify vertices by p, U (14), R (21), O (63). For each vertex x use k=d_H(x), h=d_X(x)=k+[x∈U], the known q-coordinate h−7 on X or h−4 outside, its sign s_x and the neighbor counts B=(A1_P)_x and N=(A1_Q)_x=B+4s_x+2. At p, k=14. A member of U has its matched neighbor in H; every remote vertex has exactly two common neighbors with p, both in H, so k≥2 at R,O. All P,Q lie in X, hence B+N≤h. Positive sites have B=0 and negatives have N≤1; each neighbor of p counts p when appropriate. These are necessary inequalities, not a demand to realize every allowed row.

The script enforces the four populations, the two sign totals, the neighbor sums at p, Σ_H k=2(e−14), and the exact scalar sums Σq=0, Σq²=14(126−e), Σqs=Σq d_p=49. The identity A²=12I−A+2J gives ΣB=84, ΣB(B−1)=60, (A²1_P)_p=12[p∈P]+12−B_p and

```
 Σ hB + Σ_P h = 504;         Σ hN + Σ_Q h = 1428.
```

Use the P–X and Q–X edge handshakes and Σ_Q N=2. For each H station let l=max(0,k−7). Its matched neighborhood gives at least l triangles internal to H through that station. Thus Σl≤3T_H. Each H triangle contains at most one P, so Σ_P l≤T_H. At most one H triangle can use the sole Q–Q edge (adjacent vertices have only one common neighbor), so Σ_Q l≤T_H+1. The last two rows enclose M_X in its independently regenerated spectral interval.

Each supplied integer functional has nonpositive value at every allowed row, nonnegative multipliers on the oriented lower-bound constraints, and positive value on the required right side. Therefore every one of the nineteen systems is impossible, proving the claimed zero-neighbor exclusion.

Reproduce with `python3 -I -B verify.py /path/to/2026-12-26-all-minus4-six-at-least33`. Only the standard library and the unchanged upstream verify.py are needed. No optimizer is used for verification.

Independent cold replay checked every spectral layer and all 19 strict systems, 2,080 columns, minimum strict margin 40. The generalized floor 44 instead of 46 gives the same exact three edge caps 102,109,113, so all replayed columns and prices are unchanged.
