# The seven-full-C-triangle population is impossible

Zhang, Yongxian

In the [single-native Hoffman setting](../2026-12-30-j1-full-C-triangle/), rank 38 with genuine 018, no ordinary 016 nor genuine 020,024,026,226, and exactly one native Hoffman coclique C, **there are at least 1094 genuine 121 fields and at least eight fully occupied C triangles**. This eliminates the entire seven-full-triangle case, not all J=1. A full triangle here has all three edges occupied by a reflected pair of genuine 121s.

Let g count the positive-charge genuine 121s, N the unoriented genuine 018 lines, F the Fano lines, H=C028/2 and Z=C042/2 the unoriented native raw norm-28 and norm-42 lines, S0=C123−99, and S=344(W123−C123)−14F the nonnative genuine positive-charge 123 stock. Set M=G333, B=G230, E=G228 and L to the number of unoriented genuine 022 lines (each neutral norm-22 field is unit). M is the positive-charge part of the charge-three minimum mass shell, hence unit. B and E are nonnegative integer positive-charge shell counts; at these norms a positive double would correct below 21, and a negative double corrects to below 33 or to mass equality with a positive value at that same station. Raw neutral 026 is never presumed empty.

Here is a useful original 221-coordinate identity, valid without assuming g=1092 anywhere on this J=1 face:
~~~
196Z = 9905795 + 591M + 180B − 655L − 1413E
       + 5739(N−2042) + 943(g−1092) − 981(S−180)
       − 52578S0 − 17199(C339−253) + 9751(H−362) + 15904F.
~~~
Its full vector identity is checked before imposing the three missing neutral shells and the genuine-026 equality. These short neutral shells are genuinely unit (a double in any would correct below 21). Thus the right side is a multiple of 196, not merely a real number compatible with Z. No saturation flag census or large congruence basis is required.

It suffices to exclude g=1092 by the preceding full-triangle exclusion and the evenness of g. At that value the [native bank prices](../2026-12-30-j1-seven-native-bank/) give F=S0=0, H=362, C339=253, and N=2041 or 2042. The following ceilings and floors are applied to the *whole* verified rational price, never to its coefficients separately.

* N=2041 forces 177≤S≤176.
* At N=2042 one has 179≤S≤180 and 0≤E≤1. If S=179, then 334≤M≤333.
* For N=2042,S=180 one has 334≤M≤336, 30288≤B≤30293, and 9959≤L≤9960. There are 72 quadruples (M,B,L,E). For **every one**, 9905795+591M+180B−655L−1413E is nonzero modulo 196, contradicting integer Z.

Therefore g≥1094. The actual count of fully occupied C triangles is at least g/2−539 by the published incidence theorem, hence at least eight. Individual census values above are conditions on a population shown impossible, not claims about every surviving graph.

Reproduction: run python3 -IB verify.py using the same six optional split-checkout inputs as the native-bank paper. The verifier reconstructs the original chart, checks all 13 rational identities coefficient by coefficient with nonnegative inequality multipliers, checks the above affine identity in all 221 coordinates, and tests all 72 small integer records. No LP solver is required.
