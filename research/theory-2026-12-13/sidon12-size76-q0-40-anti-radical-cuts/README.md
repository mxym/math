# Anti-radical cuts of the four cells

**Author:** Zhang, Yongxian

Use [the signed-coset and four-cell results](https://github.com/mxym/math/tree/12a08fab6d27a80bb5115769cb6e668f47673b3c/research/theory-2026-12-13/sidon12-size76-q0-40-signed-coset), **only in the λ=0 branch**. In particular X is the ten-space of the projected 40-side, the 40 points project injectively to Y=X/W, and all four cells modulo K=R⊥ have actual X-sum zero. Use E for the preimage of K in X, an eight-space containing W. No new overall Sidon bound is claimed.

The restriction s of α to the ξ-chart has zero mean and a two-dimensional polar radical R. On R the sign ratio s(z+r)/s(z) is a character of r, independent of z since R is radical. It is nontrivial, since a constant ratio +1 would give nonzero mean by the quadratic sign formula. Its negative fiber has exactly two distinct nonzero elements r₁,r₂, necessarily independent. Label the four cells by the two bits r₁,r₂. We may change the label origin by translating the whole set. Such translation changes spectral signs but not their parities after division by four, the ξ-chart, W, R or the cell sums.

## Nine-space spectra

For i=1,2, each half cut by r_i is a set in an affine nine-space. Translate it into the corresponding linear nine-space. Its nonprincipal characters extend to pairs z,z+r_i on X, both nonprincipal (the only pair containing zero gives the principal character). Its spectrum, up to a sign, is half the sum or half the difference of V at that pair. If the common W-character is not ξ, each extended magnitude is at most eight. In the ξ-chart one end has s=−1, hence |U|=4, |V|=4; the other has |V|=4 or 12. The nine-space bound is therefore eight in every case.

Each such half consists of two cells with zero X-sum. It has even size and zero sum even after translation. Its size is 16,20 or 24. Only the (12,12,8,8) profile yields halves of size 20. There the three nonzero characters of R give a 16+24 split once and a 20+20 split twice, so at least one of r₁,r₂ gives two 20-sets.

### The 20-point case

Let h be the indicator of either such 20-set in its nine-space, F=ĥ, and γ=(−1)^(F/4). The weight b of every linear evaluation on the set is even by zero sum. Thus F=20−2b is divisible by four and F/4 mod two is 1+binom(b,2) mod two, a quadratic with polar matrix ∑xxᵗ. Let J_h be the normalized inverse of γ on the nine-space. At nonprincipal frequencies F is 0,±4 or ±8, and hence

    F³=(40+24γ)F+512·15 δ₀.

Indeed the principal correction is 20³−16·20=512·15. Inversion gives h*h*h=40h+24J_h*h+15. At each site the ordered triples with repetitions contribute (1+3·19)h=58h, and all-distinct triples occur in multiples of six. Therefore

    24J_h*h ≡ 3        mod 6

everywhere. Polar rank at most four would make each value of 24J_h a multiple of six, impossible. Both projected 20-sections therefore have polar rank at least six. This conclusion by itself does not give a contradiction from their rank sum.

## The (12,12,12,4) profile

Translate the 4-cell to label 00. Since it sums to zero, these four points are an affine plane. Translate the whole set once more by a point of that plane so it becomes a linear two-space L≤E. This is a **physical** plane in X. By injectivity modulo W it meets W trivially. Each of the three nonzero directions of L is already represented by two pairs of this 4-cell. No additional pair can use one of them in X, since there are just two lifts modulo g for a nonzero direction. Hence all three 12-cells are individually injective in the six-space Z=E/L. The cell of label 01 is paired with the 4-cell by r₁=0, and label 10 is paired with it by r₂=0. No analogous pairing is assumed for label 11.

For either companion let Q denote its twelve projected points in Z, choosing a cell origin in a linear splitting of X over the labels. The 16-set on the corresponding nine-space has nonprincipal spectrum at most eight by the preceding argument. For any nonzero frequency z of Z the pullback to E is nonzero and kills L. Its two extensions to the nine-space are nonprincipal and have values

    4 + F_Q(z),    4 − F_Q(z)

up to a common sign and a possible interchange. This is because the 4-cell is L, and the companion has the other bit in the nine-space modulo E. Thus |F_Q(z)|≤4. Q has sum zero by its physical cell sum and its even size. Consequently `F_Q` takes only 0,±4 off zero. In particular Q spans Z affinely.

### Incidence and uniqueness in Z

Let q be the indicator of Q. Cubing and inverting gives

    q*q*q=16q+24,

since (12³−16·12)/64=24. At each point of Q the left side is forty, of which 1+3·11=34 come from triples with repeated points. Every remaining unordered triple occurs six times and excludes that point, so there is exactly one plane through it. Thus Q consists of three disjoint four-point planes and there are no other planes.

Form the 7 by 12 matrix of augmented columns (1,x) with x∈Q. It has rank seven by affine spanning. Its binary nullspace has dimension five and contains the indicators of the three blocks of four just found. Their span has size eight and includes the all-ones word. Every word has even weight, there are no weight-two words, and exactly these three block indicators have weight four. By complementation **all 24 words outside the block span have weight six** (12 complementary pairs). Take two rows forming a basis modulo the block span. These two rows and their sum have exactly two ones in each block, since flipping a whole block leaves weight six. Their ordered pair of bits therefore takes the values 00,01,10,11 once each in each block. This fixes a generator of the nullspace up to column permutation.

The augmented row spaces are the orthogonal complements of those nullspaces. After the permutation, the two full-rank augmented matrices therefore differ by an invertible row transformation preserving the first row of ones. In augmented coordinates this is exactly an invertible affine map of Z. In particular each companion separately has the same affine model, **not** a uniqueness statement for their relative coordinates or their physical lifts.

### A two-bit model and converse

Use triples (h,x,y) of binary pairs and the 12-set

    (0,t,0),  (1,0,t),  (2,t,t),        t∈{0,1,2,3},

where 1 and 2 are the two distinct label basis vectors. For character (a,b,c) its spectrum is

    4 [1_{b=0} + (−1)^(a·1) 1_{c=0} + (−1)^(a·2) 1_{b=c}].

The value at zero is twelve. Off zero at most one indicator fires unless b=c=0, when the nonzero label frequency still gives magnitude four. Its three visible planes and exactly one plane per point follow also from the same convolution calculation. Conversely any twelve distinct points spanning the six-space affinely with exactly one plane through each point have the above nullspace and hence the same spectrum up to affine relabeling. The directions repeated twice in the model are the nine nonzero vectors within the three displayed plane directions. All 48 sums between distinct blocks have nonzero label and occur once each, since any two of their two-dimensional direction spaces are complementary in the last four coordinates. Six nonzero directions are missing.

One may normalize **one** projected companion to this model. A linear map of Z lifts to E fixing L pointwise after choosing a complement; it transports W and must also act on the other cells. A translation of the companion within Z can be extended by adding a linear function of the label bits in X, fixing E and shifting the 11-cell accordingly. Any later reconstruction must retain the actual W, both remaining cell placements and all lift bits in L.


## Reproduction check

Run `python3 -B -S check_cuts.py` with Python 3.10+ and assertions enabled. The explicit six-space model's Walsh spectrum, three planes and nullspace weight counts were independently rerun; the output is `independent-replay.log`. The argument does not enumerate relative lifts.
