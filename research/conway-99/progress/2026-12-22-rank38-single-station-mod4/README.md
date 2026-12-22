# Single-station mod-four conservation law for rank 38
Zhang, Yongxian.
 
In the original rank-38 station chart put T=C123−99, Q=99 c(−4,46,−1), and let N_u=344 U_u be ordinary original, oriented unit-shell counts. G123 and G337 in this formula are the ordinary raw graph shell variables. Then
$
G123-G337+1-2Q+3T \equiv N024+2N026+3N121+3N228 \pmod4 .
$
On the terminal six face all four right-hand terms vanish, so G123≡G337−1+2Q+T mod4. Native C014, native C222, T, E, Q, actual shared-zero G, and directed global G014 are unrestricted in this identity. This is a necessary modular law, not an excluded value of B or a nonexistence result.
 
**One extra integer.** Consider ordinary physical graph fields w of charge −4 (so coordinate sum 44), squared norm 46, and w_z=2. Since the sum of w_i(w_i−1) is 2, the entry at z consumes all the excess: z is unique, all other positions are 0 or 1. In fact all 14 neighbors of z are zero, since the eigen-equation has neighbor sum −4(2)−2(−4)=0. Write M for the count of these w with marked z. At each z the native shift 1+d_z has value 4 at z and gives the involution w↦1+d_z−w. Negation and original-site translation preserve the ordinary graph fields (including the original congruence class where present): d_z adds the original one-site station and translation by 1 is the common recentering shifting charge by −9. Consequently the paired field has the original charge and value 2 again. The shift has squared norm 100 and dot 50 with w; hence the norm stays 46 and a fixed point would force 184=100. This proves M/2∈ℤ. Equivalently, the 42 marked far ones are exchanged with the other 42. This argument is at a fixed physical site and does not assume a graph symmetry.
 
In the chart, M=99(344 w(−4,46,2)−343 c(−4,46,2)). This is the original ordinary isotropic-shell incidence rule (native ones included in every extension; the factor 344 on the averaged W orbits is corrected by −343 times C). The −4-orbit with station value 2 is canonical. In the nonisotropic unit corrections there is no native subtraction: N_u=344 U_u in the standard rank-38 normalization. For the other integer terms use 1,T,Q and half of ordinary nonzero charge-zero raw shell populations: opposite fields pair freely on each such shell, ordinary and native alike. This does not use signed-sector mixing or constrain a particular maximal extension.
 
**Exact proof.** The checker verifies an unconditioned equality of rational vectors in all 21 original coordinates: (G123−G337+1−2Q+3T)/4 equals the 13 terms in coefficients.json plus six raw U-coordinate corrections. The common coefficient denominator is the odd integer 144532179. Multiply by four and reduce in rational numbers with odd denominator. The thirteen integer terms disappear mod4. For each remaining U the multiplier on N is 4 coeff/344=coeff/86, which has odd denominator; their reduced residues in order 018,024,026,121,228,230 are 0,1,2,3,3,0. No geometric inequalities or branch-specific congruences are dependencies.
 
**Replay.** Pass the archived station-atlas.tar.gz from [the pinned rank-38 station atlas](../2026-12-21-rank38-five-support-54/station-atlas.tar.gz), or its stable38.json member, to python3 verify.py. The checker pins the extracted data by SHA256. Its graph/charge switch, normalization and shell-assembly functions are the original low-tail checker definitions; it has no package dependencies.



Run `python3 verify.py station-atlas.tar.gz`. Independent standard-library replay checked the coefficient identity in all 21 coordinates. An earlier, independent 156-coordinate replay agreed on the T=E=0 specialization.
