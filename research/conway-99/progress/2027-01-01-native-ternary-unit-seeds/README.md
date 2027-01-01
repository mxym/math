# Exact signed seeds for a unit neutral 018 or 024 field off a full-ternary Hoffman set

Zhang, Yongxian

In a station-rank-38 candidate let C be a physical Hoffman 22-set whose ternary block design has full rank; O denotes its 77-point complement, and B the incidence of C-points with outside four-blocks. Assume D is an actual integral neutral −4 field, vanishes on C, and has squared norm divisible by three. By the [ternary complement theorem](../2027-01-01-native-c-ternary/) it has a unique coefficient vector a∈F₃^C, with zero sum mod 3, such that D on O equals Bᵀa mod 3. Lift a to entries 0,±1 and set σ=Σa. For any two such fields D,U with coefficients a,c, respectively,

    D·U/3 ≡ −a·c (mod 3).                                        (1)

Indeed D and U vanish on C, and B annihilates their outside coordinates over Z. Thus (Bᵀa−D)·(Bᵀc−U) is divisible by 9 and equals D·U+aᵀ(12I+2J)c. The sums of both coefficients are multiples of three. Moreover any Hoffman E with singleton C intersection {p} gives E·D≡−a_p (mod 3), since B1_(E outside C)=4(1−e_p). In particular singleton pin probes can read these coefficients without reconstructing a putative graph first.

**Unit-field transform.** If D has entries 0,±1, set H on C equal to −a and on O equal to (Bᵀa−D)/3. These outside coordinates are also 0,±1: a signed sum on a four-block is between −4 and 4 and D is its unique representative in 0,±1 modulo three. With ã extended by zero outside C,

    3H=−(3I−A)ã−D,
    (A+4I)H=(2σ/3)1,                 ΣH=11σ/3,
    H·D=−D²/3,                        H²=(D²+21·wt(a)+2σ²)/9.

Here D² is its ordinary squared norm, and the charge convention is ΣH=−11q. These follow from (A+4I)(3I−A)=−2J, (3I−A)²=21I−7A+2J, C independent and ã·D=0. For fixed C the output H determines D uniquely since −H on C recovers a. The assignment commutes with simultaneous negation, so it is also injective on unoriented lines. It gives genuine signed-unit fields of the indicated charges, not merely congruences or an assertion that each field shape occurs.

The following table lists **all necessary sign populations of a**, up to reversal, for the two input norms. Its output is (charge,norm) after choosing σ≥0. Absolute signs can be reversed together. The right hand column is the number of nonnegative four-block histograms in the elementary moment relaxation, not a number of graphs.

    D²  positive,negative a    output (q,H²)     histograms
    18       6,6                  ( 0,30)            476
             9,6                  (−1,39)            179
             9,9                  ( 0,44)             16
            12,9                  (−1,53)              1
    24       5,5                  ( 0,26)             79
             8,5                  (−1,35)            380
             8,8                  ( 0,40)            146
            11,5                  (−2,48)             50
            14,2                  (−4,72)              5

To reproduce, let p,m be the numbers of positive and negative coefficients. A block of type (i,j) contains i positives and j negatives, i+j≤4. Its D value is the sign representative of i−j mod 3. The five types with value +1 split D²/2 blocks between them; the negatives exchange i and j. Enumerate both five-part compositions. Because BD=0, the sums of i over the two groups are equal, as are the sums of j. The full design totals for i,j,binom(i,2),ij,binom(j,2) are (14p,14m,p(p−1),2pm,m(m−1)). After subtracting the two signed groups write these five remainders as I,J,II,IJ,JJ. The remaining types (0,0),(1,1),(2,2),(3,0),(0,3) have uniquely determined multiplicities e,v,w,A,B:

    v+w=I−II=J−JJ,   v+4w=IJ,    w+3A=II,    w+3B=JJ,

and the total number of blocks is 77. Reject fractional, negative or unavailable types (the three population classes may be small). Also σ≡0 and D²/3+wt(a)≡0 by (1). This proves completeness of the stated necessary populations.

    python3 -IB verify.py

Only the standard library and integer arithmetic are used.
