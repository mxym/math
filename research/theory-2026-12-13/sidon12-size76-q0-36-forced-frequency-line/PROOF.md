# The thirty large frequencies of the projected 36-side contain a binary line

Assume the hypotheses of [R](https://github.com/mxym/math/blob/3dda7ecbdc9639507fc3509affe1b80912d5db46/research/theory-2026-12-12/sidon12-size76-rank-ten-hyperplane-incidence/rank-preliminaries.md): a 76-point Sidon set in binary twelve-space of affine hyperplane width at most 45, nonzero point sum g, ambient polar rank ten on H=g⊥ and q(a)=0 for its nonzero radical element a. Here q(v) is half the evaluation weight on the original set, modulo two, for v in H. Use the 36+40 split. Suppose the 36-side projects to rank two in the ten-space X=ker a/⟨g⟩ after translating the sides separately into ker a. By R §2 this side must have true sum g, not zero.

Let W≤X be the image of the 36-side projected second-moment matrix. **Conclusion.** In Y=X/W, an eight-space, the two lists of sizes 36 and 40 are each without repetitions. Exactly thirty frequencies have 36-side Walsh magnitude twelve. They contain a binary line: distinct nonzero b,c and their sum. The two independent characters therefore partition the original 36-side into four parallel affine nine-space sections of sizes **18,6,6,6 or 12,12,12,0** in some order. The corresponding parallel sections on the 40-side have sizes **10,10,10,10**. These characters pull back from Y to ker a and are independent modulo a, so this statement also holds before translation. The result neither excludes rank two at size 36 nor reduces the overall upper bound.

The argument combines moment identities, the Type II additive code classification and a finite search using all possible quotient kernels. Only the triangle-free case of restricted rank six needs the classification and computation.

## 1. Restrictions on the eight-space

List the sections with n=40 and N=36 as in R: V is the unnormalized 36-spectrum on X*, U the 40-spectrum, β=(−1)^(V/4), α=(−1)^(U/4), σ=−αβ. In particular, both spectra are multiples of four and |U|+|V|≤12 at every nonprincipal character, by R §1. Thus σ has full polar rank ten, with mean κ=±1/32. From R §2 the mean of β is 1/2. Since β(0)=−1 and the inverse of β is supported on W with values ±1/2, that inverse is +1/2 at 0 and −1/2 at all other points of W. Hence β is negative precisely on Y*=W⊥ and α=σ on this slice. Write s for the restriction of σ to Y*, J for its normalized inverse on Y and r for its polar rank.

On Y let c,d be the projected lists of sizes 36 and 40. Let m,l count unordered pairs of distinct indices of c,d by projected sum, and let F=2l+m. Put

    Z={z∈Y*: U(z)=0 and |V(z)|=4}.

Here U,V on Y* are exactly the transforms of d,c. Away from zero on this slice, V has magnitude 4 or 12, U magnitude 0,4 or 8, and |U|+|V|≤12. Inspection gives the pointwise identity

    U²+V²/2 = 48+24s −64·1_Z +2176·δ₀.

The left-hand side is 58+F̂. Inversion on the 256 sites gives, on Y,

    F=17/2−10δ₀+24J−Ẑ/4,                                       (1)

where Ẑ is the unnormalized transform of the indicator of Z. Restricting a rank-ten alternating form by two dimensions costs at most four in rank, so r∈{6,8}. Since J(0) is 0 or ±2^(−r/2), at zero (1) says

    2l(0)+m(0)+|Z|/4 = −3/2+24J(0).

Thus J(0)>0. Rank eight forces l(0)=m(0)=|Z|=0. For rank six the right side is 3/2. This already excludes any repeated 40-side projection. A single repeated 36-side pair would give |Z|=2. But 24J is integral at all sites in rank six. Two distinct characters admit a point on which their signs differ, giving Ẑ=0 and contradicting (1) there. Hence both sides separately are ordinary sets on Y.

    r    mean(s)     |Z|      # {|V|=12}    # {|U|=8}    # {|U|=4}
    8      1/16        0            30            105           120
    6       1/8        6            30            107           112

The last counts follow by Parseval: 256·36=36²+255·16+128·30; U has magnitude four exactly on the negative sites of s and magnitude eight on all positive sites except zero, Z and the thirty magnitude-twelve sites of V. At r=6 equation (1) requires Ẑ≡2 modulo four everywhere. Equivalently the six distinct points have zero sum. All have s=+1 and none is the origin. They affinely span a four-flat: a proper nonempty even dependency would be a pair or the complement of a pair. Every nonzero vector in the four-dimensional direction space of that flat is represented by exactly one of the fifteen pair differences, since there is no four-point dependency.

## 2. Pair parity and six points

Write s=(−1)^Q and R₀=rad Q. The mean is positive so Q vanishes on R₀. In rank eight J=(−1)^(Q*)/16 where Q* is the dual hyperbolic quadratic with polar matrix the inverse of that of Q. Equation (1) gives m modulo two equal to Q*, since F at nonzero sites is 10 or 7 respectively.

In rank six put R₀=⟨u,v⟩. The support of J is R₀⊥, with values ±1/8. Then (1) gives

    m(y) ≡ 1 + #{z∈Z:z·y=1}/2 + 1_{R₀⊥}(y) mod 2.
    polar(m) = ∑_{z∈Z} zzᵀ + uvᵀ + vuᵀ.                           (2)

Indeed the weight on the six sites is even, and its halving has the indicated polar by the weight identity. The indicator of R₀⊥ is (1+u·y)(1+v·y). The first matrix in (2) is a nondegenerate bivector on the four-space L of differences of Z: translate one point to zero, take four others as a basis, and the sixth is their sum. This gives the identity matrix plus the all-ones matrix in those four coordinates.

Let A be the thirty sites of |V|=12 on Y*. From V²=16+128·1_A+1280δ₀ one has

    m(y)=10−#{z∈A:z·y=1}/2−10δ₀(y).

Therefore A has zero binary sum and polar(m)=∑_{z∈A}zzᵀ as well.

A further description of this same matrix uses only the points of c. Their moments of degrees zero to two vanish over the binary field because projection kills the original rank-two matrix. Let T_{ijk}=∑_{x∈c}x_i x_j x_k on distinct indices. In any chosen binary basis the (i,j) entry, i≠j, of polar(m) is

    ∑ T_I T_J

over unordered partitions of the six coordinates other than i,j into two triples I,J. To see this, sum m(y) times the product of those six coordinates of y modulo two. As m is quadratic, only the complementary quadratic term contributes. Expand the same sum over pairs in c: the endpoint terms contribute the sixth moment once since 36 is even. Each nontrivial unordered partition contributes the product of the corresponding two moments plus the same sixth moment, by removing the diagonal. The 31 nontrivial partitions cancel the endpoint term, and the only surviving products split as 3+3.

## 3. Plane counts

Call a four-subset a plane if it sums to zero in the given projection. Since there are no repetitions, the average fourth power of a Walsh sum in either space is 3·36²−2·36 plus 24 times the number of planes. On Y* this mean for V is 9,216, by the preceding table. On the other three cosets of Y* in X*, β is positive, so V takes only 0,±8. Each of these cosets transforms a signed copy of the same support c, with second moment 36 and fourth moment 2,304. Thus the number of planes is 225 in Y and 9 in X.

Let h_x count the X-planes through the lift of x∈c, and H_x the Y-planes through x. For any fixed nonzero element χ of the dual of W, split X=Y⊕W and write w_y for the label in W of each y∈c. On the χ coset the transform is that of the signed indicator f_χ(y)=(−1)^(χ·w_y) on c, zero off c. Cubing the transform gives 64 times itself. In physical space the ordered triple convolution at x contributes (3·36−2) f_χ(x) from repetitions, so, after multiplying by f_χ(x), the sum of the sign products over the Y-planes through x is −7. Adding the three χ identities gives 4h_x−H_x=−21. Thus

    H_x=21+4h_x,

and each nonzero W-sum is represented by 7+h_x planes through x, by inversion on W. In particular the three nonzero W-sums occur on 72 planes each (9+3·72=225). If two different X-planes had a common direction, together they would supply at least three different unordered pairs with that direction, even if they shared one pair: sharing both pairs would make the planes identical. But the bit along g gives only two true lifts for a direction, and true pair sums are distinct. Hence the nine X-planes have pairwise disjoint direction sets. Moreover the lift bit along g sums to one on each of the nine, so no odd subcollection can have even incidence at every point.

## 4. Zero-sum triples among the thirty frequencies

Continue with the notation above. In rank eight let n_i count nonzero directions y with m(y)=i. At any nonzero direction there are only eight true lifts of y inside ker a, so m(y)+l(y)≤8, by distinctness of the true pair sums across both sides. Thus (1) gives m≤6 at the 135 positive sites of the dual sign Λ=16J other than zero and m≤7 at the 120 negative sites. On the latter m is odd. Since the transform of Λ is 16s, s=+1 on A, and m̂=−10+64·1_A+640δ₀, one obtains

    ∑ mΛ=150,      ∑_{m odd} m=240.

Here ∑m=630. Also ∑m²=1980 by the 225 planes, each accounting for three unordered pair-of-pair coincidences. Let T count unordered triples of distinct elements of A with sum zero. Cubing the transform Â, which is 30 at zero and 4m−10 elsewhere, gives

    T=∑m³/24−275.

For even m the quantity m(m−2)(m−4) is zero except at m=6, where it is 48. For odd m the same expression is 6−3m plus an extra 24 at m=5 or 120 at m=7. Summing and using the two moments gives

    T=10+2n₆+n₅+5n₇.                                               (3)

In particular the only possible triangle-free A is in rank six.

In this and the next section the letter a is reused for a frequency of A, not the original ambient radical element. For any a∈A, let R_a be the set of points of c on the smaller side of a. Its size is 12; write ε_a=V(a)/12, so R_a is cut out by (−1)^(a·x)=−ε_a. If a,b,a+b∈A, the four cell counts on c are 18,6,6,6 or 12,12,12,0, according as ε_a ε_b ε_{a+b} is positive or negative, by inversion on those two characters; all four counts on d are 10.

## 5. Rank six if A contains no zero-sum triple

Assume now that A is triangle-free. Then for distinct a,b∈A we have

    |R_a∩R_b|=3+ε_a ε_b V(a+b)/4 ∈ {2,4}.

Let d_a be the number of neighbors b with intersection two. Consider the spectrum of R_a on its affine seven-space in Y. Its nonprincipal characters are indexed by pairs {v,v+a}, neither index zero. Up to sign the spectral value is

    (V(v)−ε_a V(v+a))/2.

At most one index can belong to A. When neither belongs, the magnitude is 0 or 4; when one belongs, say b, the magnitude is 12−2|R_a∩R_b|, namely 8 or 4. Thus the principal value 12 is the only value of this magnitude, and the number of sites of magnitude eight is exactly d_a.

Write p_a for the number of planes in R_a and t for the number of sites of magnitude four. The second and fourth moments give

    12²+64d_a+16t=128·12,
    12⁴+4096d_a+256t=128·(3·12²−2·12+24p_a).

Subtracting sixteen times the first equation gives p_a=d_a−3.

Let h_x be as in the preceding section, and k_x the number of R_a containing x. The formula for triple convolution on Y gives, at x∈c,

    106+6H_x = 16 + 180 + 6∑_{z∈A} ε_z (−1)^(z·x)

since V³=16V+128V·1_A+46080δ₀; inversion gives the first term 16, the constant 180 and the signed sum times six. Hence 30−2k_x=6+4h_x, or k_x=12−2h_x. Counting all intersections of R_a with the other 29 blocks gives

    116−2d_a=∑_{x∈R_a}(k_x−1)=132−2∑_{x∈R_a}h_x.

Thus d_a=∑_{x∈R_a}h_x−8. Each of the nine X-planes has even intersection with R_a since the four projected points of a plane sum to zero. Consequently d_a is even. Since d_a≥3 we get d_a≥4 for all a. Using ∑h_x=36 gives

    120 ≤ ∑ d_a = ∑ k_x h_x −240 = 192−2∑ h_x² ≤ 120.

Equality forces d_a=4 and p_a=1 at every a, and h_x=1 at every x∈c. In particular the nine X-planes project to a partition of c into nine four-point planes on Y. Each R_a meets these blocks in even sizes, so it has either four points on one block and two on four more, or two points on each of six blocks. A second full block is excluded by p_a=1.

## 6. Ten binary lines and a self-dual additive code

Still assuming no zero-sum triple in A, write the 36-point set in X as the disjoint union of the nine planes

    t_i + L_i,     0 ≤ i ≤ 8,

where the L_i are two-dimensional direction subspaces (called lines projectively). A center t_i is just a selected representative modulo L_i. The L_i meet pairwise only in zero by §3, and each meets W only in zero by injectivity on Y. Use W as the tenth line. Put D equal to the span of all ten lines. From here on d means 10−dim D, not the projected 40-side list.

For z in the dual of X the nine planes give

    V(z)/4 = ∑_{i : z annihilates L_i} (−1)^(z·t_i).

By §1 the right side is odd exactly when z annihilates W. Evaluate z on a basis of each of the ten lines, regarding the two bits as one quaternary symbol. The resulting binary-linear additive code C has dimension 10−d, since its kernel is the annihilator of D. It has even weight: the number of zero symbols on the first nine positions is odd exactly when the tenth is zero.

On a pair of bits (x,y) the nonzero indicator modulo two is x+y+xy with symplectic polar form. The ten-symbol weight parity is a nondegenerate quadratic form of plus type on 20 binary dimensions: it is a direct sum of ten anisotropic planes, so the Arf invariant is zero. The code C is totally singular. By Witt extension in this split space it lies in a totally singular code E of dimension ten. In particular E is its own symplectic dual. This is the trace-Hermitian duality on additive quaternary codes: on one symbol the binary alternating pairing is one for two distinct nonzero symbols and zero otherwise. A nonzero word in the dual of C of weight one or two would give a nonzero linear dependence from one or two of the lines, impossible. Thus E, contained in that dual and even, has minimum distance at least four.

In fact E has distance exactly four. Its projection onto any k≤3 positions is uniform by dual distance. With possible weights 0,4,6,8,10, the equations

    A_0=1,    ∑_w binom(w,k) A_w = 1024 binom(10,k) (3/4)^k,   0≤k≤3,

give the respective counts 1,30,300,585,108.

Use [Danielsen and Parker, Table 6](https://arxiv.org/pdf/math/0504522#page=12): there are 19 equivalence classes of Type II (even) self-dual additive quaternary codes of length ten and distance four. The equivalences are position permutations and at each position an arbitrary permutation of the three nonzero symbols. The latter are precisely the binary basis changes on a pair of bits.

We use this number, not a presumed identification of catalog labels. Both C++ sources contain the same 19 adjacency matrices G as ten row masks per matrix in `reps`. Each gives the code of pairs (x_i,(Gx)_i) for x in binary ten-space. Symmetry gives self-orthogonality, and the first components give dimension ten. The script `codes.py` checks symmetry, zero diagonal, even weights and distance four on the 1,024 words of each. For every weight-four word u form the multiset of

    ( |supp(u) ∩ supp(v)| , wt(u+v) )

over all weight-four words v including u. The multiset of these multisets is an equivalence invariant, and the script checks there are 19 distinct values. Thus the matrices do give a complete list. The replay script checks that their encodings agree across both sources.

Write B for the binary ten-space underlying these column models. The model lines M_i in B are spanned by the i-th unit vector and the i-th row mask of G. Once E has been identified with a representative, the map from the dual of X into the message space of E has rank 10−d. Transpose it: the resulting linear map from B to X sends the ten model lines to the nine L_i and W in some order, because independent symbol changes preserve each column span. Its image is D. Thus D is represented as B/K for a kernel K of dimension d. Necessarily

    K ∩ (M_i + M_j) = {0}                 for all i≠j,             (4)

since any pair of physical lines spans four dimensions. We try all ten choices of the marked position W. The other nine positions now have fixed names; the remaining tests are symmetric in those names when the data of the blocks are carried with them.

## 7. Quotient labels and the center constraints

Choose a splitting of X into D and the label space X/D of dimension d. Any nonprincipal character of this label space annihilates W and is constant on each of the nine planes. Its 36-side magnitude is four or twelve, and cannot be twelve: otherwise the corresponding smaller block R_a would contain three whole planes, contradicting p_a=1. For each label b write n_b for the number of centers over b. The spectrum of this multiplicity function is therefore nine at zero and ±1 elsewhere. Parseval gives

    ∑ n_b² = 1 + 80/2^d ≥ 9,

so d≤3. Inversion bounds each n_b between (10−2^d)/2^d and (8+2^d)/2^d. For d=1,2,3, integrality and total nine force multiplicity 8/2^d at each label with one extra copy at a single exceptional label.

A **common translation** shifts every center by the same vector; use this to put the exceptional label at zero. In a splitting X=D⊕F₂^d, every invertible linear map on the second factor extends by the identity on D. It preserves each of the ten physical lines, all the center constraints below and all relative label relations. Hence we may represent label assignments up to GL(d,2) on the labels, **without permuting the nine blocks**.

* d=1: choose the four nonzero positions, in 126 ways per mark.
* d=2: choose three zero positions. Partition the other six into three unordered pairs, choosing a partner for the first remaining position twice. GL(2,2) realizes every permutation of the three nonzero labels. This gives 84·15=1,260 per mark.
* d=3: choose a pair for the doubled zero. Bijectively assign the seven nonzero labels to the remaining ordered positions. Two such assignments are equivalent if and only if they have the same family of zero-sum triples: the third position of each pair determines its sum, so agreement gives an additive bijection fixing zero. Enumerating the 7! permutations and retaining one per such family gives 30, hence 36·30=1,080 per mark.

Here are the two tests on centers in X. All indices in a displayed sum are distinct. In the first test i,j are unmarked, and the third line L_k is allowed to be W.

    t_i + t_j                 ∉ L_i + L_j + L_k,                   (5)
    t_i + t_j + t_k + t_l     ∉ L_i + L_j + L_k + L_l.             (6)

Indeed a violation of (5) gives a pair from different blocks with projected sum in the third line. Sum zero means intersecting blocks. A nonzero sum in W contradicts injectivity onto Y. A nonzero sum in any other L_k already has two different pairs in block k, exhausting its two true lifts along g. This also accounts for two cross pairs sharing a block: equality of their sums would put a cross sum from the other two blocks in the shared block's direction space. A violation of (6) yields four points from four different unmarked blocks summing to zero. They form another X-plane, impossible since the nine planes of the partition are all the X-planes. These are necessary conditions only; no sufficiency for a true Sidon lift is needed.

Only equally labeled pairs need (5), and only zero-XOR label quadruples need (6). In those tests choose arbitrary representatives in B of the D-components of the centers and enlarge the right side to the corresponding sum of model lines plus K.

## 8. Full span: d=0

In `full.cpp`, the marked line is placed last, keeping the other nine in their listed order. The arrays `span` list the sums of up to four lines by position mask. For each unmarked i, `xid[i]` maps all 1,024 points to the 256 cosets modulo its direction line, and `repsY[i]` selects one point in each coset. The label space here is trivial.

For i>j and an earlier center x, `eq[i][j][x]` is the bit set of cosets for i satisfying (5) with j, intersecting the requirements for **all eight** possible third lines. For any four unmarked lines with largest index i, `forbid` is indexed by the mask of those four lines and by the class modulo L_i of the three earlier centers' sum. Its set bits are the cosets that **avoid** the forbidden sum in (6). The tests are well defined on these cosets because each tested span contains the line being quotiented out.

Translate all centers to put the first at zero. The residual common translations by L_0 preserve that first block. They act on the second center modulo L_1 by its orbit modulo L_0+L_1. In `eq[1][0][0]` the first available member of each orbit erases that orbit and is itself retained. All of (5),(6) are invariant under a common translation, so this is sufficient. No other centers are normalized.

The depth-first search intersects all the required masks with the newly assigned last index, one index at a time. Thus every required pair or quadruple is tested when its last index is to be assigned. Depth n counts calls with n centers fixed; for 1≤n≤8 the search enters only if at least one candidate for the next center is available (the initial mask at n=1 is nonempty here). A depth-nine call prints a witness to standard error and exits with status one. Summing over all 19·10 separate runs gives the following numbers of calls at depths 0 through 9; every run exited zero.

    0  190  8106  896635  47008728  241013566  2367195  4  0  0

## 9. Lower span: d=1,2,3

In `low.cpp` the ten lines remain in matrix order. The procedure `enumerate` uses the label assignments of §7; for each matrix there are 1,260, 12,600 and 10,800 assignments respectively, including the marked position. Each chart records a mask P of equally labeled unmarked pairs and a mask M of unmarked quadruples whose labels sum to zero. At d=3 there is only one such pair, used as a grouping key.

The procedure `kernel` enumerates (4) by the least nonzero vector a of K, then, if needed, its least vector b outside the span of a, then its least vector c outside the span of a,b. The comparisons with their translates by the preceding span impose exactly these choices. All 2^d−1 nonzero combinations must be available, meaning outside all 45 pair spans. No quotient equivalences are required.

### Preliminary tests

* For each pair, `qlab` uses six independent annihilating rows as a six-bit quotient by its model pair span. The 64-bit mask `okval` retains precisely the classes outside the images of all eight other lines. To meet (5) modulo K, a difference class and all its translates by K must be retained. The function `shift` permutes bits by XOR of the given six-bit class. Intersecting the mask with its shift for each kernel basis element successively gives the intersection over all of K. The resulting mask must be nonempty for every pair of P. At d=1 a zero second shift is harmless.
* For every quadruple of M, adding K to its span must not fill B. With d=1 filling is impossible. At d=2 only a rank-eight span can fill, precisely when all three nonzero kernel vectors avoid the span. At d=3 a rank-eight span fills if some two of the three basis vectors have independent images modulo that span, tested by avoidance for the two and their sum. A rank-seven span fills if all seven nonzero kernel vectors avoid it. Lower ranks cannot fill. The masks `m8` and `m7` record avoidance by rank; the mask `bad` assembled from them rejects a chart when it intersects M.

### Linear disequalities

For each passing kernel and chart assign one unknown ten-bit vector in B per unmarked center, allowing redundant representatives. For each remaining test, take a basis of the annihilator of the forbidden span enlarged by K. Nonmembership is equivalent to at least one of these basis forms taking value one on the left side. The procedure `gather` extracts independent forms from `dual` subject to `orth` (annihilating K); `dotrow` applies one such form to the sum of the chosen center variables. For (5) the annihilator involves **three** lines but the left side involves **two** centers; for (6) both masks are the same four positions.

Each disjunction of linear forms is stored as a clause. A row uses ten slots of ten bits, with the marked slot unused; bit zero is its constant term. A singleton quadruple clause is inserted as a forced equation, and an empty one fails. Put the remaining quadruple clauses and all eight third-line clauses per required pair on the list. The list fits the allocation: at d=1 at most 66+8·16=194; at d=2 at most 126+8·6=174; at d=3 at most 126+8=134.

The solver `feasible` reduces by highest pivot in a consistent binary system. The result is zero or one if forced, otherwise a leading unpivoted bit can still take either value. A forced one satisfies the current clause. If every form is forced zero the branch fails. Otherwise take an unforced remainder and insert the equation setting it to one, advancing to the next clause; on failure set it to zero and reconsider the same clause. Remove the new pivot on return. Each split is exhaustive and increases the rank of the branch system. A feasible leaf would stop that run with status one.

All 57 runs exited zero. Aggregates over the 19 matrices are:

    d   kernels    surviving   candidates     pass        visits
    3   4994570         0             0          0             0
    2    885779      2008         12366       4088         31288
    1     12615     12615      15894900    3864262     162526562

Here `kernels` counts (4), `surviving` counts kernels with some chart passing the preliminary tests, `candidates` counts **kernel/chart combinations** passing those tests, `pass` counts combinations reaching the remaining clause list after singleton equations, and `visits` counts recursive calls. No value in this table counts true Sidon sets.

The full and lower span computations contradict the partition forced by a triangle-free A in rank six. Together with (3) in rank eight this proves the conclusion.

## 10. Reproduction

Use a writable copy, Python ≥3.10 and GNU C++17 with libstdc++ (including its bitset search methods and unsigned 128-bit arithmetic). Keep assertions on.

```sh
sha256sum -c SHA256SUMS
python3 -BS replay.py small
python3 -BS replay.py
```

The middle command is optional. It checks the 19-code list and the original receipt bindings, then reruns matrix zero with mark zero for full span and all three lower spans on that matrix. It is a **sample only**. The last command checks these bindings and replays all 190+57 cases sequentially, comparing fresh stdout byte for byte and requiring zero status and empty stderr. In the original sequential runs with GCC 14.2.0, full span took about 62 seconds and lower spans about 69 seconds total (14, 15, 40 for d=3,2,1); the sample took about 4 seconds of run time. These wall times exclude compilation and depend on the machine.

Each block of `receipts.txt` binds the source SHA-256 and original executable SHA-256 to the input index pairs, SHA-256 of the individual stdout lines including final LF, exit statuses and stderr handling. The original full runs inherited stderr (`parent`); separate stderr files from the lower runs were all empty. The two logs interleave the actual stdout lines with `exit 0` records from the individual processes. Executable hashes are for provenance only, not required to match across toolchains. The two C++ files are standalone; the only external classification input is the 19-class count in §6, and the spectral setup uses R.
