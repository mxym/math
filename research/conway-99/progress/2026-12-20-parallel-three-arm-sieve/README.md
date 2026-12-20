# Three parallel six-grid lines: exact matching blocks and two complementary arms

Research progress, 2026-12-20. Zhang, Yongxian.

This concerns the remaining three-mark alternative only. Let the three rows of a grid H all be six-grid lines. The 90 other vertices project uniquely to H, splitting into three classes of 30 according to their row. In each class those 30 sites are five anticomplete triangular prisms of six sites; the three sites of a row are attached according to color, with one neighbor from each of the two faces in each prism. An outside vertex of a different class sees precisely one site of each of these five prisms, because its one contact with the corresponding complete 9-grid cannot be on the row. Thus between any two prisms in different classes there is a perfect matching. The full graph is encoded by [75 permutations of six letters](../2026-12-20-parallel-six-grid-roots-block-model.md).

Let D be the 6x6 vertex adjacency of a prism (three named colors, two faces per color), L its block-diagonal sum over five prisms. Let M_AB be the 30x30 matrix of placements of the 25 permutations between A and B, transpose M_BA. Every site of hue u has one neighbor of hue u and two of each other hue in each other class. This follows by counting its common neighbors with the three other-row high vertices: its unique H-projection already supplies the one common neighbor in H for the high site of the same hue; none for either of the other hues. For two different blocks b,d in class B write C=(1_{color(x)=color(y)}). With P_ab the permutation from b to a, set U_A(b,d)=sum_a P_ab^T P_ad, V_A(b,d)=sum_a P_ab^T D P_ad; define the C arm likewise. Counting common neighbors of b,d gives U_A+U_C=2J−C. The cross equation, with b in B and a in A, is sum_c P_ac P_cb=2J−P_ab−D P_ab−P_ab D. These plus the hue quotas are sufficient as well as necessary: insert the 75 blocks next to H and its known fibers; each site has degree 14 and the matrix identity holds on H and on each type of pair (including a single prism, whose quotas are already filled within its prism and high row).

## A joint two-arm interface, before the 25 missing permutations are supplied

For f on the 30 B sites put q_A=M_AB f and q_C=M_CB f. There is no two-step path from A to B through H because outside vertices in these two classes only see different rows of H. Thus the SRG identity in the two block rows is
M_AC q_C=2J f−(L+I)q_A−M_AB Lf,
M_CA q_A=2J f−(L+I)q_C−M_CB Lf.
Equivalently, multiply each equation on the left by M_AB^T or M_CB^T, respectively. The left sides are transposes, even before applying to f. The shared J contribution is 10J in both orientations. Consequently the oriented block identity for all b,d is
V_A(b,d)+U_A(b,d)+U_A(b,d)D
=V_C(b,d)+U_C(b,d)+D U_C(b,d).
Adding its reversed transpose version gives the symmetric form with 2V+2U+DU+UD identical on both arms.

When b=d this says that the multisets of five pulled prism graphs from A and from C have the very same 6x6 adjacency SUM (15 off-diagonal tests). When b and d are distinct, the data (U,V) on the A arm predict both C-arm matrices:
U' = 2J−C−U,
V' = V+2U+DU+UD+C−7J.
Here D C=J since the three neighbors of any prism site have the three different colors. Each entry of (U,V,5J−U−V) counts five blocks where the two letters coincide, are adjacent or are distinct and nonadjacent, and therefore is nonnegative. Applying that necessary test to the predicted opposite arm needs no guesses in C: entrywise
7J−C−2U−DU−UD <= V <= 10J−U−DU−UD.
In particular the off-diagonal test retains which two physical high hues and sites were asked about. Nothing here excludes the parallel triple.

## Scope of current preliminary star census

Across a single five-prism arm opposite one specified prism, there are 60 possible individually pulled labeled prism adjacency graphs (the complements of the 60 unoriented six-cycles), with 15 possible vertical perfect matchings (four possible prism graphs per vertical matching). Ignoring order of the five target prisms, of 7,624,512 multisets exactly 1,670,000 admit a naming of the three vertical twin pairs per prism satisfying 1/2/2 hue quotas on all six named sites. The named twin-multiset test reduces 11,628 possible five-tuples with repetition to 2,279; it is just a two-plus-three meet-in-the-middle of the 3! choices of hue names on each of the five vertical matchings. The 1,670,000 yield 228,725 different 15-entry aggregate K. Matching this K is necessary and does not identify a whole diagram. Approximate numerical positive-semidefinite filtering should not be reported as an exact additional exclusion without integer replay.

## Exact complementary spectral star sieve

For clarity, remove from each class the constants on its five six-point prisms and the two overall centered high-hue contrasts. The residual dimension is 23: intrinsic prism adjacency D has eigenvalues 1 five times (face signs), 0 eight times (even hue contrasts across the five prisms, modulo the two global ones), and -2 ten times (odd centered signed hues). Global hue vectors are indeed a common invariant subspace: the 1/2/2 quota maps each centered high-hue contrast on a whole class to its negative in either other class. The full 69-dimensional residual has only eigenvalues 3 and -4; by its trace -45 their multiplicities are 33 and 36. Hence the matrix on any two classes, compressed to their 46 residual dimensions, has eigenvalues 3^10, -4^13, -2^5, -1^8, 1^10 (complementary compression of the rank-33 projection (A+4I)/7; the omitted 23-dimensional diagonal compression has all eigenvalues strictly between 0 and 1 on the projection scale). In particular both endpoints give positive semidefinite forms after a class is eliminated, of ranks 10 and 13 on the other 23-dimensional class, respectively: for the -4 endpoint eliminate L+4I, and for +3 eliminate 3I−L.

For a single prism b, denote its original vertical twin matching adjacency by T, its intrinsic adjacency by D, the sum of its five pulled twin matchings by V, and the sum of its five pulled prism adjacencies by K. Removing all block constants but temporarily retaining the two global hue modes gives a 25-dimensional class. On the normalized overall hue modes the negative-end Schur form equals 4−1/4=15/4; the positive-end form equals 3−1/3=8/3. Subtract these known modes: their diagonal block on b is one fifth the local even centered color projection, (I+T)/2−J/6. On sum-zero six-vectors use D²=2J+I−D−T, (4I+D)^−1=(10I−3D+D²)/40 and (3I−D)^−1=(10I+4D+D²)/30. It follows that both following integer forms must be positive semidefinite on those five dimensions:

G_-=90I+40D+4K+V−15T,    G_+=27I−30D−3K+V−8T.

These are exactly 40 and 30 times the single-block diagonal of the two Schur complements, up to multiples of J which vanish on the chosen subspace. The included integer replay restricts each to the basis e_i−e_5. All entries then have absolute value at most 210 (also asserted), so the intermediate integer operations are bounded: the spectral radius is at most 1050, and the unsigned Newton terms for the first five elementary coefficients of the characteristic polynomial are below 5·2^5·1050^5 < 2^63. A real symmetric matrix is PSD iff all elementary coefficients of det(xI+S) are nonnegative, since its roots are all real. No numerical eigenvalue classification is needed.

Of the 1,670,000 integer color-feasible stars, 433,357 fail G_- only, 5,758 fail G_+ only, and 9,488 fail both. This leaves 1,221,397 star multisets, with 137,688 distinct K. These are local star multisets with an unnamed five-block arm; they are not full configurations, and existence is unresolved. Replay: Python 3 with NumPy (only integer arithmetic), `python3 three-prism-arm-star-sieve.py` from this directory.

