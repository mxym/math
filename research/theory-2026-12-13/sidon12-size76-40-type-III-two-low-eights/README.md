# Two low eights in Type III cannot have complementary sizes sixteen and eight

Assume the [nonconstant two-partition hypotheses](https://github.com/mxym/math/blob/b12894a26d1865d08642d50b3069dd43a650f4c3/research/theory-2026-12-13/sidon12-size76-40-nonconstant-two-partitions/README.md): size 76 binary Sidon in dimension twelve, affine width at most 45, nonzero sum g, polar rank ten, q(a)=0 on the one-dimensional radical, split 36+40, projected 40-side rank two, λ=1/8, Z empty and L nonconstant.

In **Type III**, call the two cells with Aᵢ=0 low, and the other two high. These terms refer only to the first-half partition. **If the two low cells both have size eight then the two high cells cannot have sizes 16 and 8.** The high pair 12 and 12 is not excluded here. We do not address the other allocations of the low cells or Types I and II.

As in the cited proof, K is the projected six-space and the four cell labels are in a two-space. Keep projected multiplicities: each original entry has two W bits and a further g bit over its K value and label. Write Mᵢ for the binary moment on K, gᵢ for the marked parity using ξ on W, and Fᵢ for the **unweighted** Walsh sum of the cell. For the low cells g₃+g₄=L, with their common polar matrix of rank at most two. The high cells have a common moment M of rank four or six, since g₁+g₂=1+L and their polars restrict to the rank-four form P on U=T⊥. Here T is the linear part of L.

## 1. The two low lists and their actual direction capacities

First, no eight-cell can have projected affine dimension at most three with the ξ bit an affine function on its projected entries. In a fixed cell the original points then have affine dimension at most five: at most three projected coordinates, just one remaining independent W coordinate since ξ is nontrivial, and one g bit. Translate one point to zero. The other seven nonzero distinct columns would have two independent binary dependencies; weight one and two are impossible, weight three gives four distinct points of sum zero with the origin, and weight four violates Sidon directly. So the two dependencies and their sum have combined weight at least fifteen. At each coordinate the three words contribute either zero or two, giving at most fourteen.

By the [empty-half local models](https://github.com/mxym/math/blob/282ef274e204aeedcb1465f6ddd5efc827a3d2d4/research/theory-2026-12-13/sidon12-size76-40-empty-half-local-models/README.md), rank zero would force two affine three-flats; one of the gᵢ would be zero, requiring an affine signing and giving the preceding contradiction. Thus both low matrices have rank two with the same image plane N containing T.

Let D₁,D₂ denote the projected affine directions of the two low lists. They both contain N and have dimension at most four. Each nonzero frequency in Dᵢ⊥ gives |Fᵢ|=8. The four full trivial-sheet extensions are 0 or ±8 there, so orthogonality gives ∑Fⱼ²≤64 and forces the other three Fⱼ to vanish. Consequently

    D₁+D₂=K,        dim D₁=dim D₂=4,        D₁∩D₂=N.

Furthermore **every other list is uniform modulo Dᵢ**, by Fourier inversion on the quotient. In particular each of the other eight-lists has exactly two entries in every such coset. The repeated low type contains an affine plane of direction N and hence four entries in one coset of the other D, impossible.

Each low list therefore consists of four parallel pairs, of respective nonzero displacements d₁,d₂, with pair starts an affine basis modulo its displacement. In a list of pairs {aⱼ,aⱼ+d}, the moment is d xᵗ+x dᵗ with x the sum of the four starts. Hence N=⟨d,x⟩. The pair starts project bijectively onto the four elements of Dᵢ/N after translation: their images modulo d have a nonzero sum x modulo d which is not a difference of two of them (the remaining pair would coincide). Thus the low list has four pairs along dᵢ and no other internal pairs along nonzero directions of N.

By [projected occupancy](https://github.com/mxym/math/blob/ffd93177f65da3fcae5755227fe54bcf472d77d5/research/theory-2026-12-13/sidon12-size76-40-positive-repeat-cut-identities/README.md) the total within-cell count at any nonzero K direction is odd and at most eight, hence at most seven. So d₁≠d₂. The low-to-low cross sums now run through K exactly once. Indeed modulo N the lists cover translates of complementary planes, so for each target coset there is exactly one pair of start classes. The two fibers of size two then give all four different offsets in N since d₁,d₂ are independent. These 8·8=64 sums are distinct and exhaust K.

There is a stronger physical restriction. At dᵢ the four low pairs all have the same product σ of ξ signs, since the sign row is affine by the local model. Each direction in K has eight original lifts via W and g, four of each sign. Thus these four pairs saturate their sign, and all further pairs there, even from the 36-section, have sign −σ. Write a for the number of further 40-side pairs and b for the 36-side count. Then a is 1 or 3 and b≤4−a. The [signed-coset equation (1)](https://github.com/mxym/math/blob/12a08fab6d27a80bb5115769cb6e668f47673b3c/research/theory-2026-12-13/sidon12-size76-q0-40-signed-coset/SIGNED.md) has absolute right side three at this nonzero K direction. It gives |4−a−2b|=3, forcing **a=1 and b=0 or 3**. This last strengthening is not needed below.

## 2. The cross moment

Suppose now the high lists are B of size sixteen and Y of size eight. Put r=d₁+d₂, nonzero in N. Let C(x) count pairs (b,y) from B×Y with b+y=x on K. The two high labels sum to the same nonzero label as the two low labels. Since the full projected histogram outside K has even counts, the low cross bijection implies that C is odd at every x. Its mean is two, so

    ∑ C(x)² ≥ 320,           with equality only if every C(x) is 1 or 3.    (1)

Indeed ∑(C−2)²≥64. For the low list with displacement d, its trivial parity F/4 mod 2 is one precisely when t(d)=0 and t(x)=1, with x the sum of the starts: if the first condition holds the coefficient is twice a sum of four signs. The second condition can therefore be written t(d_other)=1 since d,x span N. The two low parities sum to t(r). The total trivial transform is divisible by eight, including at zero. Hence the two high parities sum to t(r) as well.

For t≠0 both high coefficients can be nonzero together only when both have magnitude four, by the same energy bound as above. Thus their simultaneous nonzero positions are exactly

    R={t:t(r)=0 and |F_Y(t)|=4},         Q=|R|.

Parseval for the cross convolution gives

    ∑ C(x)² = (16²·8²+4⁴ Q)/64 = 256+4Q,     so Q≥16.                   (2)

Let D be the affine direction of Y, ρ its coincident pair count and ℓ(r) its internal pair count at r. Put h=|D⊥∩r⊥|, including the zero frequency. Summing F_Y² on the 32 frequencies annihilating r yields

    16Q+64h=32(8+2ρ+2ℓ(r)),       Q=16+4(ρ+ℓ(r)−h).                    (3)

Here magnitude eight occurs precisely on D⊥. In particular ρ+ℓ(r)≥h.

## 3. Full rank on the high eight

If M has rank six, Y has affine dimension six, so its sole augmented dependency is all ones. It has no coincidences and at most one pair per nonzero direction. Equations (2)–(3) force ℓ(r)=1 and Q=16. The full projected coincidence count on the 40-side is one or three; both low lists and Y are injective, so B has a repeated point b.

By (1) the function φ=C−2 has values ±1. For all y∈Y the two occurrences of b show C(b+y)≥2, hence φ(b+y)=1. In particular

    ∑_{y∈Y} φ(b+y) = 8.                                                 (4)

But φ has transform zero outside R and ±16 on R by the convolution and its mean. Make a common linear change and translate Y to

    Y={0,e₁,…,e₆,e₁+⋯+e₆},       r=e₁.

This is possible with any prescribed pair as the first two entries since removing one other column leaves an affine basis. Translating Y simply translates C as well. In R the last five bits have weights 1,2,5: F_Y equals 4 at the first two weights and −4 only at t*=(0,1,1,1,1,1). Therefore the left side of (4) equals

    (1/64)∑_{t∈R} φ̂(t) F_Y(t) χ_t(b) = 4φ(b) − φ̂(t*)χ_{t*}(b)/8 ≤ 6.

This is a contradiction. No connectivity assumption on any projected incidence graph is used.

## 4. Rank four: the repeated high eight

Now let M have rank four, with image A. Then T∉A: projecting M modulo T gives the rank-four restricted matrix on T⊥, which would lose image dimension if T belonged to A. In particular dim(N∩A)≤1. The affine dimension of Y is at least four and at most five, the latter from the augmented Sylvester bound 2(dim D+1)−8≤4.

If Y has a repetition, removing a double leaves six distinct points of zero sum (otherwise removing two doubles would leave rank at most two). Those six points have no four-term dependency and span a translate of A. Translate Y so the six points form a subset S of A; its fifteen pair sums are precisely the nonzero elements of A. Write y₀ for the repeated position, so Y consists of S plus two copies of y₀. A tripleton is impossible since Y has exactly two entries per coset of D₁, hence ρ=1.

In every coset of A the count C is odd; the repeated contribution is even. The convolution of B with S must therefore be positive at each of the sixteen positions there. If the coset contains n entries of B, that convolution sums to 6n on the coset; thus n≥3. All four coset counts are even: modulo A the first and second moments of B vanish, the latter since im M=A. In two-bit coordinates the second cross term gives even count at 11, the first moments then give even counts at 10 and 01, and the size gives the last. Consequently each count equals four.

Thus F_B vanishes at nonprincipal frequencies of A⊥. On A⊥ we have F_Y=6+2χ_t(y₀), so the high parity sum gives t(r)=t(y₀) throughout A⊥, or r∈y₀+A. No pair at r can use y₀, since that would give three entries in a coset of N⊆D₁.

* If y₀∉A then dim D=5, r∉A and r∈D. Thus ℓ(r)=0 and h=2.
* If y₀∈A then D=A, r∈A. Thus ℓ(r)=1 and h=4.

Both contradict ρ+ℓ(r)≥h.

## 5. Rank four: the injective high eight

In dimension four an injective list would have a dimension-three dependency code containing ones; every other nonzero word has weight four since no pair coincides. As in the empty-half proof, it would have four parallel pairs and moment rank at most two. Thus dim D=5. The two nonconstant dependencies complementary to one another both have weight four, so Y is the union of two affine planes with directions L₁,L₂ of direct sum A. Indeed intersection of their directions would lower the affine dimension, and their nonzero moments sum to the matrix with image L₁+L₂. The offset between the planes lies outside A.

Since ρ=0, equation (3) first gives r∈D. Now h=2, hence ℓ(r)≥2. Cross sums between the two planes are distinct and outside A. So r belongs to one direction, say L₁, and N∩A=⟨r⟩.

Project modulo N to the 4 by 4 grid

    K/N → K/D₁ × K/D₂.

This is an isomorphism by the sum and intersection identities of §1. Each row and column has exactly two Y entries. The L₁ plane projects to two doubled positions, necessarily in distinct rows and distinct columns. The L₂ plane projects injectively, so its four points must fill the remaining two-by-two rectangle. The difference of the doubled positions then equals a difference of opposite rectangle vertices: in a binary two-space the two used row labels have the same sum as the two unused row labels, and likewise for columns. This gives a nonzero common vector of the projected directions of L₁,L₂. But those projected directions still have direct sum since L₁⊕L₂=A and N∩A⊂L₁. This last contradiction finishes the stated case.

## 6. Local controls

Run python3 -BS controls.py with assertions enabled. The low examples carry actual W and g bits and have all 120 distinct pair directions among their sixteen points. They check the low-to-low bijection and the four slots of one sign, not the rest of the configuration. Further checks include (3) on five high-list models, all exceptional-sign sums compatible with φ(b)=1 in §3, and all placements of two doubled cells in distinct rows and columns. The proof itself does not rely on an exhaustive list of controls.
