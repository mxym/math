# The remaining 12-cell has at most one physical plane

Keep the precise [one-plane companion hypotheses](https://github.com/mxym/math/blob/b514431f0dafd94738c9733b81ba71625b9b7eac/research/theory-2026-12-13/sidon12-size76-q0-40-one-plane-companions/README.md). In binary dimension twelve assume a size-76 Sidon set of affine hyperplane width at most 45, nonzero total g, polar rank ten, q(a)=0 at the nonzero radical vector, and split 36+40. Assume projected 40-side rank two, signed mean λ=0 and the (12,12,12,4) profile. In E coordinates the cells P=L, A, B, C have respective labels 00,01,10,11. The one-plane companion theorem gives p_A=p_B=1 and D_A,D_B in {4,6}. Here p_i counts physical planes of cell i; D_A counts planes of the opposite 24-point cut T=B∪C.

We show **p_C≤1**. The two filters also give a covering table of **512 necessary high-frequency systems and their implied pair tables**. This is not 512 recovered point sets, not a list of inequivalent configurations, and not a global exclusion. We have not checked common marks L,W or existence of signed spectra in this table.

## 1. First stage

Read first/README.md for the full proof and source convention; the files in first/ are the unchanged contents of the original first-stage archive. The cut in its nine-space has nonprincipal spectral magnitudes at most eight and the sign of its transform divided by four is quadratic with inverse J on E. That is, the sign exponent is g_B+g_C, with g_i=v_i/4 modulo two using the cell Walsh sums v_i on E*. The sign has mean (D_A−2)/16, hence inverse support of dimension six for D_A=4 and four for D_A=6.

One common affine change normalizes B to the twelve integers in first/README.md. Every transformation used in reducing an inverse support to a representative preserves B up to translation and acts on **all** remaining data, not just a subset of the sign or the directions. The first stage enumerates the entire supports and the positive nondegenerate quadratic signs on the representatives, enforcing row degrees, plane budgets, and weight and rank for the induced g_C. There are 2,753 retained rows. The sign mask of each, plus its actual basis in E, implies g_C on every frequency. The retained spectra are necessary conditions only.

## 2. Second stage: coverage of the high sets

The C cell has twelve distinct points spanning E affinely, sum zero, and |v_C|≤8 off zero because both extensions v_B±v_C obey this bound. Thus nonzero magnitudes off zero are four and eight. A high position is one of magnitude eight. It is in the set

    { t ≠ 0 : v_B(t)=0 and g_C(t)=0 }.

The moment identities give 12+2p_C high positions. To rigorously cover the possible high sets we need the linear restrictions below.

Let K_C be the kernel of the augmented columns (1,x) of C. It has dimension three, contains the all-ones word 1 and has no weight-two word. Its weight-four words are precisely the plane indicators. The affine evaluation code is K_C^⊥. The map from E* to that code modulo 1 taking the frequency to its evaluation word is an isomorphism, since evaluations modulo constants have dimension eight by affine spanning. The parity function at a word c is 1+wt(c)/2 modulo two. High positions correspond exactly to classes of weight-two words in the code (equivalently weight-ten words by complementation). Pair positions in such a word must have identical columns in any generator of K_C, and conversely equality of the two columns puts the pair in K_C^⊥.

Take the first generator row of K_C to be 1 and group positions by the two remaining bits. These are the resulting sizes:

* p_C=0: the three nonconstant words formed by the other two rows and their sum must all have weight six. Thus the four sizes are 3,3,3,3.
* p_C=1: take a weight-four and a weight-six row; their sum has weight six so they meet in two places. Sizes 4,4,2,2.
* p_C=2: take the two plane rows. They cannot share two points (the common pair would give three representations of its direction), and disjointness would give a third plane by complementation. They therefore meet once. Sizes 1,3,3,5.
* p_C=3: the planes are disjoint because all three complementary word pairs have weights four or eight and sharing two points is impossible as above. The plane indicators span K_C. Sizes 4,4,4 with the last group empty.

For a group of size m the high frequencies are the edges of its complete graph, realized in the evaluation code modulo 1. Taking the m−1 edges through one vertex as a star, all other edges are their pairwise binary sums. Thus group sizes 2,3,4,5 give respectively a singleton, an additive triple, a six-set or a ten-set. The different groups are disjoint on frequencies and the sum of any two frequencies from different groups has g_C=1, by their disjoint weight-two representatives. The total rank of the union is eight except for p_C=1, when it is seven: the edges span the words even on each nonempty group, and the constant word belongs to that span exactly for all groups even. In these latter cases the XOR of all high positions is zero, since every position is counted an odd number of times.

The script enumerates all stars whose distinct edges lie in the allowed set, and then all systems of the indicated groups under the rank and cross-group tests. For a triple the two smallest members generate the third. In the p_C=0 case rank eight already forces the four triple spans to be in direct sum. For a six-set or ten-set the star edges can be listed in increasing order; coincident sets may be merged since the next tests use only the set. In p_C=1 and 3 the required XOR is used to find the final singleton pair or six-set. For p_C=2 the one-vertex group supplies no edges and the remaining groups contribute 3+3+10. Four independent controls in the script use explicit physical cells with p_C=0,1,2,3; their true high sets are recovered with those positions allowed, and the inferred pair tables match literal pair counts.

## 3. Pair multiplicities and terminal data

Given the parity g_C as a 0/1 integer function and a proposed high set R,

    v_C² = 16 g_C + 64·1_R + 128 δ₀.

Its unnormalized transform must have value 256·12 at zero and 512 m_C(x) at each nonzero x, where m_C is the number of physical unordered pairs within C of sum x. Every nonzero direction in X has just two physical lifts along g. Hence m_C must be integral with values 0,1,2 and must satisfy m_B+m_C≤2 pointwise in E. These are the tests marked individual and joint below.

    D_A    p_C   first-stage signs    high systems    individual    joint
      4      0                316             256           256      256
      4      1               1276            1256            24       24
      4      2                344               0             0        0
      4      3                520               0             0        0
      6      0                 60              80            80       80
      6      1                162            2072           344      152
      6      2                 16               0             0        0
      6      3                 59               0             0        0
    total                    2753            3664           704      512

Thus p_C=2 and 3 cannot occur, already before the pair table tests. The other rows are retained only as necessary candidates. A high set and parity fix the squared spectrum, not necessarily the signed spectrum or cell.

Rows of second/second-ledger.txt are the zero-based line number in first.out, inverse support dimension, support index, p_C and the three successive counts. Each enumerated system is recorded in second/second-candidates.txt as source line number, status and sorted frequencies in the actual E* coordinates: invalid for failure of the individual test, over for failure of the joint test, and open for passing both. No global equivalence of these rows is asserted.

## 4. Replay

Use separate working copies of first/ and second/. Follow first/README.md for the first stage, preserving its pilot controls. For the second stage:

    cd second
    cp ../first/first.out ../first/frames.txt ../first/control7.txt .
    sha256sum -c inputs.sha256
    python3 -BS second.py > second.log 2> second.err

Compare the two generated tables and second.log to the supplied files; second.err is empty and the reference process exited 0. The unmodified script includes the older helper-module heading for D=6/10 and unused generators for that previous test. These do not determine the current search. The actual source tables are checked by SHA256 in the program and cover only D_A=4,6; the rank column d=6 corresponds to D_A=4, not six. The seven pilot rows are identified in the log separately. The complete first stage takes a few seconds; the second stage used about 64 CPU seconds on one core.
