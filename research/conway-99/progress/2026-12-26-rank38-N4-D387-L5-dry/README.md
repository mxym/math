# Rank-38 fourth/no-125: the D=387, L=5 layer at four native 123 fields is empty

Author: Zhang, Yongxian.

Both no-125 supports are covered. Unroll the two native-339 shelves in 99c1a9ae5742304ae144ec8875d9b4803bb11e34 as affine inequalities with arbitrary N,D,E,L,U,g,C and signed raw W excess. This gives lower and upper bounds on C339−231. The verified all-column Q0ledger identity C339−231=I+Q0+N+E lets us apply these two inequalities inside the parent's integer native-shell phase scan. The 14 coarse (U,g,C) candidates for N4,D387,L5 collapse to two: (8,2772,361),(9,2772,361). No assumption about the number of 228s restricts the scan.

Every one of the four native 123 fields Y at this D is dark (orthogonal to all the real 016 sources), with independent positive shore. Its number r of paying Fano lines is at least 1, by the published general marked-wedge bound (9ae751fd4fc6389878bcca4170d5c4b60788c5ea). By the global disjoint charge on ordinary true 123, summed over the four Y we have Σ(r+X)≤U−4≤5, where X=A2+2B: number of paying Fanos of contact type a=2, plus twice the number of nonpaying Fanos with Y sum −4 on their support (68e499dc56be364ecbae1d0327dc277aa7917a2e). The four r+X are positive integers; hence at least three equal 1. Pick one. It has r=1, X=0, exactly four orthogonal Fanos and five Fanos in total.

We use the full 47 physically marked Fano columns of a31c290803a0a4f1d3a8a39a7220eba7af2b38b6 (itself built on 9ae751fd4fc6389878bcca4170d5c4b60788c5ea). No column or row has been omitted. A new integer price on that mother, valid for any independent-positive Y and its D' chosen orthogonal 016 sources, is

    120000000 D' ≤ 46879621866 − 22720428 L − 82279332 L0 + 6080832 X.

The exact maximum column residuals in the four families are 408,462,24,240; the rigorous RHS already pays them all. For the chosen dark Y, D'=387, L=5, L0=4 and X=0, and the left side exceeds the right side by 3,097,602. This eliminates the entire L=5 layer, not the whole D=387 layer.

First run `python phase.py GLOBAL4 PHASE387 RAW FOURTHSTRONG H0 NINE N4SIX ORD79 NAT56`, where GLOBAL4 and PHASE387 are the published parents 99c1a9ae and 6e771556. Then run `python price.py D386L7/verify.py WEDGEBAL/verify.py` (the same NumPy/SciPy/Node sparse integer mother as a31c2908). No numerical solver is used to verify the proof.