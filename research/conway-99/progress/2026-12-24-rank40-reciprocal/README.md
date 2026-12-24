# Signed reciprocal kernels at 020 and 022, and the 21 exact 026 directions in rank 40

Zhang, Yongxian

Throughout Seidel rank 40 there are **no shell-absence hypotheses** in the following inequalities. Use E8,E7,E5 for actual 018 pair counts of the indicated absolute angle, and L20,L22,L26 for the associated unoriented physical axis populations. Write A=W(16,20,36), B=W(20,26,26), C=W(16,26,30), Y=W(22,24,26), W=W(16,22,34) for actual boxes with those three costs. The first two rows couple established real inventories with a **negative** coefficient on the native 028 boxes:
    
    E8² ≤ L20 (53 E8 − 6 T0 + 2 B + 7 A),
    E7² ≤ L22 (31 E7 − 52 U0/5 + 26 Y/15 + 28 W/5).
    
At a physical 026 there are never more than **21** splittings, falling to **7** if raw 016 is absent. More quantitatively,
    
    C ≥ max(0, 2 E5 − 14 L26, 4 E5 − 42 L26),    C ≤ 2 E5;
    B ≤ 2 E5,   Y ≤ 4 E5.

The B and Y appearing here are precisely those in the first two inequalities. These are graph-wide necessary prices, not a proof of nonexistence.

**Finite setup.** Fix an orientation of q, write its actual unordered 018 splittings q/2±t, and use the established nonsplit four-space model and half-vector convention of [the 8/12 capacity lemma](https://github.com/mxym/math/commit/c6cf7da13fa897257b6c127793aca56c14ed09ae). The angle-nine and angle-eleven exclusions are unconditional. Products of endpoints from different splittings are q²/4±t·t', none corresponding to equal or opposite endpoint lines. For q²=20, t²=13, yielding t·t' in {0,±1,±2,±3,±5}. For q²=22 use w=2t: w²=50, w·w' in {±2,±6,±10,±18}. For q²=26 again w=2t, w²=46 and w·w' in {±2,±6,±14}. These lists follow directly from the maximum absolute endpoint product 10, forbidden 9, and integrality of the endpoint products. The complementary axes t±t' specify the actual boxes and their costs; no auxiliary count of arbitrary residues is substituted.

**Signed kernels.** In the 020 and 022 cases orient every actual center to a chosen representative of its projected norm on its projective ray in q-perp. There are 28 possible rays in each case. Write P for a symmetric signed matrix on these representatives, diagonal zero. On an off-diagonal pair with finite product ±d (d=1,2,3), its entry is ±p_d; product zero gives zero. At 020 take p=(1,1/2,1/3), at 022 take p=(-1/6,1/15,1/10). Then K=c I−P is PSD for c=4 or 3/5 respectively. The checker constructs the two entire matrices over diag(1,1,1,3), checks exact matrix annihilators and traces: 6P at 020 has eigenvalues −36,0,10,24 of multiplicities 7,7,6,8; 30P at 022 has −30,−3,18 of multiplicities 7,8,13. The real symmetric spectral theorem suffices. Norm transitivity (Witt extension) lets us fix q; sign changes of representatives conjugate K by a sign matrix.

Fix a physical q, let n be its split count, m_i the real multiplicities over the 28 finite directions and M=sum m_i². The kernel pulled back to actual occurrences, including repeats, is PSD. Take its trace inner product (entrywise summed product) with the actual Gram matrix of the real centers; the result is nonnegative.

For 020, the diagonal of this product contributes 13c per source and within-fiber off-diagonal pairs contribute −c per ordered pair (the only allowed real lift of 13 mod 7 is −1). Different fibers give −1 per normal ordered pair: the reciprocal in P uses the actual signed lift of size 1,2,3. A real zero gives 0, and |5| gives +5/2 since its signed centered residue is of the opposite sign and magnitude 2. Relative to −1 these add 1 or 7/2 per ordered pair. The resulting bound is
    
    n²+3 M ≤ 56 n + 2 B_q + 7 A_q.
    
At 022 the diagonal contributes 50c, same-fiber off-diagonals −6c; for different fibers the ordinary products ±6 and ±10 contribute −1. At ±2 the product is −2/15 (cost Y), and at ±18 it is +9/5 (cost W); relative gains per unordered pair are 26/15 and 28/5. Thus
    
    n²+(13/5)M ≤ (168/5)n + (26/15)Y_q + (28/5)W_q.
    
Over all q the two M sums equal E8+2T0 and E7+4U0 respectively: within-fiber pairs produce the native 028, while each U0 has two 022 axes. Sum and apply real Cauchy across physical q (if there are no axes the result is immediate). If 016 and 026 are both absent the 020 finite point set has no mutually perpendicular members, hence size at most 12 by the exact 28-vertex check. The local row with M≥n²/12 gives n≤44. This cap concerns splittings, not just directions.

**The 026 exact relations.** The 21 projective directions of norm 46 in q-perp are all possible before graph realization. No two actual splittings share a direction: the same-residue product would be 46 mod 7, not any of ±2,±6,±14. Every unordered pair in a selected subset has a well-defined type, completely determined by its absolute centered finite product 0,1,2: the three real absolute doubled-center products are respectively 14,6,2, and the costs are (16,26,30),(20,26,26),(22,24,26). The zero relation on all 21 points has degree four and its edges partition into fourteen triangles, with each point on two triangles. The two nonzero relations have degree eight each. These are direct finite counts in the checker.

If d_i points of the i-th triangle occur at a q, then sum d_i=2n and C_q=sum choose(d_i,2). For d=0,1,2,3 the binomial is ≥d−1 and ≥2d−3. This proves the two lower bounds after summing, including n≤7 if 016 is absent. The degree-four/eight ceilings give the upper rows, with the necessary factor two because each (20,26,26) box is seen by two different 026 axes, whereas C and Y have one. Each physical box is counted in the indicated role only.


Reproduce: `python3 -I verify.py`. Independent exact cold replay: both stated spectra, 21 directions with 14 edge-disjoint triangles, clique size 12, PASS.
