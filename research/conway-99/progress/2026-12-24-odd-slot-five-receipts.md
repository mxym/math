# Odd sums force mate-slot outputs and sharpen the repeat-forest ledger

Zhang, Yongxian. Partial research. The slot projection argument below needs no rank assumption; in particular the rank-38 discriminant calculation is not needed for the inequalities.

Use the [root and four-set projection](2026-12-24-rank38-337-rooted-560-theta.md) (also constructed in 1dc6b5c8). Write s=(q,Q), s*=(q,M), where M is the set of matching mates of the four independent zeros Q in N(q). Write T for the other six. Each actual 337 in the slot is b_i=z_i+ell_Q-1/3, with z_i^2=31/2. Its far coordinates are b_i+1/2+alpha_a+alpha_b at parents a,b, where alpha is 1/8,-1/8,-1/4 on Q,M,T. Distances r_ij=||b_i-b_j||^2/2 use this exact common slot. The fractional remote vector beta_Q satisfies 3 beta_Q=beta_M and has order eight. In a Q or M class the exact converse between a residual vector and an integral charge-three field with this boundary gives norm at least 27/2, with equality exactly for the actual single-positive 335s. Norm 31/2 is precisely an eligible 337. The facts apply even when the mate slot has no 337 of its own.

**Integer inequalities and completion.** Let T0=sum t_i for any integral t_i. Then
\[
\left\|\sum_i t_i z_i\right\|^2=(31/2)T0^2-2\sum_{i<j}t_i t_j r_{ij}.
\]
If T0 is odd choose the sign so its residue modulo eight becomes 1 or 3, hence the signed sum lies in the Q or M coset. Thus
\[
\sum_{i<j}t_i t_j r_{ij}\le (31T0^2-27)/4.
\]
Equality emits an actual 335 in the chosen slot, one less an actual 337. In particular if T0=1 this is the constant upper bound 1 for *all* integral affine tests. If the original slot contains 337 but no 335 the bound is zero, with equality exactly when the integer affine combination of the fields is again a real 337 in this slot. Its 337s are the closest points in this lattice translate (the corresponding Delaunay set); there is no Hilbert-basis truncation in the assertion. For example r_ac<=r_ab+r_bc+1, with the one-unit gain forcing a 335. In the equality r_ac=r_ab+r_bc the fourth corner a+c-b is a genuine 337. For all-positive odd n the formula bounds the ordinary sum of the pair distances, not their signed sum.

**Five physical sources.** For five 337 fields in s let S5=sum_{i<j} r_ij. Negate their residual sum, which belongs to the mate coset since -5=3 mod 8. Its charge-three lift is explicitly
\[
W=C_5-\sum_{i=1}^{5}b_i,\qquad C_5=5\ell_Q+\ell_M-2\mathbf1.
\]
The fixed field C5 equals 6 at q and -1,-5,-6 at Q,M,T; on remote QQ,QM,QT,MM,MT,TT it equals respectively -4,-3,-2,-2,-1,0. This follows directly from the two parent constants above. The mate boundary of W is q=1, M=0, Q and T=-1. Its cost is
\[
 W^2=35+2(187-S5),\quad S5\le187,\qquad
187-S5=\sum_{x\ne q}W_x(W_x+1)/2 .
\]
The equality formula counts all sites, near entries having zero summands. Write m_x for the number of the five inputs with remote secondary positive x. At such x, W_x<=C5(x)+5-2m_x. Put k_x=max(0,2m_x-5-C5(x)). At least k_x(k_x-1)/2 units of budget are spent at x itself when k_x>=2. Further, let nu_x be the number of its two parents not in M, which have W=-1. Since x is not adjacent to q, if W_x<=-k_x its equation (A+4I)W=-6·1 requires total positive mass on the remote neighbors of x at least 4k_x-6+nu_x. Every unit of such positive mass spends at least one unit of budget in addition to those at the forced negative sites. Consequently
\[
187-S5\ \ge\ \sum_{x:k_x\ge2}\binom{k_x}{2}
+\max\bigl(\{0\}\cup\{4k_x-6+\nu_x:k_x\ge2\}\bigr).
\]
The two parts are disjoint. The maximum, not the sum, is taken for positive mass: common positive neighbors can be used by several x.

