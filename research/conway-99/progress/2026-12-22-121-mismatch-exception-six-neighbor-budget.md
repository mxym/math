# Individual projections and sharp dark budget at a mismatched exceptional wing gate

In an SRG(99,14,1,2), consider two unit121 marks on edges pq,pr of a triangle, with equal centered common-wing phase and disjoint signed dark cycles C,D. Write X,Y,Z for the three exclusive 12-seat wings, F for the 60 vertices outside the triangle and wings. Label Y_i and Z_k by the signs i,k=±1 of their own X matching parents. These are *raw signs*, not vertex indices. On X use the common centered sign s_X, taking values ±1 there and zero elsewhere. On Y and Z use vectors s_Y(Y_i)=−i and s_Z(Z_k)=−k, zero elsewhere. The two neighbors of each F vertex in each wing give its signed half-sums x,y,r: here (As_X,As_Y,As_Z)=(2x,2y,2r). Each wing is internally matched with opposite signs, and each pair of distinct wings induces a matching.

Let Y_i be in a mismatched Y–Z edge, so its partner is Z_{−i}. Its mate in its own wing is Y_{−i}; let k′ be the raw Z sign of that mate's Y–Z partner, and b=[k′=i], i.e. the own-wing mate also lies in a mismatched Y–Z edge. This is meaningful for every j, not just j=1. The ten F neighbors of Y_i obey

    Σ x = i,     Σ y = −5i,     Σ r = (i+k′)/2 = i b.

Proof: each of the three wing vectors has zero sum, so A²s=12s−As. At Y_i the three As values are i,i,i (the X parent, own Y mate and mismatched Z neighbor, respectively). The only near neighbors of Y_i are q, X_i, its own mate Y_{−i}, and its partner Z_{−i}. The three As values at q vanish; at these other three sites they are, in this order,

    X_i       (−i, −i, −i)
    Y_{−i}    (−i, −i, −k′)
    Z_{−i}    (−i, −i, −i).

For example the first entry at Z_{−i} is the raw sign of its X parent, the second is its Y partner’s signed weight, and its Z mate supplies the third. Subtract from the three A²s values −i,−13i,−i and divide by two. Swapping Y,Z gives the symmetric result for Z_k on a mismatched edge: Σx=k, Σr=−5k, Σy=k b_Z.

Now suppose Y_i is a *passive exception of D*: it sees two darks D_{−i} and one D_i, in addition to its single active C_i dark h. Assume all dark–dark cross edges are like-signed (proved for this configuration in 1c6b785e); let k be the number of crosses at h. Then

    k+b ≤ 1.

Moreover, outside these four dark neighbors Y_i has precisely six F neighbors. None can touch D_{−i}, and their total number of D_i neighbors, counting incidences, is exactly **1−k−b**. If k=1, then its same-wing mate is not mismatched and all six are entirely D-blind. If k=2 no such gate exists. The dual statement applies to passive C exceptions on Z. These conclusions hold for every j.

Indeed orient the D marking so D_{−i} are its three isolated positives. The passive exceptional Y_i is neutral and sees two positives. The equality case of A² in 2026-12-20-cost21-six-exceptional-dark-witnesses.md implies that every neighbor outside its negative set has no positive neighbor. Every remaining F site is D-neutral. At such a site v, the centered D-eigenrow gives d(D_+)-d(D_−)=−x(v)−r(v). Therefore its number of D_i neighbors is −i(x+r), a nonnegative integer. At a D dark of sign t, x=r=−t; the three D darks adjacent to Y_i contribute 2i to Σ(x+r). At the remaining dark h∈C_i, D is neutral and has signed D-neighbor sum i k, so x+r=−i k there. Subtracting i(2−k) from the full i(1+b) and then multiplying by −i proves the exact budget. There is no finite-field rank or absent-shell hypothesis; this is a local necessary restriction, not an exclusion of the same-phase family.
Independent algebraic check: the three near-neighbor subtraction totals give (i,−5i,ib), and the four named dark incidences consume i(2−k) in x+r. Nonnegativity yields k+b≤1 and the asserted exact remaining count.
