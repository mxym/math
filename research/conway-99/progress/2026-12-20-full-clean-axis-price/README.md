# The full 57-unit clean-axis tax

Research progress, 2026-12-20. Zhang, Yongxian.

This strengthens the [earlier α=26 theorem](../2026-12-20-clean-axis-uniform-price/README.md) at arbitrary U,V and symmetry. Retain its notation, eligible 2V sides and bad-cap reorientations. Let l_e be the true paired-flag loss below φ(d_e) as in the [five-V note](../2026-12-20-endpoint-five-v/README.md). For d_e≥3 the published capacity at that edge was exactly four times floor(d_e/2) flags, twice the maximum matching at either end. At a given root/sign let t be the number of its d incident U faces that have no mate pair there. If its axis has h one-flip reversals and i switched-blue U incidences on that sign then t=h+i; zero cells and preserved one-flips give *pairs*, not unpaired occurrences. Thus for this endpoint alone the unused flag capacity on a d≥3 side equals 2 floor(t/2); the two endpoint losses add.

There is one possible overlap with the 228 bad-cap fee: an overfull whisker with t≥2 at the endpoint of an eligible 2V side. For every locally clean axis reserve two flag units at its opposite whisker sign (the sign with two blue U and zero V) when d≥3. An actual bad eligible side requires at most one such reservation or, in the case d=2, a flag loss already separate from the d≥3 calculation. All eligible 2V lines have distinct physical triangles. Define L_x as the sum over signs with d≥3 of
    2 floor(t/2) − 2 [this is the U whisker of a locally clean axis].
This is nonnegative at each sign. After preserving the preceding bad-cap and double-nonlive-diagonal charges, the extra remaining usable slack is at least 114ΣL_x. Simultaneously canonicalizing a bad opposite-preserved cap axis does not change this free budget: on that b=0,h=0,z=0 axis both original d=2 sides are fully paired, and the reoriented d=4 side is still fully paired, t=0; other axes' U sign counts and pair status do not change. Thus it is legitimate to compute m'_x and L_x on the reoriented local diagram.

**Full local inequality.** For every admitted support point,
    m'_x+114L_x+57K_x−114N_x ≥57v_x.
Here K_x is the actual number of blue edges/corners with both unsigned ends locally clean, and N_x counts signed 2V sides with positive V on the opposite sign. At v=0 this is just the previous m'_x≥0 with L_x≥0. The proof for v>0 is a finite exact integer certificate on the seven axes, implemented in two short dependency-free files.

1. For each possible axis list (b,z,h,p) of blues, zeros, one-flip reversals and preservations, b+z+h+p≤6 since there are only six other axes; skip the known odd double-unit obstruction b+2z+h=1,p=0. The U signs are 2z+h+i+2j and 2z+h+b−i+2(p−j), V signs b−i,i, unpaired U multiplicities h+i,h+b−i. Enumerate 0≤i≤b and 0≤j≤p. Minimize −57 Σφ(d)+114L+114(c−N) on this axis (c=1 just for b=2,i=0 or 2). Perform seven additive DP steps over the totals of b,z,h,p. Retain totals (2v,2z,o,o), r=4z+2o; any physical root is represented. For an initial lower bound use E_x≥0 and K_x≥2c_x−v_x. This gives (292−114)v+198r−1128 plus the DP cost. The precise small table uses only 441 physically-indexed (v,r) classes with a nonempty relaxed row. Of these 47 have a negative relaxed lower bound, as printed and compared by the two scripts.
2. At those 47, enumerate the actual blue/zero/one support-pair graph (one incompatible cell cannot be selected twice), preserving labels up to coordinate permutation only. Count the actual E_x. Choose all one-flip orientations and enumerate split counts on each axis, again keeping K≥2c−v provisionally. Only ten bins fail this intermediate relaxation. For them retain the actual clean-axis mask and set K equal to the number of chosen blue cells with both endpoints in that mask. The exact minima of the proposed left minus right are:
    (v,r) = (5,0):17, (5,2):101, (6,0):54, (8,0):182, (9,0):189,
             (10,0):82, (11,0):317, (12,0):324, (13,0):559, (14,0):566.
Here a minimization over independent axis splits is still conservative for a graph. These numbers verify every remaining case. Empty actual bins need not provide a minimum. It matters not to rely solely on the 2c−v approximation: that approximation alone can be negative at e.g. (6,0).

By the good/bad cap lemma the true global available residual is at least Σ(m'_x+114L_x)+57T, with T≥Σ(K_x−2N_x). Summing the new local inequality hence adds at least 57Σv_x=228V units of 1/168 to the original uniform joint-price bound. Its sharpened form is
    14h_cov+56δ+205V−94σ ≤ 14B.
This supersedes the coefficient 292 on the earlier 21-scale (equivalently the new 21-scale coefficient would be 307.5). It is not additive with other prices already using these same cap receipts. It does not by itself exclude n3=1641 or establish nonexistence.

Reproduction: g++ -O2 -std=c++17 clean57_domain.cpp -o clean57_domain && python3 clean57_exact.py ./clean57_domain. The Python can also be run against the printed, asserted 47-bin list when only a Python interpreter is available; the C++ independently generates the list.

## Endpoint arithmetic

Use `python3 endpoint.py` to impose this price on the same integer source-account domain as the earlier endpoint check, with V≥6 already proved at n=1641. This leaves 118 (g,V) pairs and 68,558 source-account rows. The minima of V at g=50,…,58 are 51,37,32,28,24,19,15,10,6. At g=58 there are two rows with V=6 and two with V=7; all other V are excluded in that g class. The unconditional lower bound on n is still 1641.

**Further reduction.** The [separate six-face proof](../2026-12-20-endpoint-six-v/README.md) removes the V=6 pair and its two rows, leaving 117 parameter pairs and 68,556 source-account rows before other subsequent constraints. Thus the least remaining V is 7, not a claim that V=7 occurs.
