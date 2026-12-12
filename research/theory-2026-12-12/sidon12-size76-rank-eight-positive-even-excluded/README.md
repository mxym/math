# Positive polar rank eight forces odd parts in the width-45 Sidon problem

Author: Zhang, Yongxian.

**Theorem.** Let P be a binary Sidon set of 76 points in dimension twelve, all its affine hyperplane sections of size at most 45, with g=∑P≠0. On H=g⊥ write k(v)=#{s∈P:v·s=1}, W=76−2k and q=k/2 modulo two. Suppose q has polar rank eight and mean sign +1/16. Then **all eight parts of P indexed by evaluation on the polar radical R have odd sizes**.

The parity of the parts is common, and the [rank-three and missing-zero exclusion](https://github.com/mxym/math/blob/884a0938ecac809b6d3c787e07be918a11b6b964/research/theory-2026-12-12/sidon12-size76-rank-eight-positive-even-parts/README.md), the [constant-sum exclusion](https://github.com/mxym/math/blob/4fab4e5cc987adf46ee0cef304775aa3f4e96316/research/theory-2026-12-12/sidon12-size76-rank-eight-positive-constant-sum-excluded/README.md), and the [rank-one proof](https://github.com/mxym/math/blob/d3996838de05f3c084d925988ad1114fb8d984fa/research/theory-2026-12-12/sidon12-size76-rank-eight-positive-rank-one-excluded/README.md) leave only rank two of the affine zero-label sum map in the even case. The new result here excludes **that final rank**. It does not exclude all odd cases, polar rank ten, wider sections, or 76 points without restrictions.

## Reproduction

Use GNU C++17 with assertions on, and Python 3.10+. No external solver is used.

    sha256sum -c SHA256SUMS
    mkdir replay && cd replay
    for p in saturated reduce low high; do
      g++ -O3 -std=c++17 -march=native ../$p.cpp -o $p || exit 1
      ./$p > $p.log || exit 1
    done
    cmp cases.txt ../cases.txt
    python3 -BS ../selector.py > selector.log
    for p in saturated reduce low high selector; do cmp $p.log ../$p.log || exit 1; done

The saturated branch is independent. The low and high branches both use cases.txt from reduce.cpp; only low also needs the selector test. To replay either from the fixed intermediate file, compile and run it in the directory containing cases.txt. Running selector.py there reads cases.txt and low.log, verifies the chart moments and the low-budget inverse outputs, and performs the remaining selector exclusion.

## 1. Common notation and three seven-sections

Use [the rank-one proof, §§1–2](https://github.com/mxym/math/blob/d3996838de05f3c084d925988ad1114fb8d984fa/research/theory-2026-12-12/sidon12-size76-rank-eight-positive-rank-one-excluded/README.md) for the physical coordinates, energy, and slice lemmas. The statements used from there do not require that the zero-label sum have rank one. We summarize them to make the case split explicit.

Write H=X⊕R where dim X=8, dim R=3 and q(y,u)=Q(y), since nonzero bias implies q vanishes on R. Put B equal to the polar form of Q, Ω={Q=1}, |Ω|=120, and χₓ(y)=(−1)^B(x,y). Hats are unnormalized character sums on X. Part sizes have common parity by inversion on R at any y∈Ω: W(y,u)/8 is zero or ±1 and the same nonzero count gives each transformed sum modulo two. Suppose all are even. For the affine extension of the zero-label sum

    ℓ(y)=∑_{u:W(y,u)=0} u      (y∈Ω),

we need consider only rank two with zero in the image. Write ℓ(y)=(z₁,z₂,0) in a basis of R; denote the pair by z. Put Y_z={y:ℓ(y)=(z,0)}, Ω_z=Y_z∩Ω and o_z=|Ω_z|.

Make the single translation of [the derivative lemma, §1](https://github.com/mxym/math/blob/7aae22b26ec13745da3603406c295d2aeafb5b6f/research/theory-2026-12-12/sidon12-size76-rank-eight-zero-bias-excluded/README.md), so every nonzero radical direction has a true-zero-sum one-side and complementary sum g. With h=⌊k/4⌋ modulo two we then have on the full space

    h(y,u)=1_{u=0}+1_{u=ℓ(y)}+G(y)·u+C(y),

where G is componentwise quadratic. This follows by matching the quadratic coefficients in u, as in [the input note](https://github.com/mxym/math/blob/884a0938ecac809b6d3c787e07be918a11b6b964/research/theory-2026-12-12/sidon12-size76-rank-eight-positive-even-parts/necessary-zero.md); the matching is global because those coefficients are affine and Ω affinely spans X. The only derivative restriction needed is that Dᵢh cannot have mean sign +1/2 for any nonzero radical i. The assertion applies here by the same single-direction hypotheses: q(i)=0, the two true sums above, and width at most 45.

On Ω, h indicates Walsh zeros. Write S(y) for half the number of zeros in the fiber, and zero outside Ω. In ordinary integers,

    S=2f₀+4b₀ on Ω₀,    f₀=1_{G≠0};
    S=1+pᵢ+2b₁ on Ωᵢ for i≠0,    pᵢ=i·G.

Here we identify i with (i,0) in R. The indicator b₀ is supported where f₀=0 on Ω₀ and b₁ where pᵢ=0 on the active slices. This follows by toggling labels 0 and ℓ in the affine part. Use m₀=|f₀|. For each of the three nonzero labels i in the image set

    vᵢ=|pᵢ∩Ω₀|,     wᵢ=|pᵢ∩Ωᵢ|,     Lᵢ=(o₀+oᵢ)/2−20.

Every trace pᵢ in this display is taken on **one actual seven-space Y₀∪Yᵢ in the same ℓ coordinates**. On it Dᵢh=pᵢ identically; off it Dᵢh is balanced in u since the four toggled labels are distinct. Thus either

* vᵢ+wᵢ≥Lᵢ (12 on a balanced seven-space, 8 otherwise); or
* vᵢ+wᵢ=0, in which case pᵢ equals 1+Q **as a whole function on that seven-space**.

Indeed the quadratic trace lemma gives the weight bound and says a zero trace lifts only to 0 or 1+Q there. A zero function on the seven-space would give the prohibited full derivative bias +1/2 because of balance on its complement. The conclusion concerns this seven-space, not all of X. All three traces cannot vanish: on Y₀ the three functions sum to zero and 1+Q is not identically zero.

Let m(x) count unordered distinct-point sums projected to H* at (Bx,0). Write e=m(0)≤1, d(x)=2−m(x) for x≠0 with Q(x)=0, zero elsewhere; D=∑d. Write j for the number of nonprincipal radical magnitudes 12 and jₓ for their number in a nonprincipal Q(x)=0 fiber. By Sidon every m(x)≤2. From the energy and parity identities in the rank-one proof,

    D≡e mod 2,     ∑S=120−2D−14e−8j,
    2m₀+∑wᵢ+4|b₀|+2|b₁|+2D+14e+8j=o₀.                         (1)

The two pointwise inverse conditions are

    16m(x)=24−8S(x)−Ŝ(x)+2d̂(x)−2e ∈ {0,16,32}             (x∈Ω),
    8jₓ=32−Ŝ(x)−2d̂(x)+16d(x)+2e ∈ {0,8,…,64}       (x≠0,Q(x)=0). (2)

For example, the transform on Ω has matrix A satisfying A²=128I−8A; averaging W² over R first gives A(m|Ω)=12−e−8S+d̂, and the first equation follows by applying (A+8I)/128. Substitution into the complementary transform gives the second. This uses the physical x on both sides, not independently relabeled spectra.

### The budget split

We have ∑Lᵢ=o₀. Also ∑vᵢ is twice the union size of the three traces on Ω₀, so ∑vᵢ≤2m₀. Call a label *vanishing* when its trace on the whole assigned seven-space vanishes.

| Vanishing labels | Necessary data on Ω₀ | Remaining budget |
|---:|---|---|
|0|f₀ is exactly the union|All three weights attain Lᵢ; b₀=b₁=d=e=j=0.|
|1|The other two traces coincide there; use their support as a lower bound on f₀.|After this union and the active pᵢ, at most Lᵥ/2≤6 units remain, where v is the vanishing label.|
|2|f₀ is a single quadratic trace. The one remaining active trace is affine and nonzero.|After taking f₀ exactly, at most 12 units remain.|

For the third row, the two vanishing scalars both equal 1+Q on Y₀; the other scalar is identically zero on Y₀. Hence its restriction to its own parallel slice is affine. For a nonconstant affine function on a six-space with restriction rank h′ of Q, the weight inside Ω_z is at least o_z/2−16·2^(−h′/2), by the quadratic bias bound. The nonzero constant is immediate. The four charts below give minimum at least eight and o₀ minus this lower bound at most 24 (when o₀=36 the other sizes are 28 and h′=6, so the lower bound is 12). In both nonsaturated rows let S* denote the baseline using the indicated inactive support, taking neither b₀ nor b₁. The remaining budget is

    r=(120−∑S*)/2,     S=S*+2δ,     ∑(δ+d)+7e+4j=r.             (3)

All relevant r are even: vᵢ+wᵢ is a multiple of four on a seven-space. In the two-vanishing case m₀ is even, since it is the trace of a quadratic on a six-space cut by a quadratic; parity vanishes by degree. In the one-vanishing case 2|supp pᵢ∩Ω₀| is the sum of the three v values.

## 2. Four charts and exact saturation

Number the bits of a word from zero. In a chart the low six bits are denoted w, and the high two are z. Use Qₖ for the sum of adjacent pair-products on k bits. The polar rank h′ on the common six-dimensional direction is four or six. The four possibilities for the affine chart quadratic Qc are as follows. The code calls the offset d₀ below D; this is unrelated to the deficit D of (1).

| h′ | d₀ | Qc | (o₀,o₁,o₂,o₃) | (L₁,L₂,L₃) |
|---:|---:|---|---|---|
|4|0|Q₄(v)+(z+d₀)·t, w=(v,t) of lengths 4,2|(24,32,32,32)|(8,8,8)|
|4|3|same|(32,32,32,24)|(12,12,8)|
|6|0|Q₆(w)+[z+d₀=3]|(28,28,28,36)|(8,8,12)|
|6|3|same|(36,28,28,28)|(12,12,12)|

To see coverage, in rank six take an orthogonal complement to the common direction, hence no mixed terms in suitable coordinates. An affine translation removes the linear part in w, leaving Q₆ plus a function of z. The 120 points force exactly one 36-slice. In rank four split off the nonsingular four-space and pair the two radical directions with two external coordinates. In symplectic coordinates this gives Q₄+(z+d₀)·t plus an affine function of z after eliminating the linear part in v. At z=d₀ the additional constant must be zero by the total count, since the other three slices have size 32. A translation in t removes the affine remainder. Any nonzero exceptional label may be named 3 by a linear change of the two label bits. Such changes are accompanied by the same basis change in R; G transforms as a covector. With exceptional label 3 fixed we may still exchange labels 1 and 2. When all three active sizes agree all three labels can be permuted. These permutations preserve the chart (in rank four use the inverse transpose on t).

The true linear vector of chart point y is x=y+o with o ranging over **all 136 chart zeros** of Qc. Thus Q(x)=Qc(x+o). B is the chart polar form, pairing adjacent bits in rank six and the first four bits adjacently and the two t bits with z in rank four. This is the routine paired. The origin is transported with every affine chart change.

In the saturated branch, equality in the seven-space weight lemma requires a bias sum of 5/8 for the two quadratic lifts differing by 1+Q. The exponents are nonconstant and have polar ranks summing to at least six. A simultaneous positive bias for ranks two and four is impossible: their radicals would meet in the radical of Q, giving a product of biases equal to the nonpositive bias of 1+Q. Thus the two positive biases must be 1/2 and 1/8. The lift with bias 1/2 is the indicator of an affine codimension-two flat, by passing to its two-dimensional polar quotient. This proves completeness of the following enumeration in saturated.cpp.

On each seven-space use w and the bit distinguishing Y₀ from Yᵢ. Enumerate the two least nonzero masks in each two-space of linear equations, trying all four phases. Keep the distinct trace pairs of total weight Lᵢ, then match three traces whose inactive XOR is zero. Every accepted triple enters (2), with its forced inactive union and **no corrections**. No further geometric identifications are made.

| h′,d₀ | Trace-pair choices for i=1,2,3 | Matched triples entering inversion | Full origin trials | Survivors |
|---|---|---:|---:|---:|
|4,0|315, 315, 315|234,180|31,848,480|0|
|4,3|2,016, 2,016, 315|272,880|37,111,680|0|
|6,0|315, 315, 2,016|22,680|3,084,480|0|
|6,3|2,016, 2,016, 2,016|1,648,458|224,190,288|0|

Every trial tests the necessary conditions and stops at its first violation.

## 3. Vanishing branches: the 643 physical baseline rows

In reduce.cpp, van denotes the unique vanishing label when there is one and the unique nonvanishing label when there are two. We take van=1 unless a special active slice exists, in which case we take van=1 and 3 separately by the label symmetries in §2.

### 3.1. Common quadratic parts

In the one-vanishing case the two other scalars agree on Ω₀, and differ on all of Y₀ by 1+Q. Their quadratic parts in w are therefore the same modulo the quadratic part of Q on the common direction. Replacing either by itself plus 1+Q does not change any trace, and we may take one common quadratic part. We try all affine adjustments independently on the three pertinent slices (inactive and the two active nonvanishing ones), requiring each assigned seven-weight to be at least its Lᵢ. In the two-vanishing case the sole quadratic to enumerate is the remaining component of G on Ω₀. All affine adjustments on that slice and all affine traces on the one nonvanishing active slice are used. In both cases discard negative budgets in (3).

In w there are 15 pair coefficients. Toggle the quadratic part of Q and use the following generators for the common quadratic part, with affine terms ignored. In rank six take symplectic transvections of w; in rank four take symplectic transvections of v and the eight elementary shears adding a v bit to a t bit. Their actions on quadratics are computed by evaluation at basis vectors and pairwise sums. The routine quotient visits **every** 15-bit mask, keeping 17 representatives for rank four, seven for rank six. There is no need for the group to be full.

These operations are legitimate on the common chart, not independent changes on different slices. For a transvection T, its action on the corresponding nonsingular quadratic Qₖ has an affine correction w↦Tw+h preserving Qₖ: the difference is linear before adjusting by h; after cancelling it the constant is zero by equal nonzero biases. For a shear t↦t+Mv in rank four take w↦(v+h_z,t+Mv+r_z). Choose h_z by B₄(v,h_z)=(z+d₀)·Mv. It is affine in z, with h_{d₀}=0, and the remaining term Q₄(h_z) can be cancelled by (z+d₀)·r_z for affine r_z, since it is a quadratic function vanishing at z=d₀. This proves the extension over all four slices. The changes preserve Qc and the complete pair z, transporting o as well.

### 3.2. Intervals, Gram and exact transports

We use the following parts of §§3, 5.2–5.3 and 6 of [the rank-one proof](https://github.com/mxym/math/blob/d3996838de05f3c084d925988ad1114fb8d984fa/research/theory-2026-12-12/sidon12-size76-rank-eight-positive-rank-one-excluded/README.md), now with the current B and the actual two-bit z. They depend only on (1)–(3).

* Set u=δ+d with u(0)=0. At x≠0 allow 0≤u(x)≤2−S*(x). With two vanishing labels, f₀ is exact so an inactive correction on Ω₀ can only be a double. The nonlocal change to (2), including ±2e but not the local ∓16u(x), is bounded by 2r. At each site take the minimum local correction placing the expression within 2r of a permitted value, and require the sum of these minima at most r.
* For an augmented column write U(y)=(1,y)(1,y)ᵀ and put J=diag(0,B⁻¹), over F₂. Write Gr(T)=∑_{y∈T}U(y), including repetitions. A necessary Gram equation in chart coordinates is

      ∑ₓ u(x)U(x+o) = K + εJ + eU(o),    ε=((D+3e)/2+j) mod 2.  (4)

  In detail, let N=δ−d, L_N(x)=∑ᵧN(y)[B(x,y)=1]. On Ω, reducing the first equation of (2) modulo 16 and using (3) yields

      L_N(x) ≡ (r−12+Ŝ*(x)/2+4S*(x))/2 − (D+3e+2j) mod 4.

  The offset in parentheses may be replaced by 2εQ(x). Recover K from the first term as follows: solve for its reduction modulo two as a linear function on Ω; subtract that linear combination with the bits lifted to integers, halve, and solve modulo two for a quadratic with zero constant. Each solve is unique if possible (the only quadratics vanishing on Ω are 0 and 1+Q, by the rank-eight bias argument of the rank-one proof). Indeed B(x,y) modulo four equals the sum of bits xᵢ(By)ᵢ minus twice all pairwise products of those bits. Thus the first solve recovers the first moments of By, and the cross coefficients of the second give the second moments up to εB. Pair the bits back to y, put the first moments also on the lower diagonal, augment with top left zero, then translate by o; this gives K. The true upper left is e by (3), giving the last term in (4). J is unchanged by translation.
* For a packed Gram M denote by l(M) its rank, increased by two if M is nonzero with zero first row. This lower-bounds the number of columns: in the latter case the number n is even and all rows of the column matrix lie in the even-weight subspace, with dot-product rank n−2. Try both ε values (only zero if r=0) and both e when budget permits. Keep cases with l(K+εJ+eU(o))≤r−7e. This screen may retain extra rows.
* The isomorphism code merges only within a fixed chart, van value and number of vanishing labels. It tests an invertible linear map P of **true** coordinates. The hash and color classes including Ŝ* only suggest matches. On every successful match checkmap tests bijection and linearity on all 256 points, and equality of Q, the full two-bit ℓ label z and S* under that same map. In particular we do not merely preserve the active/inactive split. The chart change is y↦P(y+o_old)+o_new. The code applies this very change by augmented congruence to K and tests equality with the new K, as well as preservation of r. Thus it preserves B, hence the physical label (Bx,0) under the induced map, all equations on the remaining sites and the affine selector problem below. Stopping a partial basis search early can only keep an extra row.

There are 102,151 baseline occurrences before choosing the origin, 13,892,536 origin trials, 790,846 after the interval test (all passing the two solves) and 763,014 after the rank test. Of these 762,371 are removed by actual verified transports. The resulting 643 rows need not be inequivalent.

| Vanishing labels | r=2 | r=4 | r=6 | r=8 | r=10 | r=12 |
|---|---:|---:|---:|---:|---:|---:|
|1|9|115|75|0|0|0|
|2|0|239|127|37|28|13|

There is no retained r=0 row. This is an output of the tests, not an assumed exclusion. In cases.txt the fields are h′, d₀, van, number of vanishing labels, four hexadecimal masks in z order (inactive baseline support and the three active pᵢ traces), origin o, r and hexadecimal K. Each mask indexes the six-bit w. K uses bit zero for its upper left, bits 1–8 for first moments and the remaining 28 bits for off-diagonal pairs of the eight coordinates in lexicographic order. The Python checker expands each K directly into a formal sum of U columns and checks the linear-carry equation modulo four on all of Ω in physical coordinates.

## 4. Budgets through eight: inverse first, selector second

### 4.1. Finding the inverse matches

For each of the 602 rows with r≤8, low.cpp uses exactly the Gram-completion algorithm in §6 of the rank-one proof. Here are the details needed for the current input. For e,ε∈{0,1} take all single-site counts t=e,e+2,…,r−7e. Only sites with capacity at least one are eligible; in the two-vanishing case no inactive Ω site is eligible as a single. Let M be the right side of (4). If C has the t single-site augmented columns in the chart, then CCᵀ=M, since doubles cancel. Require l(M)≤t.

With k=rank M, the column span contains im M and has dimension at most floor((t+k)/2), by the rank inequality for a product. If k=t, recursively take an eligible augmented column in the current image, requiring each removal to lower rank by exactly one, in increasing physical order. Otherwise enumerate all extensions of im M to that maximum dimension, using reduced row echelon bases in its standard nonpivot complement. Within each, choose subsets of size t with Gram M. Split the increasing list into ordered halves and match full XOR keys (the hash alone is never the criterion). In this second case t is even: e=1 allows t=1 only, when k=1. The augmented columns available in an extension number at most 64, also checked at runtime.

For each single support and j≥0 leaving n=(r−7e−4j−t)/2≥0 double sites, try their count c at Q=0. Check D parity and ε exactly. With n>0, the nonlocal double-site contribution to the first equation of (2) is

    4(2c−n)−8B(x,X) modulo 16,

where X is the physical XOR of the double sites. Obtain X using eight independent x in Ω and check all of Ω. Try increasing double lists with that XOR and count c, avoiding the singles and using only sites of capacity two. Finally apply both equations of (2). The log records every passing occurrence by row number, e, t and nonzero u(x) in true coordinates. Counts include possible repetitions from different extensions.

There were 4,699,151 single-support occurrences, 2,316,624 budget/parity assignments, 6,331 passes of the XOR test among assignments with doubles, and 2,532,050 completed tests. Precisely **816** passed (2). These are not Sidon examples.

### 4.2. A shared quadratic selector

For every affine map r′:X→R, let E(y)=h(y,r′(y)) on Ω, zero elsewhere. By [the affine selector identity, §1](https://github.com/mxym/math/blob/884a0938ecac809b6d3c787e07be918a11b6b964/research/theory-2026-12-12/sidon12-size76-rank-eight-positive-even-parts/README.md),

    Gr(E)=J,       |E|≥12.                                      (5)

The lower bound holds for any subset of Ω with Gram J. Translate u by a single affine r′(y); this adds ℓ×r′ to G, by expanding the quadratic terms, and the resulting value at u=0 is E. A multiple of 1+Q can be added to any component of G when only its trace on Ω is needed. These changes are used **after** applying the true derivative restriction of §1, not before it.

Choose a vanishing label s as first basis vector of the image, and any independent image label as second (use the other vanishing label if there are two). Write z=(a,b) in this basis. On b=0 the first component equals 1+Q as a function. Subtract it, leaving bL for an affine L, then take r′₃=L. We have G₁=0 on Ω. On the active slices with b=1, G₂ is now the specified pᵢ. On Ω₀, G₂ is the common baseline scalar in the one-vanishing case and zero in the two-vanishing case. The remaining slice with z=s has no prescribed G₂. The third component can be taken to depend only on w, because any difference from its restriction at z=0 is a sum aL₂+bL₁ with affine coefficients. These are removed by r′₁,r′₂ without changing the first two components.

For each passing record, selector.py recomputes (2) without using the C++ support-search routine. It solves for **all** quadratic G₂ with the specified traces and keeps the distinct traces on Ω. For each such choice it solves a linear problem in a single quadratic G₃(w) and free selector values:

* On Ω₀ with G₂=0 require G₃=[S=2], since S=2 exactly when G≠0. Where G₂=1 on Ω₀ this is already a weight-four position.
* All S=2 sites have free E values. Inactive S=0,4 give E=0,1 respectively.
* At an active site with S=1 or 3 we have E=[G₂=0](1+G₃)+[S=3] over F₂. Indeed at weight two the toggled pair remains exactly when G=0, and weight six complements the choice.

After the inactive linear constraints, take a particular solution for G₃ and all homogeneous generators. Multiply by the indicated fixed mask and test (5) modulo the span of their Gram contributions and the free U columns. This checks one compatible affine selector on the **same** chart and all slices. None of the 816 occurrences is compatible.

## 5. Budgets ten and twelve: two simultaneous Grams

The remaining 41 rows are **all** two-vanishing, with d₀=3 and zero inactive baseline support. These are outputs, checked in the code, not further restrictions on the input.

### 5.1. A second, small multiset

On Y₀ the third component vanishes on Ω₀, so equals 0 or 1+Q there as a function on Y₀. Indeed for a quadratic F vanishing on Ω₀ the biases of F and F+1+Q on this six-space sum to o₀/32. If o₀=36 this exceeds the maximum for two nonconstant functions. If o₀=32, two nonconstant functions would both have bias +1/2, so their rank-two polar forms would sum to the rank-four polar form of Q on the slice. Their radicals would intersect exactly in its two-dimensional radical. Both functions would be constant along those directions, contradicting that Q is balanced there. This proves the assertion.

Choose s and t the two vanishing labels and z=(a,b) in that basis. As in §4.2, after subtracting copies of 1+Q, the first two components take the forms bL and aL′ and the third restricts to zero on Y₀. The **one** affine selector with r′₃=L and with r′₁,r′₂ chosen to erase the third component makes the vector on Ω equal to

    (0,aA,0),       A=L+L′ affine.

The active weight-four sites are precisely P₄={y∈Ω:abA=1}, known from S*. There are at most 16 in these rows. Consider the binary function

    E*=Q([z≠0]+aA).

It has degree at most four, hence zero Gram: multiplying by any entry of U gives degree less than eight, summing to zero on X. It is zero on the inactive slice. On active sites outside P₄ it gives exactly the baseline value of the selector (weight two); the weight-six sites complement this value. Therefore E+E* has support C∪F, a disjoint union with C=b₀∪b₁ and F some subset of P₄. In particular (5) gives

    Gr(C)=J+Gr(F),          |C|+|F| even and at least 12.

Let T be the multiset consisting of d with its multiplicities together with b₀. In ordinary multiplicities u=C+T because δ=2b₀+b₁. Hence

    Gr(T)=K+εJ+eU(o)+Gr(C).                                     (6)

Both identities use **the same chart, the same origin and the same inactive set b₀**. No Gram obtained in a separately normalized coordinate system is substituted.

### 5.2. Enumerating T

In high.cpp the routine splits tries every F by Gray code, every e,j with 7e+4j≤r, and all nonnegative integers

    p=|C|, n=|T|, i=|b₀|,   p+n=r−7e−4j,  i≤min(p,n).
    b=|b₁|=p−i,   D=n−i≡e mod 2,    ε=((D+3e)/2+j) mod 2.

Apply the size and parity condition for C∪F, and l(Gr(C))≤p, l(Gr(T))≤n from §3.2. There are 106,767 assignments; n≤7 in all of them, checked rather than presumed.

Allow each possible number of distinct doubles up to floor((n−i)/2), leaving t singletons. Complete the latter to Gr(T) by the image method of §4.1. Here the rank k has the parity of t: the first basis vector is characteristic for the packed form (the diagonal equals its first row). If its norm is one it splits off a line with alternating complement; if its norm is zero the form is alternating or it splits off a nonsingular two-space containing that vector with alternating complement. Hence in the smaller-rank case the extension dimension is exactly (t−k)/2 above the image. The routine pick works also for odd t: choose a subset in list order with exactly i inactive sites, obtaining its last column from the residual first moments and testing the full key. The singleton sites are either physical nonzero Q=0 or inactive Ω₀. The doubles are distinct nonzero Q=0 sites outside the singles. These choices give b₀ and d in the same coordinates.

Of 1,028,705 occurrences of T, exactly 693,181 pass l(M)≤b for M=Gr(C)+Gr(b₀), the required Gram of b₁.

### 5.3. Completing the active sites

The routine examine substitutes S=S*+4b₀+2b₁ and the known d,e into (2). The unknown nonlocal term is −2b+4Aₓ, where Aₓ counts sites y in b₁ with B(x,y)=1 in true coordinates. Its count parity is known from the first moments in M translated by (b mod 2)o. At Ω try all counts in [0,b] of that parity giving a valid result, including the local option −16 when S*=1. There can be at most b sites forced to take that option. At nonzero Q=0, the parity fixes the residue modulo eight, so the two endpoints of the count range suffice for the interval test. There remain 129,296 assignments.

For each active label z use the six-bit w with S*=1 in that slice. Let n_z be the required counts and u_z the XORs of the chosen w. The entries z₁,z₂,z₁z₂ of M give respectively n₁+n₃, n₂+n₃, n₃ modulo two. Check the total and try all integer triples with the required parities summing to b. If V,V₁,V₂ are respectively the w, wz₁, wz₂ moments of M, then

    u₃=V+V₁+V₂,    u₁=V₁+u₃,     u₂=V₂+u₃.

Order the three slice counts by size. They are bounded by 4,6,12 respectively. Take every subset of the prescribed size and XOR on the two smaller slices. Subtract their local augmented Grams from the (1,w) block of M to obtain the required local Gram on the last slice. In Bank::complete, apply the rank bound and split any sorted solution into two ordered halves (second empty when size at most four); lists of size through six suffice. Match exact keys, requiring all points of the first half smaller than those of the second. Recompute the full eight-coordinate Gram of every assembled solution.

Within a fixed row only, the list of active solutions is reused for the same (b,M); the complete test of (2) is repeated for **every** consuming assignment of T,e. There were 53,760 generated active completions, 147,456 full inverse tests, and **zero** survivors.

This excludes the last even case of positive rank eight under the stated hypotheses.

See the [complete independent replay](INDEPENDENT-REPLAY.txt) and [source archive](sidon12-size76-rank-eight-positive-even-excluded-20261212.zip), SHA-256 `5244509282a6a6ba4f41319a2f17ebac6f62ce082c2e12b61e0eb039aaffac3d`.
