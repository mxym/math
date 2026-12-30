# Dimension-twelve feedback in the kw four-family support

Zhang, Yongxian

In the rank-38 mixed entrance with genuine 018,026,024,230 as its only four marker families (kw), write J for the number of original-native Hoffman 22-cocliques, N for genuine 018 axes, and T for genuine 026 axes (unoriented). Then **J≥15, N≤2,720, T≥54,724**. These are necessary bounds; kw itself is not excluded.

The prior [018 frame result](../2026-12-30-kw-018-span-lower/README.md) gives J≥14 on all of kw. The [fourteen-set theorem](../2026-12-30-native-fourteen-span-twelve/README.md) now gives native centered span at least twelve. Genuine 226 is absent, so every genuine 018 is orthogonal to that span. The real 018 space has dimension at most 44−12=32, and at least 27 by the earlier result. The same exact finite-sphere test matrices and Gegenbauer kernels therefore apply with dimension 32, distinguishing collinear residues without identifying different physical axes.

Use the original kw account, including the physical 024 ruling faces, unchanged. At d=32 the native finite kernel 1 times the degree-one real harmonic and the constant finite kernel times the degree-two harmonic suffice in each of our three certificates. The verifier reconstructs all rows and checks, with signed rational coefficients only on equalities, literal identities in all 221 original coordinates. The unrounded lower bounds on J, −N and T are respectively >14.2659, >−2720.936 and >54723.095. Their three supports have 179, 176 and 179 terms. No new integrality assumption beyond the actual counts is made; the new J lower bound is not used to prove itself.

Run `python3 -IBu verify.py` in the project, or pass the six standard paths: original atlas ZIP, base.py, stock.py, mixed-upper-envelope verify.py, station tarball, complete flags.py. The published finite.py of the linked 018 frame package is also used from its sibling directory. Only the Python standard library is required.
