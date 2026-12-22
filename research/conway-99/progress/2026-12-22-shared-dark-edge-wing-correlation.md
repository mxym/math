# The two private wings: exact matching correlation and a 60-site coupled adjacency equation

Zhang, Yongxian.

Scope: the actual same-triangle centered-angle-two adjacent-common-dark model in the final rank-38 palette (no018, no026, no024, no228, no230); no conclusion concerning other angles or overlaps. The necessary pure graph equations below apply whenever the stated two centered fields and labeling hold. The census is normalized at the *original representative* level, not quotienting newly repeated 26-site completions.

## Coverage and census

Use the publicly generated 677 surviving phase/cap representatives (43d18faf248fa07824144e72ece13a39b8d5115f), minus the 225 completely excluded by the public 26-site sweep (50f3739c7ba4573765b55501b6df14626ea06180). Include exactly the source boards of the other 452 in which both basic true236s have two positive edges. The complementary (3,3), (2,3), (3,2) are exhausted at c1fc1129ab0922cabf2ba4470d724d76b21b1238 and 20a5157926389c10aadac78e9d088678a6acd6fd. This is the *full original 26-site board domain* after those representatives and positive-shore type filters, before running any board-specific fractional second-moment analysis. Therefore do not add the board counts here to earlier LP counts as independent exclusions.

S contains the c-rooted star of 15, ten old darks, and w. Let G be its literal adjacency matrix, P,R the old doubled centers oriented so their common dark x,y carry the same signs. Their ordinary inner product is 8. For the private wings A,B,C of c,u,v respectively (each size twelve), P is supported on A,B and six old darks, R on A,C and six old darks. B and C are both disjoint from S. Write s_B=P restricted to B and s_C=R restricted to C, both extended by zero. Then

  K = s_Bᵀ Adj s_C = R_Sᵀ(4P_S+G P_S).

Indeed AdjP=−4P and AdjR=−4R. The restrictions R_B=P_C=0 imply (Adj R_S)_B=−(Adj s_C)_B, and the restriction of the old P equation to S yields the displayed formula. Each private wing is a disjoint matching internally; the two wings match bijectively across, since each vertex in B meets just one C (and vice versa) by the two-walk rule to v (or u). Both sign vectors consist of six +1 and six −1. Thus K is the sum of twelve signed products and belongs to {−12,−8,−4,0,4,8,12}.

Exact frequency on the 452-representative board domain:

K | −4 | 0 | 4 | 8 | 12 | 16 | 20 | 24
---|---:|---:|---:|---:|---:|---:|---:|---:
boards | 437 | 3279 | 6098 | 5701 | 3292 | 1160 | 276 | 35

Total 20,278. The matching alone rules out 1,471 boards (1160+276+35); the K=12 maximum-alignment family has 3,292 boards before other filtering. This cut is not a count of newly excluded *original representatives*. The accompanying standalone script only needs NumPy, not SciPy, a search solver, the prior data shards, or the network. It includes the upstream numbering/board generator, original ordered representatives and exact 225 exclusion list, and binds the stream of ASCII "representative board K\n" by SHA256 6873676255d2224c63e03f92cf316286034ab8149aa15f7fd96564bae83e137d. The four independently segmented raw outputs give the same ordered hash after interleaving them by representative.

## Coupled equations for K=12

Write F for the 60 vertices not in the root triangle or its three wings. F is 8-regular in its induced graph: each site has two neighbors in each of A,B,C and none in the triangle. Every wing site has a single neighbor in each of the other two wings, and its single same-wing mate. Match the B and C seats to their unique neighbors in A for their labels. A site of A with P-sign p has its B partner of sign −p (centered active-site eigen-equation or the known primary two-wing pairing), and analogously for the R-sign and C. A same-wing mate changes its own centered sign. At K=12 every B–C matching edge preserves its two centered signs.

For f∈F let t_f and s_f be (the number of positive B or C neighbors, respectively) minus 1; they are in {−1,0,1}. Let α_f (respectively β_f) be half the sum of the P (respectively R) signs on its two A neighbors. These latter vectors are completely determined by the c-ticket of f. Then

  Adj_F t = α−s,     Adj_F s = β−t.

For proof, write P_A,R_A for the old centers restricted to A, t_F,s_F for the just defined integral vectors extended by zero off F. Via the perfect matches and sign agreements,
  2t_F = Adj s_B + P_A + s_B − s_C,
  2s_F = Adj s_C + R_A + s_C − s_B.
The graph identity Adj²=12I−Adj+2J with balanced signs implies
  2 Adj t_F=12 s_B + Adj P_A − Adj s_C,
  2 Adj s_F=12 s_C + Adj R_A − Adj s_B.
Restriction to F proves both equations. In particular, writing p,r for the vectors of old six dark signs (centered double divided by two there),
  Adj_F((t−s)+(p−r))=−4(p−r),
  (Adj_F+2I)((t+s)+(p+r))=−2(p+r).
These follow by restricting the two original eigen-equations to F: t=−α−Adj_F p−4p, and s=−β−Adj_F r−4r. The first pair of pointwise equations is stronger information than their summed two-wing correlations. The induced far graph and its 49 as-yet-unmarked rows remain unknown; these equations do not by themselves prove the K=12 family empty.

Independent full replay reproduced all 20,278 boards, the exact histogram, 1,471 rejects and the entire ordered SHA256 stream. Standalone [verifier](2026-12-22-shared-dark-edge-wing-correlation.py).
