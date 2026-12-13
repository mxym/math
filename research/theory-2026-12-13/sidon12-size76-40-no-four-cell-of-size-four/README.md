# The (12,12,12,4) four-cell profile is impossible

In binary dimension twelve suppose a size-76 Sidon set has affine hyperplane width at most 45, nonzero sum g, polar rank ten for q on g⊥, q(a)=0 on the nonzero radical vector a, and a 36+40 split. In X=ker(a)/⟨g⟩ suppose the projected 40-side has binary second-moment rank two, with image W. Use λ=0 for the signed chart of [the coset lemma and cell decomposition](https://github.com/mxym/math/tree/12a08fab6d27a80bb5115769cb6e668f47673b3c/research/theory-2026-12-13/sidon12-size76-q0-40-signed-coset).

**Claim.** Its four cell sizes cannot be (12,12,12,4) in any order. The profiles (12,12,8,8) and (16,8,8,8) are not excluded here. Neither the 40-side rank-two branch nor size 76 itself is ruled out.

## 1. Inputs and common coordinates

Argue by contradiction in the stated profile. Recall these results:

* All cells have zero point sum in X, and the 40 points project injectively modulo W. Label the cells by the pair of independent radical directions r₁,r₂ along each of which the signed-chart sign s reverses, as in [the anti-radical cuts](https://github.com/mxym/math/blob/3dcd8578f9c256818e21cba5f3a58b04b5000c10/research/theory-2026-12-13/sidon12-size76-q0-40-anti-radical-cuts/README.md). In the common eight-space E=ker(r₁)∩ker(r₂) inside X we have P=L, A, B, C at labels 00,01,10,11 respectively. P is a linear two-space disjoint from W except at zero. Every nonzero L direction is used twice by P, so it is unavailable to the other cells; a nonzero X direction has just two true lifts modulo g.
* The four cuts P∪A, P∪B, B∪C, A∪C in their nine-spaces have Walsh magnitudes at most eight off zero. The [one-plane theorem](https://github.com/mxym/math/blob/b514431f0dafd94738c9733b81ba71625b9b7eac/research/theory-2026-12-13/sidon12-size76-q0-40-one-plane-companions/README.md) gives p_A=p_B=1 and D_A,D_B in {4,6}, where p_i is the number of internal planes of cell i and D_A,D_B count planes in B∪C, A∪C respectively.
* Use the 512 rows marked open from [the two-stage covering table](https://github.com/mxym/math/blob/91102a28d16abdf57bd8bd74f099b03329bd81b2/research/theory-2026-12-13/sidon12-size76-40-remaining-cell-one-plane-bound/README.md). They are **necessary direction-table candidates**, not realized C sets. They cover p_C=0 or 1. In their coordinates B is

      (192,132,8,12,1,17,33,49,66,22,42,62).

Only B has been normalized. Its affine normalization and the maps used to choose a support representative act on the other data as well, with the same linear map on E, its contragredient on E*, and transported marks L,W,ξ. A translation needed on B can be implemented by a shear of the cell labels, hence may also translate C. All new tests are invariant under within-cell translations: they use absolute Walsh values and the parities after division by four, intra-cell pair multiplicities, and the direction spaces. P=L uses its fixed origin. No second independent change of basis is applied.

Write v_i(t) for a cell's Walsh sum on E*, g_i(t)=v_i(t)/4 modulo two and H_i for the nonzero frequencies of magnitude eight. Cell sums zero and sizes divisible by four give integral v_i/4. Use G_P=1 on L⊥ and zero elsewhere; it is exactly g_P. Values are computed on **all** 256 frequencies, including g_A(0)=g_B(0)=g_C(0)=1. The earlier rows give H_C and g_C: in the d-dimensional support basis in frames.txt, the negative mask of the inverse sign in first.out gives its values ±1 there, zero off support. Its unnormalized transform has signs (−1)^(g_B+g_C). The squared spectrum of C is

    v_C² = 16 g_C + 64·1_{H_C} + 128 δ₀,

using g_C as an integer 0/1 here. Its unnormalized transform is 256·12 at zero and 512 m_C(x) elsewhere for unordered pair multiplicities m_C. These formulas use no choice of signs for individual v_C(t).

## 2. The marked-frequency restrictions

Let u,v be the two W elements on which the nontrivial character ξ is negative, and set Δ(t)=(t·u)(t·v) as a binary bit. For every extension of t to X the sign (−1)^(V/4) of the 40-side is negative exactly when Δ(t)=1. The four extension values of V are the four character sums of the cell vector, with signs on individual cells irrelevant modulo two after division by four. Thus

    g_A = g_B + g_C + G_P + Δ.                                         (1)

For nonzero t all extensions are nonprincipal. If Δ=0, each value has magnitude zero or eight; in units of four the sum of squares of the four cell values is at most four by character orthogonality. If Δ=1, the extensions have magnitude four or twelve. Twelve forces U=0 on the 36-side, hence s=+1. At most two extensions can have magnitude twelve, and if two do, their extension labels differ by 11: s reverses along each of r₁,r₂. With h such extensions, the sum of squared cell values in units of four is 1+2h≤5.

Consequently if one 12-cell is high, all other cells vanish for Δ=0. For Δ=1 the sum must be five, with exactly one other cell of magnitude four. In the latter case the extensions attaining twelve have a fixed relative character value on the two occupied labels. Their difference 11 therefore annihilates the difference of the two labels. The occupied labels are distinct, so their difference is 11 as well. This argument does not set any relative phase. In particular

    t in H_C  implies  G_P(t)=Δ(t);
    t in H_A  implies  G_P(t)=0,  v_C(t)=0,  |v_B(t)|=4Δ(t).           (2)

All restrictions are necessary only. For the A test call the frequencies satisfying the second right-hand side the pool. It is equivalently the complement of the union of the supports of G_P, g_C, 1_{H_C}, 1_{H_B} and g_B+Δ. Zero is already excluded by G_P.

To test D_B use A∪C, not B∪C. Its sign exponent is g_A+g_C, independent of the extra bit of the nine-space. By (1) and the 24-point fourth moment,

    D_B = 2 + (1/16) ∑_{t in E*} (−1)^(g_B(t)+G_P(t)+Δ(t)).           (3)

Indeed the spectrum F of that cut satisfies F⁴=64F²−384(1−(−1)^(F/4)) off zero; the principal correction is (24⁴−64·24²)/512 in the average. Equating the average to 3·24²−48+24 D_B gives (3). In particular there is no inference from a putative signed realization of C.

Since p_A=1, the second and fourth moments of A give wt(g_A)=128 and |H_A|=14. Explicitly the two sums of powers are 256·12 and 256·(408+24), with 12 at zero and magnitudes 0,4,8 elsewhere. Also wt(g_A on L⊥)=40: by the cut with P, nonzero frequencies in L⊥ have |v_A|≤4, and A projects injectively modulo L. Parseval in the six-space gives (64·12−144)/16=39 nonprincipal fours in addition to the principal odd value. The same cut argument forbids H_B in L⊥.

## 3. Enumeration and final obstruction

Every possible L has a unique ordered representation x<y<x+y for its three nonzero directions. Every marked (W,ξ) has a unique unordered pair u<v of negative positions; its three directions are u,v,u+v. Keep all marks avoiding pair directions of B and C and with L∩W={0}. For L also exclude nonzero high B frequencies killing L. Before using C there are 72 L and 13,428 marked W. The dictionary in joint.py matches Δ restricted to H_C with G_P restricted to H_C; every pair with that equality is tried, not one representative per dictionary key.

For the last test use the same evaluation-code principle as for p_C=1 in the two-stage table, now for A. The cut bounds give |v_A|≤8 off zero, so A spans E affinely. The augmented dependency code K has dimension three and contains the all-ones word. Besides this word it has its unique weight-four plane word and a weight-six word meeting it in two places, by complementation and the absence of weight-two words. The four equal-column groups thus have sizes 4,4,2,2. In K⊥ modulo the all-ones word, which identifies with E*, the fourteen high positions are exactly the classes of pairs of positions within a group. Distinct pairs yield different frequencies. The parity function is 1+wt/2 modulo two on evaluation classes.

Each four-group supplies six frequencies {a,b,c,a+b,b+c,a+c}, obtained by starting with a star. The two two-groups supply singletons. The groups are disjoint on frequencies, and any cross-group sum has g_A=1 since the defining pairs are disjoint. The entire high set has XOR zero (each position occurs an odd number of times) and rank seven (the group-even words have dimension eight and include the all-ones word). The program forms every six-set from increasing triples in the pool, every disjoint pair of six-sets subject to cross sums, and every allowed singleton pair with the required XOR, cross sums and total rank. It finds **none**, before any test on reconstructed A pair tables. The same procedure with the known B parity and its literal high positions as pool recovers the true high system and the literal B pair table.

The complete counts are as follows. The first two space counts after inputs sum the separate numbers of L and marked W for each row; the next column counts jointly admissible marks after disjointness and (2) on H_C.

    D_A  p_C  inputs     L   marked W   joint    (3)   both weights   pool≥14   systems
     4    0     256   4608   1004544       0      0         0             0         0
     4    1      24    792     97992    1144   1000       152           152         0
     6    0      80   1488    334464    4224   2976       192           192         0
     6    1     152   3776    669600   14400  13824      2240          2240         0

Thus every candidate fails a necessary condition. This eliminates the profile under the stated hypotheses.

## 4. Separate short checks

The audit.cpp checker uses the independently stored transformed sign in first.out, scalar products on every support basis vector, literal 256-term character sums for the C pair data, all unordered nonzero basis pairs for W and nested L,W loops. It removes each resulting complete marked row from a set, failing on missing, duplicate or extra marks, and checks all 512 ledger rows through pool size.

For a separate high-system check centres.py uses the four group indicators in K⊥ modulo the all-ones word. Denote their classes by z,z′ for the groups of size four, a,b for the singletons arising from groups of size two. The polar form of g_A on the quotient is the dot product, so its radical is K modulo the all-ones word (K is self-orthogonal by the displayed basis weights and overlaps). The four classes form one coset of this radical: the union of the two small groups is the plane, and a four-group together with a small group is the weight-six generator or differs from it by the plane or the all-ones word. The four classes are distinct. We have g_A(z)=g_A(z′)=1 and g_A(a)=g_A(b)=0. Thus the radical has size four and its two g_A=1 elements are 0,a+b.

Enumerate a in the pool and determine b from that nonzero radical element. The two other classes in the coset determine z and z′. In each four-group a triangle of three pair positions gives a frequency triple i,j,i+j, and the other three positions are its translates by the group indicator. The checker seeks these two six-sets, requiring cross sums with the two singletons and between the six-sets. Even without a final rank test it finds nothing. Among 2,584 rows, 400 fail the radical test, 2,152 fail to admit both group systems for any common singleton pair, and the last 32 fail disjointness or cross sums. The known B system again passes as a control.

## 5. Reproduction

The three checked input files are first.out and frames.txt from first/ and second-candidates.txt from second/ of the two-stage archive. They are included here byte for byte. In a working copy run, with assertions enabled:

    sha256sum -c inputs.sha256
    python3 -BS joint.py > joint.log 2> joint.err
    g++ -std=c++17 -O3 audit.cpp -o audit
    ./audit > audit.log 2> audit.err
    python3 -BS centres.py > centres.log 2> centres.err
    sha256sum -c SHA256SUMS

All three reference processes exited zero with empty stderr. The main pass used about 18.4 CPU seconds on one core and has a 95 CPU second guard, not a mathematical stopping rule; the only complete result ends with END 512. Each short cross-check used under one CPU second after compilation. A-systems.txt is deliberately empty because no system was found.

Each line of joint-ledger.txt is the zero-based second-candidates.txt line number, zero-based first.out line number, support dimension d (6 means D_A=4, 4 means D_A=6), p_C, then input, L, W, joint, accepted D_B, both weights, pool size at least fourteen, systems and surviving systems counts. Each line of marks.txt gives the same first two indices, x,y,u,v, D_B, wt(g_A), wt(g_A on L⊥), and the size of the pool. These are actual marked positions in the common coordinates of the table, not orbit-size estimates.
