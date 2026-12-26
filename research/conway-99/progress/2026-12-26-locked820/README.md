# Two wing matchings strengthen the locked-edge deficit from 750 to 820

Zhang, Yongxian

In the rank-38 fourth no-125 entry let s_x=70−d_x and ell_ab=20−r_ab be the true-016 triple-packing deficits, S=sum s_x=6930−16D. At **any** actual edge pq with unique cap c write s=(s_p+s_q)/2, a0=ell_pq and b0=(ell_pc+ell_qc)/2. Then
```
S ≥ 18s − 4a0 + b0/2 − 90.
```
The physical inequality uses only the corresponding 016 packing and paired-tip parity, so can be applied without any illumination premise. In particular if pq is completely locked (the supporting 016s at p,q are exactly the same d≤20), then S≥820+14(20−d). Therefore at D≥382 no locked edge exists.

**Certificate.** Adopt the [published triangle partition](https://github.com/mxym/math/commit/d8af5c47af2f08891b078eee1e92353bba8c3058): 12 private wings at each of p,q,c and 60 far sites. The mean deficits u on the combined two p/q wings, v on the c wings, r on the far sites give S=2s+t+24u+12v+60r, t=s_c. The variables are averages, with no symmetry/equitability assumption. To avoid overloading a,b the code calls the two actual triangle edge quantities al,bt; the other variable names are exactly as in the cited report. Use its five edge-sum identities, with the first two changed only in constants as in the [arbitrary-edge extension](https://github.com/mxym/math/commit/beaeef356f99a4137536b75961f1d0dc33c16527); retain its u≥w, 2u≥2w+a, t≥3bt/2, 6C+24X−4r≥−4. The exact spoke identity gives w=(4s−al−bt)/12. The sums on the three non-root triangle classes and all these inequalities remain valid for an arbitrary edge.

A private wing of p or q has exactly 14 tips: its root (label 0), the unique mating partner of that root in the wing’s own link (1), the unique neighbor in the other p/q wing (2), the unique in the c wing (3), and ten far tips (4). At a c-wing vertex the labels have the same meanings except that 2 is its p-wing neighbor and 3 its q-wing neighbor. In either case 0 and 1 are paired, leaving exactly two possible colored mate patterns: 2 pairs with 3, or each pairs with a distinct 4. There are 12 possible unordered triple colors over both patterns. At either wing group take its actual relative frequencies of the two patterns. Each actual missing transversal triple is counted once and charged by its colors, with no color exceeding its full supply at that actual star. The average number of missing triples is 4u or 4v. The average incidences at each tip group equal three times the corresponding summed edge deficit. Run `python3 -IB verify.py`: it enumerates the two translated actual-star patterns and checks a rational weighted sum of core equations, 24 color capacities, and nonnegative coordinates. Explicit residuals are nonnegative; the constant is −90. No optimization is used.

For a lock, s=70−d, al=20−d, bt=20 (the cap cannot belong to any source through the two adjacent opposite-sign points). Substitute. More generally, suppose a native Y with a positive edge pq is paired under the actual involution Y'=d_p+d_q−Y with one dark and one illuminated field. The [single-illumination theorem](https://github.com/mxym/math/commit/beaeef356f99a4137536b75961f1d0dc33c16527) at D≥375 says that there is at most one illuminated Y and its unique site x has exactly two incident 016s. Since the bright Y has projection −P_W d_x and its mate is dark, every actual f satisfies f(p)+f(q)+f(x)=0. If x=p or q, any source through x makes this impossible; so x differs from both. All but the two axes through x either contain both p,q with opposite signs or neither. Each through x contains exactly one of p,q. Thus with r0=r_pq,
```
d_p+d_q=2r0+2,  s=69−r0,  al=20−r0.
```
Common sources at both endpoints never contain c, so r_pc+r_qc≤2 and bt≥19. The arbitrary-edge bound gives S≥1081.5−14r0≥801.5, hence S≥802. If both positive-edge mates are dark, their sum shows the edge is locked and S≥820. Use the [fixed-point-free positive-edge reflection](https://github.com/mxym/math/commit/d1a977a99afe8c87a69ca82f15ab65d2bb0b5813); a native true 123 has at most one positive edge.

**Consequences.** At D≥384, S≤786, so all native true 123s have independent positive shores even if the unique allowed bright field exists. At D=382,383 there is no dark/dark positive-edge pair. All positive-edge fields, if any, form the one pair containing the unique bright field. In the N=4 layer this leaves at least two independently positive, dark fields. In the D≥384 portion at least three of the four are both dark and independently positive. We do not conclude the N=4 layer is impossible.


Independent cold replay passed all wing matching color capacities and residual coefficient checks, yielding the stated arbitrary-edge inequality and both exact consequences.
