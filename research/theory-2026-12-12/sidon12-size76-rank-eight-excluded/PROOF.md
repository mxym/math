# Excluding polar rank eight at size 76, width at most 45 and nonzero total sum

**Theorem.** Let P⊂F₂¹² be a Sidon set of size 76, meaning that all sums of two distinct points are different as the unordered pair varies. Suppose each affine hyperplane contains at most 45 points of P, and g=∑P≠0. On H=g⊥ put k(v)=#{s∈P:v·s=1} and q(v)=k(v)/2 modulo two. Then the polar rank of q is **not eight**.

This is a conditional structural restriction. In particular the proof does not rule out rank ten, zero total sum, wider sections or size 76 in general.

The [negative-bias proof](https://github.com/mxym/math/blob/0f2da7b2439375f265096ec67e543705d74f0a18/research/theory-2026-12-12/sidon12-size76-rank-eight-negative-bias-excluded/README.md) (see also its [erratum](https://github.com/mxym/math/blob/f8dcb5414134080e4c82db61c5dc942226a674c5/research/theory-2026-12-12/sidon12-size76-rank-eight-negative-bias-excluded/ERRATUM.md)), [zero-bias proof](https://github.com/mxym/math/blob/7aae22b26ec13745da3603406c295d2aeafb5b6f/research/theory-2026-12-12/sidon12-size76-rank-eight-zero-bias-excluded/README.md) and [even-part proof](https://github.com/mxym/math/blob/be442997ee72d88cb5f0b8403a890984cc45bf3b/research/theory-2026-12-12/sidon12-size76-rank-eight-positive-even-excluded/README.md) leave only mean sign +1/16 and eight odd parts at this rank. The [odd-part alternatives](https://github.com/mxym/math/blob/5d7ddcfc9ca264ecc5ed457279e99ab06941ec3e/research/theory-2026-12-12/sidon12-size76-rank-eight-odd-flat-line-or-zero/README.md), abbreviated O below, then require either a zero scalar or a line of flat labels. The three disjoint cases dealt with here are:

1. A zero scalar and no flat labels (§2).
2. A zero scalar and at least one flat label (§3, mode 0).
3. No zero scalar and a line of flat labels (§3, mode 1).

## Reproduction

Use GNU C++17 and Python 3.10+ with assertions enabled. Run from an unpacked copy:

    sha256sum -c SHA256SUMS
    python3 -BS check.py --gram
    mkdir replay && cd replay
    for p in nonflat reduce finish; do
      g++ -O3 -march=native -std=c++17 ../$p.cpp -o $p || exit 1
      ./$p > $p.log || exit 1
    done
    python3 -BS ../check.py > check.log || exit 1
    for p in zerowit.txt charts.txt maps.txt examples.txt nonflat.log reduce.log finish.log check.log; do cmp $p ../$p || exit 1; done

The short --gram command checks all 100 retained baselines and recomputes the full 9-by-9 Gram in true coordinates on 33 intermediate examples at every allowable origin. The first example for each residual budget in row 1 is printed. These are **positive matches for a necessary Gram test**, not Sidon sets. The full Python check also verifies every stored affine transport and all 1,024 rows in the final step of §2. It is not a substitute for the covering searches. The two flat modes have separate counts throughout. For standalone replay finish.cpp takes just charts.txt; nonflat.cpp and reduce.cpp need no input.

## 1. Notation, budget and inverse

Assume polar rank eight. Use X⊕R=H as in O, where R is the three-dimensional polar radical and dim X=8. Write q(y,u)=Q(y) with nonsingular polar form B on X, Ω={Q=1} of size 120, W=76−2k and h=⌊k/4⌋ modulo two. We use these consequences of O §§1–2:

    h(y,u)=1_{u=r(y)}+L(y)·(u+r(y))+c(y),

where r is affine and L componentwise quadratic. A scalar is the trace of a·L on Ω for 0≠a∈R, called its label. A flat label means this trace can be lifted to the indicator of an affine codimension-two flat in X. A zero scalar means a trace identically zero. Any scalar has precisely two quadratic lifts, differing by 1+Q. Any nonzero scalar has weight at least 24 on Ω, any nonflat nonzero scalar at least 36, and the weights are multiples of four.

**At most one label has zero scalar.** Make the single calibrated translation in the zero-bias proof §1, which changes L only by a vector times 1+Q and is valid for the radical directions here. For each 0≠a∈R the sign bias of Dₐh is half the sign bias of a·L: the two translated point indicators occupy two of eight positions. Bias +1/2 for Dₐh is impossible by the single-direction fourth-moment argument there, since q(a)=0 and the true one-side has sum zero and its complement sum g. Thus a zero trace must lift in this translation to 1+Q and not to 0. Two different such labels would sum to a label lifting to 0, impossible. In the two zero-scalar cases there are consequently precisely three distinct nonzero traces, the three nonzero elements of a binary two-space; each occurs twice.

Write f=1_{L≠0} on Ω, M=|f|. The number of zeros of W in a fiber on Ω is

    Z_y=1+2S(y),     S=f+t,

where t is 1 on T∩f and 3 on T∖f, zero elsewhere. Here T⊂Ω selects the higher of the two possible counts at each position (5 instead of 3 on f, 7 instead of 1 elsewhere). Put S=0 off Ω. We also identify indicators with supports. Write U(y)=(1,y)(1,y)ᵀ using columns, Gr(A)=∑_{y∈A}U(y) in F₂ and J=diag(0,B⁻¹). The affine-selector identity at r gives

    Gr(T)=J+Gr(f)=:K,                                             (1)

since on Ω the indicator of h(y,r(y))=0 is f+1_T. All these identities, including J by congruence, can be used in affine charts.

As in O, at the label (Bx,0)∈H* let m(x) count projected unordered distinct-point sums. Thus m≤2, e=m(0)≤1. Write d(x)=2−m(x) at nonzero x with Q(x)=0 and zero elsewhere; D=∑d. At such a nonzero x let jₓ count magnitudes twelve among W(x,u), and at zero put j equal to the corresponding count excluding u=0. The same energy and centering calculation in O gives

    M+|T|+2|T∖f|+2D+14e+8j=60;      D even if e=0.                 (2)

The top-left entry of K is zero since M is even: f has degree ≤6 before restriction to Ω, and in our cases degree ≤5 (two traces in the first two cases, the degree-three union in §3 and one more quadratic in the last), so Qf sums to zero modulo two. When K≠0 and its first row vanishes, |T|≥rank K+2, since all rows of the augmented column matrix then lie in the even-weight subspace, of dot-product rank |T|−2. Otherwise use |T|≥rank K. For K=J we have the stronger bound |T|≥12 by [the positive Gram lemma, §1](https://github.com/mxym/math/blob/884a0938ecac809b6d3c787e07be918a11b6b964/research/theory-2026-12-12/sidon12-size76-rank-eight-positive-even-parts/README.md). Denote the applicable lower bound by l(K).

All cases reaching our inverse checks have e=0. For true linear coordinates use χₓ(y)=(−1)^B(x,y), and hats for these unnormalized character sums. Then

    16m(x)=16−8S(x)−Ŝ(x)+2d̂(x)   ∈ {0,16,32}               (x∈Ω),
    8jₓ=36−Ŝ(x)−2d̂(x)+16d(x)      ∈ {0,8,…,64}      (x≠0,Q(x)=0). (3)

Indeed for A the character matrix on Ω one has A²=128I−8A, row sum eight and A d̂=8d̂ on Ω by the character sum 128[x=0]−8(−1)^Q(x). Averaging W² on each fiber gives A(m|Ω)=8−8S+d̂ as in O §3. Multiplying by (A+8I)/8 gives the first equation. At nonzero x with Q(x)=0 the positive-side contribution to m̂ is 14−d̂(x); the Ω contribution from the first equation is −8−Ŝ(x)+16d(x)−d̂(x) by the same character sum. Substitute into 16jₓ=60+2m̂(x) to obtain the second.

## 2. A zero scalar without flats

Order the three distinct nonzero trace weights w₁≤w₂≤w₃. Their sum is 2M≤120. Thus 36≤w₁≤w₂≤40 and M≥54. If F is a quadratic lift, then

    w=60−64(β(F)−β(F+Q)),

where β denotes mean sign. Neither lift has positive bias 1/2. For w=36 or 40 the two lift biases must be 1/4 and respectively 1/8 or 1/16: nonconstant quadratic biases are zero or signed powers of two with exponent minus half the polar rank. In particular each of the first two traces has a rank-four positive lift.

### 2.1. Complete simultaneous chart search

The search in nonflat.cpp works in the chart Qc(v)=v₀v₁+v₂v₃+v₄v₅+v₆v₇. A true vector x has chart coordinate x+o with Qc(o)=0; Q(x)=Qc(x+o), with 136 possible o. By [the chart and anchor argument, §4](https://github.com/mxym/math/blob/4fab4e5cc987adf46ee0cef304775aa3f4e96316/research/theory-2026-12-12/sidon12-size76-rank-eight-positive-constant-sum-excluded/README.md) expanded below, a rank-four positive lift in such a chart can be written

    F(x)=Q₄( (B(nᵢ,x))_{i=0}³+c ),    Q₄(u)=u₀u₁+u₂u₃,

where here x denotes a chart point and the four normals are independent. This follows by passage to its four-dimensional quotient, choice of symplectic basis there, and translation to remove the linear term. Put Nu=∑uᵢnᵢ. The sign transform of Q₄ is its own sign times four, so

    β(F+Qc)=(1/64)∑_u (−1)^E(u),
    E(u)=Q₄(u)+Qc(Nu)+c·u.

E is a four-bit quadratic vanishing at zero with respectively 12 or 10 ones for w=36 or 40. Of all 1,024 zero-constant quadratics, 35 and 168 meet these tests. For the **first** trace only, use the 720 symplectic basis changes in four dimensions, leaving two and three representatives respectively. Indeed in the sign expansion of F, a symplectic change of u alters Q₄ by a linear function absorbed into c. Its polar products determine those of the required nᵢ by the displayed equation for E. The routine anchor chooses independent vectors with those products and recovers the four phases by the equation on the unit vectors.

Any two such realizations are related by a symplectic map: split off hyperbolic pairs in their spans, extend the radical bases by partners in the complementary spaces, and complete the symplectic bases. Every symplectic T on X has an affine correction preserving Qc, since Qc(Tx)+Qc(x) is linear and can be cancelled by translating Tx; the remaining constant must be zero by the nonzero bias. Under n↦Tn this affine correction changes the phase of the normal by Qc(Tn)+Qc(n), exactly the change required by E. Thus both polar data and phases are accounted for.

The second trace is **not** normalized independently. Use all 200,787 four-dimensional normal spaces in reduced row echelon form. For such a basis N the sign expansion must have coefficient signs with exponents E(u)+Qc(Nu), where E is still a zero-constant quadratic of the specified weight after the general invertible substitution. Try all 35 or 168 such E. Invert the 16 signs, keeping tables with unnormalized transform entries all ±4 and taking their signs as the lift. This gives 3,084,480 and 14,676,984 choices respectively before matching with the first trace. Keep only pairs with the third weight at least the second and union size ≤60.

### 2.2. Small corrections and direct inverse

For each pair compute K from the union. The full conditional counts by M and rank are in nonflat.log (type 0 means weight 36 and type 1 means 40). The only rows satisfying M+l(K)≤60 are:

| M | rank K | Pairs | Compatible T | Origin trials | Pass the first equation of (3) |
|---:|---:|---:|---:|---:|---:|
|54|2|4,880|4,128|561,408|0|
|54|4|20,456|25,632|3,485,952|0|
|60|0|1,024|1,024|139,264|1,024|

Thus no restriction to M=54 or 60 was presupposed. Each row forces e=j=D=0: the slack after l(K) is below four and D is even.

For M=54 the first row of K vanishes (the binary union has degree at most four before multiplication by Q). A four-set of sum zero is a plane; a six-set of sum zero has affine dimension exactly four. Indeed six points in an affine three-space would leave two distinct points of zero sum there, impossible, and the zero sum gives the upper bound. If the augmented column matrix is C, then rank K≥2 rank C−|T|. Hence only four points at rank two and six at rank four are possible. Their affine direction is the image of the lower block of K, since it contains that image by zero sum and has the same dimension. Enumerate every coset, requiring all points in Ω, one off f in the four-point case and none off f for six, and check the full Gram. For M=60 take T empty. Evaluate the first equation of (3) at all 136 possible origins, with character kernel (−1)^B(x+o,y+o) on chart points x,y. The code writes every match to zerowit.txt (mode, M, o, the first two traces, a zero third component and the empty T, masks on the increasing 120 chart points). The extra origin assertion follows from §4.2 below.

### 2.3. Excluding all 1,024 matches

Use exactly the simultaneous centering from O §§2,4: the eight projected lists Cᵢ of x-coordinates, whose labels in H* are (Bx,i), are translated by their individual sums, an affine function of i. This is achieved by a common translation and shear, and each odd list now has sum zero. Allow multiplicities. The center r is now constant, and a translation of the part labels arranges L(0)=0 without changing centered sums or m. Hence the three component traces uniquely specify L in true coordinates: solve the quadratic equations on Ω and at zero. Here the third component is identically zero. At j=0 the size n₀ of the list indexed by i=0 is 13 for r=0 and seven for r≠0 by O §4.

On **every** row, with jₓ computed from the actual m, put

    Y={x≠0: Q(x)=0, jₓ=7, L(x)=0},    U_Y(v)=∑_{x∈Y}χₓ(v).

The direct checks in check.py give |Y|=15, minimum U_Y=−5, and maximum 15 attained only at zero. In detail the script checks Gr(f)=J in physical coordinates, recovers m by (3), and checks the equality 16jₓ=60+2m̂(x) independently of the direct jₓ expression.

For x∈Y the character sum V₀(x) on C₀ is ±7 or ±11. Indeed it is one eighth of the sum of the eight W(x,u). Up to an overall sign this is half the sum of (1−2[u=r])(1−4[u∈Hₓ]), where Hₓ contains the seven high magnitudes. The expression is then 3−14+4[r∈Hₓ]. Centering implies V₀(x)≡n₀ modulo four. For n₀=13 this gives

    −65 = 13·(−5) ≤ ∑_{v∈C₀} U_Y(v) = ∑_{x∈Y} V₀(x) ≤ 15·(−7) = −105,

impossible. For n₀=7 it forces every sum to be +7 by magnitude. Every entry of C₀ must then be a maximizer of U_Y, hence zero. This contradicts e=0, which forbids duplicate projected points within a list. The calculation covers all eight centers on each row.

## 3. The two flat cases

For the remaining cases we need only the union f, not the individual labels, once (1)–(3) have been obtained. We describe how reduce.cpp produces complete lists of those unions up to checked affine transport.

### 3.1. The common chart

Choose a flat trace P₀. In case 2 take it of minimum weight among the flat labels. In case 3 take a line of flat labels, and choose P₀ of minimum weight **on that line**. In affine coordinates (w,z) of lengths six and two, its lifting flat is the whole slice z=0. Write Ω_z for the slice of Ω at z and o=|Ω₀|. The following four charts are used; d₀ is an offset, unrelated to D.

| Rank h′ of the six-direction | d₀ | Chart Qc | Sizes in z=0,1,2,3 order |
|---:|---:|---|---|
|4|0|Q₄(v)+(z+d₀)·t, w=(v,t) of lengths 4,2|24,32,32,32|
|4|3|same|32,32,32,24|
|6|0|Q₆(w)+[z+d₀=3]|28,28,28,36|
|6|3|same|36,28,28,28|

Here Q₆ adds the product of bits 4 and 5 to Q₄. See the even-part proof §§2–3.1 for this chart calculation. Briefly, in rank six take the orthogonal complement and remove the linear term in w by translation; the total 120 forces exactly one 36-slice. In rank four split off the nonsingular four-space and pair the two radical directions with the outside coordinates. This leaves Q₄(v)+(z+d₀)·t plus an affine function of z after translating v. It must vanish at z=d₀ by the total count, so is removable by translating t. Any exceptional nonzero slice can be named 3 by a linear change of z (paired with inverse transpose on t in rank four). All active labels can be permuted if equal in size, and labels 1 and 2 can always be exchanged. These changes preserve z=0 as a slice.

For one additional quadratic trace on z≠0, its quadratic part in w is common across the three slices. The routine quotient visits all 2¹⁵ quadratic parts and keeps 17 representatives in rank four, seven in rank six. It uses the following generators:

* Toggle the quadratic part of Qc in w. Adding 1+Qc to the whole function does not affect its trace.
* Use symplectic transvections on the nonsingular block of w. Each has an affine correction preserving that block's quadratic by the nonzero-bias argument of §2.
* In rank four use all elementary shears adding a v bit to a t bit. More generally t↦t+Mv extends to (v,t)↦(v+h_z,t+Mv+r_z), with z unchanged. Choose h_z by B₄(v,h_z)=(z+d₀)·Mv. It is affine in z and zero at z=d₀. Cancel Q₄(h_z) by (z+d₀)·r_z with r_z affine, possible for any quadratic function zero at d₀.

All these operations apply to a single chart and are reversible. For a fixed representative try each of the 128 affine adjustments on each of the three slices independently, retaining distinct traces. This is complete even if the affine corrections on different slices were constrained: we only enlarge the possibilities. The extra line equation below transforms by the same invertible change on w, with its phase adjusted. All its nonconstant affine choices including both phases are tried, so no additional normalization of its direction or sign is used.

### 3.2. Zero scalar with a flat (mode 0)

The union f on Ω₀ is the entire slice. Outside it, f is exactly one more quadratic trace: the two nonzero traces other than P₀ (among the three distinct ones) agree there. Each has weight at least o, because nonflat weights are ≥36 and o≤36. Their weights sum to 2M−o, so require 2M−o≥2o. Try the three traces as above, keeping M≤60. The first row of K is zero by the degree-four union bound.

### 3.3. No zero scalar and a line (mode 1)

Let the three flat indicators lifting the line be P₀,P₁,P₂. Their binary sum vanishes on Ω, so as a function on X is 0 or 1+Qc. Its polar rank is at most 2+2+2=6, ruling out 1+Qc. Thus P₂=P₀+P₁ on the full space. The three affine supports each have 64 points, so |P₀∩P₁|=(64+64−64)/2=32. The intersection has affine dimension five. The two two-dimensional spaces of linear normals therefore span dimension three and meet in dimension one. Since the intersection is nonempty the shared normal has the same phase in the two defining systems: **they share an actual affine equation**, not merely a direction.

In the coordinates of §3.1 the shared equation is linear in z, vanishes at z=0 and is nontrivial. Its two allowed z-values are zero and one label z₀≠0. The other equation of P₁ must have a nonzero linear part on w, or both normal spaces would coincide. Thus outside z=0 the line's union consists of one nonconstant affine function restricted to Ω_{z₀}; write its weight as a. Take z₀=1 and, when there is a special nonzero slice, also z₀=3, by the permutations above. The weight sum of P₁,P₂ is o+2a, giving 2a≥o.

The whole line union has size u=o+a. The remaining four labels form a coset of the two-space of the line. At a point in its union precisely two of the four outside labels are one. Elsewhere all four agree and their common trace is that of a third independent label. Hence their weights sum to 2u+4(M−u). All four are nonzero traces, each of weight at least 24, so M≥24+u/2. This is the bound in reduce.cpp. Try a common quadratic part and all three affine adjustments as above; on slice z₀ take its ordinary union with the additional affine trace. For fixed z₀ and quadratic part it suffices to store each pair (a, resulting mask) once. The other two slices are still varied independently. In particular no phase on one of those slices has been chosen by a separate geometric change. The union f before restriction has degree at most five: the line union is the product of the shared affine equation indicator and the OR of two affine equation indicators, degree at most three, and the remaining trace has degree at most two.

### 3.4. The actual transports

After these tests we require M+l(K)≤60. For each mode and chart separately the retained union masks are compared by affine isometry. The signed Walsh colors and hash are search aids only. On a successful match the code constructs a linear P and shift w₀. It checks linearity and bijectivity, agreement of B, and directly on all 256 chart points v,

    Qc(Pv+w₀)=Qc(v),        f_new(Pv+w₀)=f_old(v).

In particular transporting o to Po+w₀ sends each physical vector v+o to P(v+o) and all characters to the corresponding characters. The affine map sends (1) by augmented congruence and preserves (2) and both equations in (3), with T and d transported by the same map in chart and physical coordinates respectively. **It need not transport the original scalar labels individually.** These are never used again in either mode; the remaining tests depend only on Qc and f. If a search is cut short, the union is simply retained as another row. No claim of a minimal orbit list is needed.

The data in maps.txt are mode, h′, d₀, four hexadecimal masks for the representative, four masks for its image, the translation and the eight basis images of the linear part. The independent checker verifies invertibility and the full two displayed identities for every match. The data in charts.txt are mode, h′, d₀, M, rank K, hexadecimal K and four hexadecimal masks. The masks index w within each slice z in order, bit zero least significant. K is packed as upper left, eight first moments, then the 28 off-diagonal pairs of the eight coordinates in lexicographic order. The remaining diagonal is determined by the first moments.

| Mode | h′,d₀ | Before rank bound | After rank bound | Actual transports | Retained |
|---:|---|---:|---:|---:|---:|
|0|4,0|611,057|6,010|5,973|37|
|0|4,3|100,944|523|511|12|
|0|6,0|93,973|1,628|1,598|30|
|0|6,3|14,365|27|24|3|
|1|4,0|410,623|5,000|4,991|9|
|1|4,3|22,106|621|616|5|
|1|6,0|112,388|4,032|4,028|4|
|1|6,3|0|0|0|0|

These are occurrence counts after the distinct-mask choices in §§3.1–3.3. There are 82 and 18 retained rows respectively.

## 4. Full four-slice completion and physical inverse

### 4.1. Recovering T

In finish.cpp all 100 input rows satisfy K≠0 and M+l(K)+14>60, so e=0. These facts are tested, not assumed. In the program D in the chart definition denotes d₀ and D0 later denotes the deficit D. Enumerate n_z=|T∩Ω_z| and c_z=|T∩(Ω_z∖f)|. Try all counts respecting the available sites in and out of f and satisfying

    ∑n_z≥l(K),     rem=60−M−∑(n_z+2c_z)≥0,     rem≡0 modulo four.

The last condition follows from (2) and the evenness of D. In partial enumeration the maximum subsequent total count is the count already taken plus the remaining budget (every site costs at least one). No bound rem≤4 is imposed here.

Use the actual bits z=(z₁,z₂) with z₁ low. The z₁z₂ entry of K gives n₃ modulo two; the two first moments give n₁+n₃ and n₂+n₃. The even total gives n₀ modulo two. In fact both z first moments are zero in these 100 rows; the code checks this. Put u_z equal to the XOR of the six-bit w on slice z, and let V,V₁,V₂ be the w,wz₁,wz₂ entries of K. Then for h=u₃ free over all 64 words,

    u₃=h,    u₁=h+V₁,    u₂=h+V₂,    u₀=h+V+V₁+V₂.

The routine Bank::build lists every choice of n_z−c_z sites in f and c_z outside it, all in Ω_z, grouping by u_z. Within that group retain the 15 pairwise w moments as a key, with all actual subsets under a key kept. For each h use the four groups above. Pair the groups in any order; match the XORs of the 15-bit keys of the first pair and last pair so that the complete XOR equals the w-pair block of K. There are no hash collisions in this step, since the whole key is the bucket index. Recompute the full Gr(T) and the cost on **every** match. Ordering and binomial estimates affect only the speed of building the lists.

| Mode | h′,d₀ | Count assignments | Pair entries processed | Matches rem=0 | Matches rem=4 |
|---:|---|---:|---:|---:|---:|
|0|4,0|7,111|14,300,206|506,217|11,805|
|0|4,3|565|211,488|448|0|
|0|6,0|1,621|1,765,671|4,638|96|
|0|6,3|12|726|0|0|
|1|4,0|333|136|0|0|
|1|4,3|32|0|0|0|
|1|6,0|2|0|0|0|
|1|6,3|0|0|0|0|

There is no match with rem≥8, checked by an assertion after assembling each full Gram. Thus mode 1 is finished already. In mode 0 there are 523,204 matches in 28 of the 82 rows; the 511,303 with rem=0 force D=0 and the 11,901 with rem=4 force D=2. Both force j=0.

The file examples.txt gives one actual T for every nonempty (row,D) combination, as the one-based row index of charts.txt, D and four hexadecimal masks. For instance, for the **same** first baseline at M=36 one gets these two intermediate matches, using decimal chart point labels w+64z:

    D=0: 67 99 135 151 195 199 210 218 223 226 232 233
    D=2: 3 7 11 12 13 14 88 120 168 184 216 232

The short Python check takes the parity support of S and builds the full augmented Gram of its actual vectors v+o separately for every chart zero o. It checks J, without using the C++ packed-key search for that physical calculation.

### 4.2. Origins and deficits

For completeness here is why the unknown origin need not be tried independently of the deficits. For any integer list N on X write

    L_N(x)=∑_y N(y)[B(x,y)=1].

Use physical coordinates first and put N=S−2d. The first equation of (3), reduced modulo eight, gives L_N(x)≡2 modulo four on Ω because ∑N=60−4D and D is even. In particular L_N is even everywhere: its parity is linear and Ω spans. Therefore L_N/2 modulo two is quadratic, by polarization (the polar form is ∑_y N(y) B(x,y)B(x′,y) modulo two). It equals Q on Ω and at zero. By the two-lift property in §1 we conclude

    L_S(x)/2 + L_d(x) = Q(x) modulo two for every x.

Let S_c now denote the chart table and b the XOR with repetitions of all physical d sites. Changing from chart points v to v+o does not change L_S/2 modulo two: if B(x,o)=1 the count is replaced by its complement in ∑S=60−2D, a multiple of four. Since Q(x)=Qc(x+o)=Qc(x)+Qc(0)+B(x,o), we get

    B(x,o+b)=L_{S_c}(x)/2+Qc(x)+Qc(0) modulo two.                   (4)

The right side at the eight unit vectors determines a unique candidate a=o+b by nonsingularity. Using a as a candidate even if (4) were inconsistent at some other vector would retain extra cases only.

* With D=0 the origin must equal a. Reject if Qc(a)≠0. Of 511,303 matches, 221,478 pass this test. All fail (3) within the first 31 nonzero physical labels.
* With D=2 try every one of the 136 chart zeros o, and all unordered lists x₁≤x₂ of nonzero physical sites satisfying Qc(xᵢ+o)=0 and x₁+x₂=a+o. Repetition is allowed. This makes 57,845,340 tests. None passes (3).

The chart transform is converted to the physical transform at x by multiplying by χₓ(o); the local term is at chart point x+o. The two equations use the identical origin and the identical deficit sites, terminating a trial at its first violation. In finish.log, valid counts the D=0 cases passing the origin test plus all D=2 cases, go counts those reaching the full inverse routine, and tests counts calls to it including repeated-site choices. The sums are 233,379, 11,901 and 57,845,340 respectively.

This closes both flat cases and hence the theorem under exactly the stated hypotheses.
