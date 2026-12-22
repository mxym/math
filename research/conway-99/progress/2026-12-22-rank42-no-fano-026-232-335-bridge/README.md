# Physical 026-line incidence, 232/335 outer moments and the four-335 exchange

Zhang, Yongxian

In the rank-42 no-Fano terminal palette with selected support contained in {026,125,230}, let χ be the orientation of signed anisotropic residues used in 4056c855 and 73325342 (axes positive, diagonals negative on both the norm-three and norm-six circles). This note provides a bridge to the actually selected 026 markings. Outside the last section the identities hold for every M on this face, not just M51.

**Two scalar and two mixed moments.** Write σ_at for the χ-signed number of all oriented physical fields of charge a and norm t, S_at for the χ-signed sum of their centered vectors b+(a/9)1, T_at for their χ-signed traceless quadratic tensors. The scalar signed-inventory matrix in 73325342, which does not use the M51 census in deriving its homogeneous rows, gives σ232=σ335=0. Evaluate the same rank-48 weight-26 identity on a quadratic zonal harmonic whose entire test direction is auxiliary. After signed rotation averaging the unshifted lattice with test (1,2,3,1) yields −σ026+10σ335=0. The shifted lattice for (−2,0,0,0) with test (0,0,1,0) yields −σ026−σ232−σ335−2σ444=0. Thus all four masses vanish. The mixed rows verified in four335.md give S232=5S444 and S335=3S444. Zero signed mass makes these three sums uncentered as well. See 4056c855 for the rank-48 gluing and graph eigenspace construction.

**Exact uncentered moment identity.** Let L be the sum of χuuᵀ over the antipodal *lines* of genuine 026s (choose either orientation u on each line). The 026s are signed-unit: a ±2 or larger entry would produce charge-one cost at most 21 by adding or subtracting its station mark; those costs are excluded. Equal norm26 and charge zero then mean thirteen positive and thirteen negative entries. Write X,Y,D for the sums of χbbᵀ on all raw232, genuine335, and raw444, respectively, with no antipodal division for positive charge. Full graph-quadratic rows from 4056c855 and 73325342 give T026+2T335=0 and T232−T335+2T444=0. Each trace correction now vanishes separately, because each shell has zero signed mass. Writing J(S)=S1ᵀ+1Sᵀ, the first row divided by two is L+Y+J(S444)=0; the other row is X−Y+2D+J(S444)=0 since (2/9)5−(3/9)3+2(4/9)=1. Hence

    L = X − 2Y + 2D.

In particular the physical binary station-by-station Gram of the 026-line supports equals the Gram of the odd-coordinate supports of **all** raw232s. Signs disappear modulo two, and any −2 in a raw232 is not in that binary support.

**Only for an M51 inventory with precisely four 335s.** Order the fields as h0,h1 on the axial antipodal pair and h2,h3 on the diagonal antipodal pair. The first-moment theorem in four335.md gives h0+h1=h2+h3=:H and S444=0. Set d=h0−h2 and e=h0−h3. Expressing the fields as H/2 ± (d+e)/2 or H/2 ± (e−d)/2 gives the uncentered 335 moment Y=deᵀ+edᵀ. Thus

    L = −deᵀ − edᵀ.

Every site belongs to an even number of 026-line supports. For two sites x,y the parity of the number of such supports containing both is d(x)e(y)+e(x)d(y) modulo two. For an eligible coclique C let c=−1_C. Every 026 satisfies u·c=0 or ±7 (the neutral residue pairing with this native vector vanishes modulo seven and both shores have size thirteen). Every h_i·c is 5 or 12, by the quota and absence of charge-one costs at or below 19. Since the two pair sums agree, at least one of d·c and e·c is zero. Contracting the identity along c twice, as many axial 026 lines as diagonal ones have nonzero product with this C.

**Physical histograms by two elementary checks.** The three possible Gram patterns of four335.md determine the cross-difference squared norms {22,46}, {32,36}, or {22,32}. Each signed-unit field has just one positive site. The coordinate four-tuples at positive sites therefore correspond to partitions of the four names (each appears as positive once) and obey h0+h1=h2+h3; quotient by exchanging names in either pair and swapping the two pairs. At an ordinary site the tuple is all zero, all −1, or contains one −1 in each pair. Once the positive tuples are chosen, the given antipodal product determines the count of all-four-negative sites, and each cross product determines one of the four remaining two-negative cell sizes. This gives exactly twelve nonnegative physical histograms per Gram pattern.

1. A neutral d or e of norm 22 or 32 cannot contain ±2: the corresponding signed station translation yields charge-one norm 17 or 27, forbidden on this palette.
2. If q sites have H=−2, every neighborhood has H sum at least −14−q, whereas (AH)(x)=−12−4H(x). Thus q≥4 max H−2.

These filters leave six histograms in each case (eighteen in all). The binary values (d(x),e(x)) observed in each of those eighteen have at least two distinct nonzero values; consequently the displayed binary Gram has rank exactly two. This is a necessary joint 026/335 incidence law, not a simultaneous realization, not an exclusion of the eighteen, and not an exclusion of M51.

Run `python mixed.py` and `python verify.py` in this directory. Both use only the Python standard library.
