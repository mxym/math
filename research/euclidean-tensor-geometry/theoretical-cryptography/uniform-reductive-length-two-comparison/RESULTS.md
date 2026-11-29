# Exact finite checks and limits

The root-datum replay constructs the actual ambient roots, coroots, and Weyl groups from Cartan matrices. It checks the denominator-two integer identity and sign cancellation over all bit profiles and exact pairs (exhaustive for each stabilizer of size at most 20, seeded samples of 224 pairs per larger stabilizer), and checks preservation of enlarged positive sets in nonclosed cases. Its output is

    ambient A1 roots / Weyl / weighted pairs / detected signs / nonclosed checks: 2 2 4 1 0
    ambient A3 roots / Weyl / weighted pairs / detected signs / nonclosed checks: 12 24 336 40 0
    ambient C2 roots / Weyl / weighted pairs / detected signs / nonclosed checks: 8 8 96 32 2
    ambient G2 roots / Weyl / weighted pairs / detected signs / nonclosed checks: 12 12 48 0 0
    ambient D4 roots / Weyl / weighted pairs / detected signs / nonclosed checks: 24 192 3360 863 0
    ambient F4 roots / Weyl / weighted pairs / detected signs / nonclosed checks: 48 1152 3360 1169 15
    ambient E6 roots / Weyl / weighted pairs / detected signs / nonclosed checks: 72 51840 14112 6139 0

The second replay uses independent actual signed matrices over Z/4, not abstract Tits-cocycle products. In type C2 the toral tester with both coroot coordinates nonzero on the long coroots kills the two displayed positive short-root coroots. Their true commutator over Z/4 has the missing long-root parameter 2; thus the enlargement is substantive, not just an alternative name. It also exhausts all eight tester inertias of SL2(Z/4) and checks the separate finite-field translation fixture used in the source record. The output is

    Sp4(Z/4) signed normalizer products / detected signs: 160 32
    nonclosed C2 lift: short-root commutator long-root parameter: 2
    SL2(Z/4) complete tester inertias / largest derived kernel intersection: 8 4
    F4 distinct affine shifts / of order two: 4 3

These checks are finite coefficient/model verifications. The general result uses the proved length identity, optimal-parabolic argument, and finite-group extension step; it is not an extrapolation from the checked types.
