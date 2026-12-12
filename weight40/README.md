# Nonexistence of a binary projective [40,10] code with weights 16, 20 and 24

**Theorem.** There is no binary linear projective code of length 40 and dimension 10 whose nonzero weights are 16, 20 and 24.

This is the parameter set with frequencies (305,408,310) marked open in Table 1 of M. Kiermaier, S. Kurz, P. Solé, M. Stoll and A. Wassermann, [On strongly walk regular graphs, triple sum sets and their codes](https://doi.org/10.1007/s10623-022-01118-z). The proof below is independent of external classifications. It uses three finite checks, with complete source and replay instructions.

Write V_j for the binary j-space. For a function f on it use the unnormalized transform

    W_f(u) = ∑_x f(x) (−1)^(u·x).

Use a set in place of its indicator, and δ₀ for unit mass at zero. A plane means a two-dimensional affine subspace (four points). In a dual space a *line* below means the three nonzero elements of a two-dimensional linear subspace.

## 1. A plane and a necessary signed lift

The columns of a generator matrix of a projective code are distinct and nonzero. The weight condition gives a set M of 40 points in V₁₀ with every nonprincipal Walsh value in {−8,0,8}, since each transform value is 40 minus twice the corresponding weight. We rule out this spectral condition even allowing M to contain zero; translation preserves it.

Inverting the identity

    W_M³ = 64 W_M + (40³−64·40)δ₀

gives the ordered triple sum count 64·1_M(x)+60 at x. For x in M, triples with a repeated entry account for 3·40−2=118 of the 124. Thus each x in M belongs to exactly one four-element zero-sum subset. Such a subset is a plane. These ten planes partition M.

Translate one of the planes to a linear two-space E. No two of the remaining 36 points project to the same point of V₁₀/E: their difference would equal a nonzero difference in E, giving an additional zero-sum four-set through points of E. Nor does any of them project to zero. Identify the quotient with V₈ and denote the projected set by B. The quotient multiplicities are 4δ₀+1_B. Consequently

    |B|=36,    0∉B,    W_B(u)∈{−12,−4,4} for u≠0.               (1)

A further necessary condition is the existence of signs s_b∈{±1} such that

    ∑_{b∈B} s_b (−1)^(u·b) ∈ {−8,0,8}     for all u∈V₈.       (2)

Indeed choose any character nontrivial on E; its sum on E is zero. Its signs on the other 36 points give (2) by multiplying it by each quotient character. The character on the original space always remains nonprincipal.

Let D be the set of frequencies where W_B is −12. Orthogonality gives ∑ W_B=0 and ∑ W_B²=256·36, so the frequencies at −12,−4,4 are 30,72,153 respectively. Hence

    ∑ W_B³ = 36³−30·12³+(153−72)·4³ = 0.

In particular there are no triples in B of sum zero. We first prove that D must contain a line, then rule out (2) for every B with such a line.

## 2. If D has no line

Fix a∈D and use the bit a·x as last coordinate. Let A,C⊂V₇ be the two slices of B, of sizes 12 and 24, with A at bit zero. At a nonzero seven-frequency the two lifts have values W_A±W_C. Their average is in {−8,−4,0,4}: the additional possibility −12 would put both lifts and a in D. Since A avoids zero and has no zero-sum triple, the counts N_t of the four possible nonprincipal values satisfy

    ∑N_t=127,   ∑tN_t=−12,   ∑t²N_t=128·12−12²,   ∑t³N_t=−12³.

The solution in increasing order of t is (4,33,52,38).

### 2.1 Normal form for A

The four frequencies with W_A=−8 each vanish on a pair of points of A and are one on the other ten. Those four pairs are disjoint: if two met, the sum of the corresponding frequencies would have weight two on A, which is impossible. The four frequencies are independent. A sum of an odd number is one on the four remaining points, and a nonempty sum of an even number is one on any of the included pairs.

Use these frequencies for the first four coordinates. Write j=1111 in those coordinates and let e_i be the four unit vectors. The four pairs have first components j+e_i and the four remaining points have first component j. The j+e_i form a basis, so adding a linear function of the first component to the last three coordinates makes each pair have second components 0 and d_i≠0. Call the four remaining second components R⊂V₃.

For a nonzero three-frequency u, and arbitrary four-frequency y,

    W_A(y,u) = (−1)^(y·j) [ W_R(u) + 2 ∑_{i:u·d_i=0} (−1)^(y·e_i) ].

All these values have modulus at most four: the only frequencies giving −8 already have u=0. Choosing y to maximize the bracket's absolute value gives

    |W_R(u)| + 2·#{i:u·d_i=0} ≤ 4.

Thus any three d_i are independent, so we may take them to be 1,2,4,7 in binary notation. Of the seven nonzero u, six annihilate exactly two d_i. Therefore W_R vanishes on those six, making R one coset of the kernel of the remaining frequency, 7. This also follows directly by Fourier inversion. If necessary the shear sending one basis vector j+e_i to d_i and the other three to zero interchanges the two cosets while preserving the pairs. Hence R can be taken to consist of the even-parity three-vectors.

### 2.2 Check for the remaining slice C

The verifier **noline.cpp** uses the four coordinates y in the low bits, the three coordinates u above them and the slice bit last. At u=0 we have

    W_A(y,0) = (−1)^wt(y) (12−4 wt(y)).

Thus W_C(0,0)=24; at weights 1,2,3,4 of y the possible W_C(y,0) are respectively ±4, 0, ±4, and −8 or 0 or 8. By translating C in its first four coordinates the four weight-one values may be made +4. This is a linear shear of B by the slice bit and does not change whether D contains a line. All 16 sign choices for the weight-three values and all three choices at weight four are tried.

For z∈V₄ write C_z⊂V₃ for the points of C above z. Inverting the first four frequencies at u=0 determines all s_z=|C_z|. Reject nonintegral values and values outside [0,8]. For each nonzero u, routine rec lists all possible sixteen values W_C(y,u) from

    4 + W_A(y,u) ± W_C(y,u) ∈ {−8,0,8}.

In detail, W_C is a multiple of four, of modulus at most eight. The code tests that the plus expression is divisible by eight (then so is the minus expression), and that both magnitudes are at most eight. Inverse transformation over y gives the sixteen W_{C_z}(u), required to be integers of modulus at most s_z and parity s_z.

Finally dive chooses one such row for each nonzero u. At each z a bitset records the subsets of V₃, among all 256, with the required size and all values so far. Empty domains are discarded. At the end each remaining domain is a singleton by inversion. All **96** completed choices have a line in D by direct recomputation of W_B and testing for distinct i,j∈D with i+j∈D. This contradicts the assumption of this section.

## 3. Splitting at a line in D

Take two independent frequencies whose sum is also in D. Use them as the last two coordinates. Inverting the values (36,−12,−12,−12) gives slice sizes (0,12,12,12). Call the nonempty slices X,Y,Z⊂V₆ in coordinates 01,10,11, respectively.

For a nonzero six-frequency u, the four possible values

    4 + ε W_X(u) + η W_Y(u) + εη W_Z(u),     ε,η=±1,          (3)

belong to {−8,0,8} and sum to 16. Therefore their multiset is {8,8,0,0} or {8,8,8,−8}. Inverting this four-term transform, either exactly one slice transform is nonzero and equals ±4, or all three equal ±4 with negative product. We now describe all possible slices, including their signs.

### 3.1 A twelve-point check

Every twelve-set P⊂V₆ with nonprincipal spectrum in {−4,0,4} has the form

    (x₁+E₁) ∪ (x₂+E₂) ∪ (x₃+E₃),                              (4)

where the E_i are two-dimensional linear spaces, pairwise meeting only at zero, their sum L has dimension four, and the x_i occupy three different cosets of L.

Here is the complete check, **twelve.cpp**. The set spans affinely, since otherwise a nonprincipal value would have magnitude 12. Its point sum is zero since every linear evaluation has even weight. By an affine change of coordinates it contains 0,1,2,4,8,16,32. Enumerate the next four points in increasing order outside this basis and use zero total sum to determine the last, which must exceed the other four and also be outside the basis. Of 65,443 masks, 1,050 have the required spectrum. In each the verifier finds exactly three distinct zero-sum four-subsets by completing increasing triples. It checks that they partition P, that their direction spaces meet pairwise only at zero, that together they span a four-space and that their representatives occupy different cosets of this span. This proves (4).

All such sets are affinely equivalent. The first two direction spaces split L as a direct sum. The third is the graph of an isomorphism between them; choose bases so the graph is diagonal. Translate the first plane to pass through zero. The other two representatives outside L are independent modulo L and can be used to complete the basis. Thus we may take

    X={0,1,2,3, 16,20,24,28, 32,37,42,47}.

The linear part of this normalization acts simultaneously on the three slices. A translation of X can be effected by a shear depending on the two-bit label; after X is fixed we still have simultaneous translation of Y,Z by any vector, and interchange of Y,Z. These are linear automorphisms of the eight-space, so preserve existence of (2).

### 3.2 Enumerating the other two slices

In **line.cpp**, init lists all 651 planes through zero in V₆, by taking the three nonzero vectors in increasing order. It lists all unordered triples of directions as in (4), taking the third in the sum of the first two and checking intersections. For each triple the full spectral support is the union of the three annihilators E_i^⊥. In fact a frequency contributes either one term of magnitude four or three such terms if it annihilates all of L, and the latter cannot cancel to zero. For nonzero u annihilating L, three different center cosets ensure the sum is ±4: the corresponding nontrivial character on V₆/L takes both signs on those three cosets.

The enumeration gives 364,560 triples grouped by 182,280 different support masks. Include the zero frequency in each support. By (3), the symmetric difference of the three supports is the full six-space. Thus each choice of support for Y fixes that of Z. Using interchange to keep the smaller mask for Y leaves 15,778 support pairs. All direction triples for each retained support are used.

For a direction triple the routine gen takes each possible center x_i modulo E_i, retaining three different cosets of L (1,536 choices). For Y alone the simultaneous translation can normalize the first center to zero and the second to the chosen least representative of its coset modulo L. Indeed after the first normalization we can still translate by E₁, and L=E₁+E₂, so this achieves the second normalization modulo E₂. The least representative modulo L is also least in its smaller coset modulo E₂. This leaves 24 choices for Y per direction triple.

The sign of W_P at a frequency in just one annihilator is the character of the corresponding center. At a nonzero frequency common to all three, the sign is **minus** the product of the three characters: their signs are not all equal. Thus the negative sign mask is the XOR of the three individual negative masks restricted to the respective annihilators, toggled on the triple intersection and cleared at zero. The code imposes negative product on the nonzero frequencies in the triple support of X,Y,Z. This leaves **276** choices, not necessarily inequivalent. For each, check recovers the three actual sets by inverse transform, verifies (1) and recomputes the negative spectrum. Of these choices 216 have six lines in D and 60 have ten.

## 4. No signed lift

Multiplying the signs in (2) by an affine character only permutes the frequencies and possibly negates all values. Since B spans affinely by (1), we may set the signs on a chosen affine basis of nine points to +1. Write N⊂B for the negatives on the remaining 27 points. Since W_B≡4 modulo eight even at zero, (2) implies W_N≡2 modulo four, so

    |N| ≡ 2 mod 4,             ∑_{b∈N} b = 0.

The latter follows by subtracting W_N(u) from W_N(0): every linear evaluation on N has even weight.

For each of the 276 choices, solve forms the binary kernel of the 27 columns (1,b) by incrementally eliminating a low set bit while recording the combinations of original columns. Each dependent column produces a relation with that column last, so the recorded relations form a basis of all dependencies. The kernel has dimension 18 in every case. The code enumerates all nonzero combinations in reflected Gray order by toggling the basis entry at the least set bit of the increasing counter. The zero combination is immaterial. After the size congruence, **36,246,528** candidate masks remain in total. Direct evaluation of (2) at all frequencies, stopping at the first violation for each mask, leaves **none**. Hence (1) and (2) cannot hold together, proving the theorem.

## Replay

The three programs need only GNU C++17, 64-bit unsigned long long, and enabled assertions. There are no external data files. In particular do not compile with NDEBUG.

    sha256sum -c SHA256SUMS
    for p in noline twelve line; do
        g++ -std=c++17 -O3 -march=native "$p.cpp" -o "$p" || exit 1
        ./"$p" 2>"$p.replay" || exit 1
        diff -u "$p.log" "$p.replay" || exit 1
    done

All reported counts are finite search counts; none is used as a count of isomorphism classes.
