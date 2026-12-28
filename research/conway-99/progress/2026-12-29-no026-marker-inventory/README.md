# Four joint physical marker bounds in the rank-38 no-026 entrance

Zhang, Yongxian

Suppose an SRG(99,14,1,2) has the rank-38 lattice and no genuine neutral 026. The +018 first entrance may have any number of actual 337, including a positive population. There is no upper cutoff on neutral 020 and no restriction to the much smaller no-337 face.

Write L_s for the number of **unoriented genuine neutral axes** of squared norm s, A for true positive-charge 125, G226 and G230 for positive-charge-two fields of the indicated norms. In the whole entrance one must have simultaneously

    L20 + G230 >= 4
    L20 + L22 + L24 >= 738
    L20 + L24 + A >= 19,128
    L22 + L24 + G226 >= 24.

In particular the support with neither true 020 nor true 230 is impossible, regardless of how many 018 or 337 there are. A disjunction is not an assertion that both families exist. L22 counts neutral axes, not 22-point Hoffman cocliques.

If the number N of unoriented true 018 axes is at most 128, then additionally

    G226 >= 5,407,   A >= 14,915,   L20 >= 3,778,   g121 >= 485.

Here g121 counts positive-charge 121 fields; the final lower bound can be rounded to 486 using the independent evenness of that count. The joint bounds do not establish nonexistence of the entire entrance.

**Raw versus actual.** The 221-coordinate expression for A is 344 U125, not the raw norm-25 shell. Charge zero fields of squared norms 20,22,24 are unit: a coordinate of absolute value at least 2 allows a translate by the signed site column of norm 23 leaving charge one and squared norm at most 19, below its minimum 21. All charge-two norm-26 and norm-30 fields are unit as well. A positive double translates to charge one of norm at most 17. A negative double translates to charge three of norm at most 33; charge three at norm 33 has only negative entries, whereas the translated double at equality becomes +1. Therefore the two raw charge-two shell counts represent the true physical populations in this price.

**Certificate.** Use the original 221-coordinate rank-38 cone and the same signed identities, genuine-pair bounds, projected star and finite Gram rows as [the 337/018 bracket](../2026-12-29-no026-337-and018-bracket/README.md). The extra optional row is the all-rank coupled true-125 reflection bound 2E125-2A+2Hraw-Jraw <= 4D (Hbad<=12D, upstream commit 86f370d). D is the unoriented ordinary 016 count, J the native charge-two norm-22 parameter. The four unrestricted prices cover D=0..141, J=0..42; the four conditional prices cover D=0..141, J=0..1, using the bracket's J<=1 when N<=128. No integer list or floating-point optimum substitutes for an exact price. The verifier reconstructs the coordinate vectors, distinguishes signed equalities from nonnegative inequalities, and checks every component of each weighted identity and its rational-to-integer rounding.

From a checkout run python3 -IB verify.py. Alternatively pass paths to the upstream atlas zip, base price verifier, stock verifier, station tarball, and complete337flags/flags.py in that order. No external solver or package is required.
