# Zero signed mean is impossible in the 36+40 projected rank-two branch

Let S be a binary Sidon set of size 76 in dimension twelve of affine hyperplane width at most 45. Its point sum g is nonzero. On g⊥ assume the second weight bit q of evaluation on S has polar rank ten and is zero on its unique nonzero radical element a. Assume the split by a has sizes 36 and 40. In X=ker(a)/⟨g⟩ assume the projected 40-side has second-moment rank two.

**Conclusion only under these assumptions:** the signed mean λ of the [signed coset analysis](https://github.com/mxym/math/tree/12a08fab6d27a80bb5115769cb6e668f47673b3c/research/theory-2026-12-13/sidon12-size76-q0-40-signed-coset) cannot be zero. Thus the two remaining possibilities from that analysis are 1/16 and 1/8. They are not excluded here. This is not an exclusion of all rank-two 40-sides, and it gives no change to the unconditional 66–76 range.

Sections 1–3 reduce the local geometries to a list of 50,543 systems for a missing cell. Section 4 gives a reconstruction lemma for twelve points. Sections 5–6 attach explicit contradictions to the 42 high-frequency group selections in this list. The full calculation reconstructs all transcripts from the nine fixed local types, with a second check of the 50,543 high-frequency inputs and the terminal contradictions.

## 1. Exact scope of the reduction

Assume λ=0. We use these results with their original hypotheses:

* [SIGNED and CELLS](https://github.com/mxym/math/tree/12a08fab6d27a80bb5115769cb6e668f47673b3c/research/theory-2026-12-13/sidon12-size76-q0-40-signed-coset): after translating the sections into ker(a), write U,V for the 36- and 40-list Walsh sums on X. The negative chart of β=(−1)^(V/4) is the set of functionals restricting to one nontrivial character ξ on the rank-two image W in X. The mean of (−1)^(U/4) on that affine chart is λ. At λ=0 the 40-list injects under X→X/W, the sign on the chart has rank six, and the two independent radical directions that reverse it give two label bits. The four labeled cells have point sum zero each in X, with common direction space E of dimension eight containing W.
* The profiles [(12,12,12,4)](https://github.com/mxym/math/blob/86c70cdb52e112d9c03e25e762a5cad5f11f25e6/research/theory-2026-12-13/sidon12-size76-40-no-four-cell-of-size-four/README.md) and [(16,8,8,8)](https://github.com/mxym/math/blob/0dfa42603daad54ecc6565931b0fb83e7100ebe6/research/theory-2026-12-13/sidon12-size76-40-no-16-8-8-8-profile/README.md) are excluded. The only remaining sizes are 12,12,8,8.
* [Twenty-cut lemma](https://github.com/mxym/math/blob/f9b6702569ffaa706d96ba46074b4144464f4331/research/theory-2026-12-13/sidon12-size76-40-twenty-cut-fibres/README.md) and [nine physical types](https://github.com/mxym/math/blob/88d52baeb1d9ab423d200466017825b98caf5894/research/theory-2026-12-13/sidon12-size76-40-nine-physical-twenty-cuts/README.md): an adjacent 12+8 pair has one of the nine listed relative types, the eight-cell is a plane-free affine six-dimensional set, and the twelve-cell spans E affinely with zero or one internal plane. The fixed file `models.txt` has SHA256 e68b284858cf64ebd9d9be1e6e369bc0e83da722c4cf9cc582451e0ced2601d4.
* [Common wedge constraint](https://github.com/mxym/math/blob/2db5593d4e13f0815ca68272076e45c6ec20d687/research/theory-2026-12-13/sidon12-size76-40-common-wedge-controls/README.md): on the common quotient K=E/W the two second moments of halves in different label directions have zero exterior product. The proof uses the third moment after killing W; here we apply its full fifteen scalar equations.

Opposite labels differ by 11. Translate the labels and, if necessary, interchange the two bit directions to put a twelve-cell P at 00 and an adjacent eight-cell I at 01. Denote the remaining eight-cell by J and the remaining twelve-cell by Q. There are exactly two layouts:

| layout | 00 | 01 | 10 | 11 |
|---|---|---|---|---|
| A (adjacent twelve-cells) | P | I | Q | J |
| D (diagonal twelve-cells) | P | I | J | Q |

For either layout we denote the known neighbor of J other than Q by B, and its opposite cell by C. Thus (B,C)=(I,P) in A and (P,I) in D. The neighbors of Q are J and C; its opposite is B. The cuts P+I and J+Q are both actual adjacent 20-cuts.

Use the nine relative types of (P,I) without identifying the two layouts. Changes in E-coordinates have the form

    x ↦ Lx + b + h(l),

where L is one common invertible linear map, l is the two-bit label and h is linear. This realizes the two independent translations in the nine-type theorem and transports W and its marking by the same L. Since the labels of P,I,J are affinely independent, their three translations may be chosen arbitrarily, including normalizing J in a translation class. The induced translation of Q is then fixed, so to finish one must still test **all** translates of its representative. No other pair can be separately put in a different basis.

Write v_D for the cell Walsh transform and g_D=v_D/4 modulo two for any cell D. These exponents are quadratic by the even weights and zero sums. The principal twelve-cell value is included, giving g_D(0)=1 there. A high position of a cell means a nonzero frequency on E with magnitude eight.

## 2. Marked planes and the opposite cut

Enumerate each pair u<v in the integer coding of nonzero E vectors for which u,v,w=u+v are unused within P and I. These are all possible actual marks of W: the ξ-negative points are u,v, and ξ(w)=+1. Injectivity after quotienting by W forbids each of those three directions. Put

    δ(t)=(t·u)(t·v),     f=g_P+g_I,     h=f+δ.

All four extensions of a frequency t have the same β. Dividing their four Hadamard sums by four modulo two shows g_J+g_Q=h. The (normalized) inverse of the sign of f is J_f. The number D′ of planes in J+Q is 16 times the mean of (−1)^h by the 20-cut lemma. Using

    (−1)^δ = (1+χ_u+χ_v−χ_w)/2,   χ_x(t)=(−1)^(t·x),

gives

    D′ = 8(J_f(0)+J_f(u)+J_f(v)−J_f(w)).

Require D′∈{0,1,2}, with h of polar rank 8 if D′=1 and 6 otherwise.

The high-position rule uses actual opposite labels. At t≠0, the four extension magnitudes of V are 0 or 8 when δ=0, and 4 or 12 when δ=1. In the latter case at most two are 12: each would require U=0, hence positive sign on its chart, reversing in each label-frequency bit. If there are two, they differ by 11. By Hadamard energy, in units of four squared the four cell values have total square at most 4 in the former case and 1,3 or 5 in the latter. A high cell consumes 4. Its two neighbors must vanish, and the opposite cell has magnitude 4δ: in the case with one other nonzero cell the two extension highs align the same two signs, so their label difference is annihilated by 11 and must be 11.

## 3. Recovering J in the same coordinates

For a fixed mark, let M(S) be the alternating matrix of the projected second moment of a cell on K; its off-diagonal entries form a bivector. Evaluating the polar form of g_S on a basis of W⊥ in E* gives these same entries, since the polar form is the dot product of the two evaluation rows. Use

    F=M(P)+M(I),        G=M(B)+M(J),        F∧G=0.

For a basis of W⊥ we use greedy independence in increasing integer order, with no independent basis change on the second factor. For every four coordinate indices take the sum over all six choices of a pair for F and the complementary pair for G. The result is linear in the coefficients of g_J. In particular a zero G is never removed merely for being zero.

Write H_J for the annihilator of the within-J directions; its three nonzero members are the J highs. Enumerate all triples x<y<x+y in the set v_B=0, |v_C|=4δ outside zero. For g_J solve the following binary linear constraints:

* zero constant; g_J=0 on B highs and g_J=δ on C highs;
* the exterior equations above;
* g_J=0 on x,y, with both in the polar radical (test against the eight coordinate vectors).

The last conditions follow because shifts by H_J change v_J at most by a sign, and v_J(0)=8. The enumeration in `front.cpp` uses eight linear and 28 squarefree quadratic coefficients. It stores right sides in bit zero and pivots on the highest coefficient. A row equal to one is inconsistent. Solving upward from the low coefficients for one particular solution and all independent free bits spans the full solution space. Constraints not depending on H_J are imposed first; the triple counts below are taken after this base test.

Test weight 112. Recover the 28 physical directions of J by Walsh inversion of v_J²/16=g_J+4·1_{H_J}, then recover J up to translation by the star method of the nine-type proof. The program requires actual recovery and recomputes the high set and parity. Require injectivity modulo W and multiplicity at most two for all nonzero directions of the known 28 points. This is a necessary Sidon projection bound, since only two lifts along the original g are possible. For the three known outer labels each cross pair of cells has its own distinct nonzero label difference, so this check uses the combined within-cell counts and separate cross counts. The previous P,I conditions are already certified.

Now g_Q=h+g_J is fixed. By §4 it must have weight 136 or 128 and respective polar rank 8 or 6. Its corresponding p=0 or 1 is at most D′. For Q highs the available set is exactly the following superset of possible positions:

    U₀ = { t≠0 : g_Q(t)=0, v_J(t)=v_C(t)=0, |v_B(t)|=4δ(t) }.

We use the rank and weight only to reject incompatible g_Q, not to assume a physical realization.

| stage | A | D |
|---|---:|---:|
| marks | 74379 | 74379 |
| D′ and rank | 66846 | 66846 |
| consistent base | 64641 | 64641 |
| H_J triples | 9868040 | 7911112 |
| consistent triples | 319236 | 232763 |
| all exponent choices | 699713 | 472899 |
| weight 112 and physical J | 270176 | 86442 |
| rejected on W | 77586 | 25439 |
| further rejected on capacity | 37520 | 8371 |
| remaining before Q tests | 155070 | 52632 |
| g_Q weight/rank/plane fails | 118934 | 38225 |
| inputs to high groups | 36136 | 14407 |

## 4. The data that determine a translated twelve-cell

In this section only, write v for a twelve-cell Q's Walsh transform and abbreviate g_Q=v/4 modulo two to g (not the original point sum). Write D for the kernel of the matrix with augmented columns (1,x), x∈Q. Evaluation gives a linear isomorphism

    E*  ≃  D⊥ / ⟨1⟩,

where 1 is the length-twelve all-ones row. Indeed augmented evaluation spans D⊥ and affine spanning gives rank nine. At a row b representing t, the parity g(t) is 1+wt(b)/2 modulo two; this is unchanged by complement. Its polar form is the dot product because wt(b+c)=wt(b)+wt(c)−2|supp b ∩ supp c|. The radical here has dimension dim(D∩D⊥)−1.

Group positions by equal columns of the generator of D starting with 1. The sizes are 3,3,3,3 for p=0 or 4,4,2,2 for p=1. The words of D are 0,1 and unions of two whole groups. Hence the radical dimension above is 0 or 2 respectively: with odd groups any union of two groups has nonzero dot product with another such union meeting it in exactly one group, and with even groups D is self-orthogonal.

A high frequency has |v|=8, so its row modulo 1 has a unique weight-two representative. Its two positions are a pair in a single group by orthogonality to D. Conversely all such pairs give high frequencies. Distinct pairs give distinct classes. The high counts are 12 and 14; as v(0)=12 and off zero the only magnitudes are 0,4,8, Parseval gives wt(g)=192−8−4·(12+2p)=136−8p.

Suppose g and the unordered high sets of each group are given, without a vertex labeling. **There is at most one Q up to translation.** The following construction is also a necessary test for existence.

Within a group the classes of pairs are the edges of a complete graph. Two have sum another such edge exactly when they meet. A disjoint pair has a weight-four sum, not equivalent to weight two. Thus the group of size three is a line {a,b,a+b}. For a four-group the set is {a,b,c,a+b,a+c,b+c} where a,b,c are independent star edges. Any independent triple of edges with all two-sums still edges is a star: three pairwise meeting edges form a star or a triangle, and a triangle sums to zero. For a two-group take its one edge. So one may fix any such star per group and label its common vertex first and the others in star order. All choices are immaterial up to vertex permutations. Assign the corresponding weight-two rows to the stars. These rows are *representatives* modulo 1, not a demand that all actual linear evaluations have weight two simultaneously.

For four three-groups the eight star rows form a basis of E*. Their combinations span the even-weight-on-each-group rows and these do not contain 1. Physical evaluation on this basis can be independently complemented in each row by translating Q, so the assigned rows already determine the actual twelve columns up to translation.

For 4,4,2,2 the eight star rows span an eight-dimensional ordinary row space of even-weight-on-each-group words; it now contains 1 as the sum of all eight stars, the only nonzero relation modulo 1. Delete the last star to give seven independent frequencies. Choose one frequency t outside their span. An evaluation row z for t must have odd weight in each group: membership in D⊥ gives equal group parities, and all-even would be in the span. Its dot product with each star edge a is prescribed by

    z · row(a) = g(t+a)+g(t)+g(a)+g(0)   modulo two.

This is unaffected by complementation of either row. Set the common-vertex bit to zero in each group and use these products for all its other bits. This leaves only the freedom of complementing whole groups. Require odd weight in each one. Complementing a two-group is just a permutation of its two positions, since the high rows take equal values on the two positions. In either four-group complementing changes weight one to three or vice versa and so toggles 1+wt(z)/2 modulo two. To obtain g(t), complement the first four-group if necessary. The only other choice on the two four-groups is now to complement both, which differs by a global complement and two harmless two-group permutations. A global complement of this last row is a translation fixing the first seven evaluations. This proves the assertion. In particular the dropped eighth star need not itself have its literal weight-two evaluation; only its class modulo 1 was prescribed.

For each valid basis the code recovers each column by solving the eight evaluations. Three literal tests check every signed Walsh value (with the recorded translation), every direction multiplicity and the normalized translate. The last two inputs have identical high sets but differ by the shear x↦x+(x mod 2)·128. They exercise both choices of the four-group correction. The code uses ordinary low-bit-first binary coordinates throughout.

### How to cover the groups

Given the permitted high set U₀ of frequencies with g=0, enumerate all three-point lines in U₀. Different groups are pairwise polar orthogonal: on two high inputs a,b from different groups this reads g(a+b)=1, since g(0)=1. For p=0 take all mutually orthogonal quadruples of lines. For p=1 generate every six-edge set using a line and a third star edge with its two required sums. Each true group is covered: any two edges of a star on four vertices and their sum give a line, and any two edges of this line can be extended at their common vertex by the remaining fourth vertex. Pair disjoint orthogonal six-sets. The two single edges must sum to the XOR of the twelve edges in the two six-sets, since across the four even groups each point has odd degree and the all-ones row is zero modulo 1. Try every such pair in U₀ disjoint from the twelve, checking all cross-group polarities. A genuine selection has total rank 8−p. The reconstruction above then applies; it does not depend on an arbitrary labeling of the selected groups.

## 5. The eleven inconsistent last-row systems

The total number of high-group selections in §4 is 42, of which 18 have p=1. There is a short obstruction for 11 of the latter independent of the reconstruction convention. For each of the four groups, XOR all its high frequencies to form a vector bᵢ in E*. Its evaluation class is the whole-group indicator, since each vertex has odd degree in its group. Consequently the four linear functions

    Lᵢ(t)=g_Q(0)+g_Q(bᵢ)+g_Q(t)+g_Q(bᵢ+t)

must be identical. Indeed they are the parities of the same evaluation row on the four groups, unaffected by a global complement, and every union of two whole groups is in the dependency code. This common function is nonzero since any row outside the high-edge span has odd parity on each group. In particular no choice of the extra frequency or of the complements in §4 can fix a disagreement of the functions. The check in `direct.py` computes the coefficient bytes of the four functions by evaluating on the eight coordinate vectors, and checks them on **all 256** arguments.

Each row below gives the unit, zero-based line in its generated front transcript, the four bᵢ and the four resulting coefficient bytes in decimal. Each has two zero and two nonzero functions, a contradiction.

    unit    line     b1  b2  b3  b4      L1  L2  L3  L4
    02D      747     10 247  72 181       5   0   0   5
    02D     4528     10  72 181 247       5   0   5   0
    02D     4659    123 165 107 181       0 165 165   0
    02D     5772    165  36  26 155     165   0   0 165
    02D    10853     49 165  26 142       0 165   0 165
    10A      565    122  25  61  94       0 166   0 166
    10A      726    138 122  61 205     242   0   0 242
    10A      913     69  43  61  83       0 211   0 211
    10A     8847     69 183  61 207       0 183   0 183
    13D     3675    222  63  30 255     225   0   0 225
    13D     8430    140  63  51 128      76   0   0  76

## 6. Thirty-one explicit sets and their 7,936 translations

The other 31 selections (24 with p=0, seven with p=1) give actual Q coordinates by §4. This means that the individual cell with the required parity and high positions is recovered, **not** that the unshifted four cells jointly pass all physical or spectral tests. Fix such a representative and write Q+r for its remaining shift. At every t with

    |v_P(t)|=|v_I(t)|=|v_J(t)|=|v_Q(t)|=4,

the product of the four shifted signs must be negative. Positive product means the inputs are a Hadamard row or its negative, producing an extension of magnitude sixteen, impossible. Equivalently

    t·r = 1_{v_P(t)v_I(t)v_J(t)v_Q(t)>0}.

Each of the 31 systems has a certificate of contradiction: a list of these equations with zero XOR of left sides and odd XOR of right sides. For instance, in unit 00A at front line 4827 the frequencies 19,33,50 have right sides 0,0,1. Every actual translation r is also tested separately. The independent terminal check recomputes the four cell sums by literal character evaluation and gives a violating extension of magnitude sixteen for each r. The checks do not rely on excluding any Q for other reasons, such as collision modulo W, or on any hypothesis about the lift along the original g.

| layout | high-group selections | inconsistent group parities | physical Q | shifts tested | shifts surviving |
|---|---:|---:|---:|---:|---:|
| A | 29 | 4 | 25 | 6400 | 0 |
| D | 13 | 7 | 6 | 1536 | 0 |

This exhausts the remaining profile under the hypotheses. Together with §1 it proves the stated exclusion of λ=0 only.

## 7. Reproduction and file conventions

From the directory containing this note, with Bash, GNU core utilities, a C++17 compiler (g++) and Python 3 supporting int.bit_count, run

    bash replay.sh

It verifies the compact-file manifest and works in a new subdirectory. The only search inputs are the supplied source files and the fixed nine rows of `models.txt`. No generated table or receipt is used as a source of candidates. The generated raw and compact records are checked against their manifests. Passing a nonexisting directory name to the script fixes the destination. The search uses one process at a time. The two main stages on the reference run used about 8 and 16 CPU seconds respectively. Keep all assertions enabled.

A unit name gives p_P, the zero-based relative type index within that p_P, and A or D. For each unit:

* `front.cpp` runs §§2–3. The output `raw/<unit>.front` contains a mark row for every actual u<v, not an orbit count. Its columns after mark are layout (True for D), u,v,D′ (−1 may indicate a nonintegral value), and the thirteen counts in the first table in order, including both weight and physical recovery as separate columns. Its END line starts with p_P, type and layout followed by the totals. An arm row starts with layout,u,v,D′,p, three high frequencies of J, the eight points of J and the hex mask of g_Q. Failure rows are diagnostic first witnesses of the indicated rejection cause in a full unit, all of them in the 100-mark controls.
* `tail.py` checks the lexicographic mark coverage, per-mark and final counts and all admitted J masks before applying §4 via `fourth.py`. Each row in `raw/<unit>.tail` gives the zero-based source line in the front transcript, U₀ as a sequence of hex bytes, the number of high-group selections and the number of recovered Q sets. The unit log has END, unit, mark count, admitted J rows, sum of available high counts, number with enough highs, group selections, physical Q sets, three overlapping diagnostics (W, inner, cross), failures of the translation equations and four columns for any later stages. No row reached the latter stages. `front.log` and `second.log` collect all eighteen unit endpoints.
* The compact `<unit>.events` JSON lines contain the actual data of all 42 selections. Each gives P,I,J, g_Q, high blocks, and either null for the eleven from §5 or a recovered Q. When present, cert gives frequency/right-side pairs of the XOR contradiction, and fail has 256 bytes: at shift r, byte r is a violating frequency. The physical 40 points at r are P at label 0, I at 1, J at 2 (D) or 3 (A), and Q+r at 3 (D) or 2 (A); label bits are above the eight low E bits. All hits lists are empty. The shift obstruction already suffices. No later lift code is needed.
* `<unit>.front.sha256` and `<unit>.tail.sha256` bind the precise sources, model file, transcripts, endpoint and exit records. RAW-SHA256SUMS covers the 72 generated files: the front stream, its exit record, the tail stream and the independent high-set stream for each unit. Every original unit exited zero. The 00A front transcript was the initial full-unit test with the identical compiled source, retained by exact hash; cold replay regenerates it as well. A missing or partial run is not a successful unit.

### Independent checks

The Python linear pilot `pilot.py` and the C++ front end use the same first type and two orientations on the four marks (11,133),(26,207),(11,191),(82,85), then the first 96 other admissible marks. `compare.py` normalizes the mark count format and compares all 315+849 record lines, including the literal rejection witnesses and arms. This is a check of the front end on the stated sample, not a second complete first-stage search. `fourth.py` also tests the three physical recovery controls and those 126 pilot arms; the full coverage is by the eighteen units, not the pilot.

For **every** one of the 50,543 arms, `audit.cpp` recomputes direct character sums, the mask g_Q, the known 28-point capacity and W constraints, the J high positions and the whole available set U₀. It constructs the p=0 choices as four-cliques of lines. For p=1 it generates possible six-sets by independent three-edge stars rather than extending a line; both methods cover every genuine six-set. Pairwise orthogonality, the two singleton edges and the sum constraint are checked. The program needs only the generated front transcript and the nine models, not the Python high-group results. `direct.py` verifies equality of every high-set row and the complete multiset of selected groups, then independently checks §§5–6 including all actual shifts. Its last line must give 42 selections, 11 unequal and 31 with no shift, and 7,936 translations.
