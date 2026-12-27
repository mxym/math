# A uniform actual 024-axis ceiling on the fourth no-125 E=0 faces
Zhang, Yongxian

Assume either rank-38 fourth/no-125 support and the E=0 native-positive-edge face. With the notation of the published [integer phase scan](../2026-12-27-rank38-e0-phase-ranges/), put N equal to native true123 fields and L equal to actual unoriented Fanos. The graph-wide number of unoriented 024 axes is at most 22,242. This is a stock bound, not a new whole-branch exclusion. Every neutral norm-24 field is unit: at a double, shifting by its station, with the reducing sign, gives charge ±1 below its minimum 21.

The 39 positive/26 signed row certificate checks in all 221 coefficients the affine inequality
 G024/2 ≤ 2033576/91 − (7255/182)(3−N) − (451/26)(8−L) + (2227098/37037)E.
One may additionally subtract (223/182)(2772−g) from its right-hand side, with g the count of genuine121s, or keep the other nonnegative terms listed in the certificate. The affine form itself does not assume N≤3 or L≤8: the three displayed offsets can be moved to the other side exactly. On the E=0 face the published phase gives N=0,1,2,3 and L≤8−2N, yielding integer ceilings respectively 22,227;22,232;22,237;22,242. The single certificate does not use a lower bound on D or an assumed U.

To reproduce, use the already-pinned original 221-coordinate loader in the physical-022-stock release. Its `run(paths,encoded)` returns (R,K,so,eq,N,D,o,ar,E,J,L,C,U,g,I,Q). Call the check function below on that tuple. All fractions compare on 221 coordinates; the two boundary offsets are signed affine terms when extrapolated.
