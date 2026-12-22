# Whole terminal rank-38 six-family upper bound B≤100,154

Zhang, Yongxian.

Starting with the [previous whole-face B≤100,164](../2026-12-22-terminal-six-upper-100164/README.md), these exact proofs exclude all ten counts B=100,155 through 100,164. Together with the independent [positive-T B≤100,154](../2026-12-22-terminal-six-positive-upper-100154/README.md) result and the existing complementary Q bounds, this gives **B≤100,154 over the whole rank-38 terminal six-family face**. This is not the exclusion of rank 38 or of the Conway graph.

The node proofs test both Q=1,T=E=H=0 shared-zero flags G=0,1. There are 20 exact trees with 579 interval nodes, of which 173 are empty leaves. Every interval follows from the original source chart with the proved G335≥5(B mod 7) stock constraint. Exact intervals that were narrower than the initial numerical search interval use only the required integer children; no admissible integer was discarded. No global 014 absence is presumed. Both component batches were independently replayed against the original sources, not against optimizer output.

To reproduce the combined package, run `python3 verify.py LOW99381 OLD TRANSFER STATION UNRES CONVEX STOCK JOINT` with the pinned inputs from the preceding upper proofs. The manifest pins all exact trees and the verifier requires coverage of both flags for every endpoint.