**Consequences on the actual forest.** Use exactly the private-component representatives of [the joint repeat and component theorem](2026-12-24-joint-repeat-component-price.md) with short radius at most 19. Let V_j count the actual nonempty 337 slots for which d_s+c_s=j in that construction. At a V5 slot choose five actual fields with two designated near pairs of radii a,b and all other eight distances >=20 as in that theorem. At a V6 slot select both ends of each of its three repeated edges (three distinct repeat classes); deleting either end of one pair gives five sources with the other two near pairs and the eight cross distances >=20. Repeat radii are all at least ten. Thus S5>=160+a+b>=180 and the available deficit 187-S5 is at most 7. In particular a+b<=27 instead of 30. The same test holds for each two of three repeats at V6. Retain the old six-field total, so the three near radii there still sum to at most 36.

For reference, in the order QQ,QM,QT,MM,MT,TT the pairs (C5,nu) are (-4,2),(-3,1),(-2,2),(-2,0),(-1,1),(0,2). For k>=3 even the weakest debit is binom(3,2)+6=9, impossible. The following table is for each secondary root x, with its per-root consequences on any such five. A debit of zero below does *not* mean the configuration exists.

| m_x | QQ | QM | QT | MM | MT | TT |
|---|---|---|---|---|---|---|
| 2 | impossible | debit >=4 | 0 | 0 | 0 | 0 |
| 3 | impossible | impossible | impossible | impossible | debit >=4 | 0 |
| >=4 | impossible | impossible | impossible | impossible | impossible | impossible |

Each repeat pair shares its actual secondary positive, so the two repeats have *different* secondary roots. Neither may have two common zero parents (QQ); this latter restriction is symmetric in the two roots of the repeated edge. If a repeated secondary lies in QM, or a secondary used three times lies in MT, then a+b<=23, forcing a radius at most eleven. If both repeat secondaries lie in QM the negative debits are disjoint, so the combined debit is at least 2+3=5; then a+b<=22. These are conditions on real rooted records, not on raw shell vectors.

Let D_r be the physical distinct selected repeated edges of distance r over the full graph. The original short matching is not changed and an edge can be used at most at its two ends. Immediately
\[
 V_6\le2\sum_{r=10}^{12}D_r,\qquad
 V_5+V_6\le2\sum_{r=10}^{13}D_r.
\]
The latter replaces the former upper cutoff 15. Repeats in the payment may be restricted to those not of QQ type at the charged slot. For the slots with a selected five in the just described debit-at-least-four cases one may restrict the selected paying edge to r<=11 (it need not be the edge causing the debit).

**Unpooled opposite-slot receipts.** Freeze one legal five-set per V5 and one legal six-set per V6. Count as separate objects the one five-choice for V5 and the six single deletions for V6. If a+b=27 all eight cross distances are 20 and the output is a genuine 335. If a+b=26 it is a genuine 335 or 337. Within a fixed V6, the six outputs after deletions are different because two corresponding residual sums differ by the difference of the two deleted original fields. No two different original slots can give the same rooted (W,q): its physical zero neighbors are exactly M, from which Q is recovered. The accounting is *not* an injectivity assertion for arbitrary five-tuples in a slot. If J_k counts designated five-choices with a+b>=k, then simultaneously
\[
 J_{27}\le I_{335},\qquad J_{26}\le I_{335}+I_{337}
\]
for the inventories of actual rooted eligible 335 and 337 outputs, respectively. The latter counts at most two eligible positive ends of a true 337; the former counts at most the unique positive end of a 335. A 335 that paid J27 is already counted in J26, never additional stock. In particular every V5 slot either has a short repeated edge r<=12 or spends a genuine opposite-slot 335/337 invoice. These new necessary conditions are meant to be imposed jointly on the same selected forest. They are not yet an upper bound strong enough to exclude all rank 38.