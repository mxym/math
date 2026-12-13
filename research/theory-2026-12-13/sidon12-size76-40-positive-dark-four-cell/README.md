# A dark four-cell forces a common six-dimensional triple of twelve-sets

Use the [positive-chart parity setup](https://github.com/mxym/math/blob/46f7eb2c50f0007057efe773e271195080c002cf/research/theory-2026-12-13/sidon12-size76-40-positive-high-parity/README.md): a binary Sidon set of size 76 in dimension twelve, affine hyperplane width at most 45, nonzero total sum g, polar rank ten on g⊥, q(a)=0 at its nonzero radical element, split 36+40, projected 40-side rank two in X=ker(a)/⟨g⟩, **λ=1/8 and Z empty**. Let W={0,u,v,w=u+v} be the rank-two image, ξ the character negative on u,v, and write X=E⊕B with E=K⊕W as there. The labels in B index the four cells.

We consider **only** the profile (12,12,12,4). Call the four-cell dark when

    g₄^ξ(t) = v₄^ξ(t)/4 mod 2 = 0 for every t∈K*,

where v₄^ξ sums χ_t(y) ξ(z) over its entries (y,z)∈E. Here χ_t(y)=(−1)^(t·y). This is a hypothesis. The affine function L need not vanish for the following necessary conditions. These conditions do not assert existence of a lift or nonexistence of the profile.

## 1. The plane and the common quotient

By the [repeat result](https://github.com/mxym/math/blob/ffd93177f65da3fcae5755227fe54bcf472d77d5/research/theory-2026-12-13/sidon12-size76-40-positive-repeat-cut-identities/README.md), each cell has sum zero in E. In X at most one index pair can repeat a value, and any nonzero pair direction occurs at most twice, because projection from the original section kills just g. At most three unordered 40-side index pairs coincide on killing W, with their total ρ either one or three.

The four-cell has distinct entries: one repetition and sum zero would force another repetition. It is therefore an affine plane of direction D. The magnitude of its signed evaluation is four if (t,ξ) annihilates D, zero otherwise. Such a t exists exactly if ξ is trivial on D∩W, by extending the corresponding linear functional from D+W. Darkness thus forces a negative vector in D∩W. The case D=W would cost six projected coincidences, so

    D∩W = ⟨u⟩ or ⟨v⟩.

The four-cell uses two coincidences, leaving exactly one in the other cells. Each of the three nonzero D directions is already used twice. No other cell can contain any of those directions.

Translate **all four** cells by the same E-vector to send the plane to D. This multiplies each full coefficient at a given E-frequency by a common sign. In the quotient F=E/D of dimension six the four-cell is then four copies of zero. Denote the three projected twelve-lists in F by P₁,P₂,P₃, and their Walsh transforms by F₁,F₂,F₃, using the same quotient coordinates throughout.

## 2. Walsh bound and the three planes in each list

Any nonzero t∈F* is a nonzero functional on E annihilating D. It cannot restrict to ξ on W, by §1. The four extensions across B are nonprincipal and on positive sheets, so the full 40-side coefficients V(t,e), e∈B*, belong to {0,±8}. Four-character orthogonality gives

    4² + ∑ᵢ Fᵢ(t)² = (1/4)∑ₑ V(t,e)² ≤ 64.

Each Fᵢ(t) is divisible by four by the cell sum and size. Thus |Fᵢ(t)|≤4 off zero, since 8²>64−16. In particular Pᵢ has full affine span. No whole two-cell eight-bound was used.

At all frequencies Fᵢ³=16Fᵢ+1536δ₀. Inverting on the six-space, the number of ordered triples of indices summing to x is 16m+24, where m is the multiplicity of x. Repeated indices alone contribute (1+3·11)m=34m. Hence m≤1. Now at each point of Pᵢ the remaining six ordered triples are precisely the permutations of the other three points of one affine plane through that point. Thus Pᵢ is an ordinary twelve-set partitioned by its **three and only three** planes.

## 3. Polar rank and individual affine model

Set bᵢ=Fᵢ/4 modulo two. For evaluation weight j, even by the zero sum, bᵢ=1+binom(j,2) modulo two. This is quadratic with polar matrix Mᵢ=∑_{x∈Pᵢ}xxᵗ. By Parseval, 12²+16h=64·12 gives 39 nonzero bright frequencies, where bright means bᵢ=1. Including zero gives 40. The quadratic sign therefore has bias −1/4 and polar rank four.

For clarity, the affine model is unique **individually**. The kernel of the augmented column matrix with columns (1,x) has dimension five. It contains the three disjoint plane indicators, their span of size eight including the all-ones word, and 24 further words of weight six: weights two and ten would repeat points, and the only words of weight four and eight are the planes and their complements. Each further word has two ones on each plane, since flipping any one plane preserves weight six. Two rows completing the three indicators to a basis, and their sum, therefore have weight two on each of the three planes. On each plane the two rows exhibit all four binary column types exactly once. This determines the kernel up to permutation. Its orthogonal complement gives the affine evaluation row space; equality after permutation yields an invertible linear change of the augmented rows fixing the leading row of ones, hence affine equivalence.

One representative, with three groups of two bits (lowest first), is

    (j,0,0), (0,j,1), (j,j,2) for j∈F₂².

The three group indicators are relations. The two rows reading the bits of j are relations too, since the sum of the three entries at j is (0,0,3), and each bit is on at two j. The displayed set spans affinely, so these five independent relations suffice.

## 4. The simultaneous phase condition

The preceding equivalence does **not** allow independently repositioning the three lists. In their common coordinates after the single translation in §1, divisibility of the full coefficients by eight (including 40 at the principal character) gives

    b₁+b₂+b₃ = 1 over F₂

pointwise, because the four-cell contributes 4. In particular the three polar matrices sum to zero. At each position one or three lists are bright. There are exactly 28 common bright positions since 3·40=64+2·28, including zero. At the **27 nonzero** ones the three coefficients have magnitude four and

    F₁(t)F₂(t)F₃(t) = −4³.

Indeed a positive product together with the plane's +4 would give an even number of minus signs. Such a sign vector on the four labels is a character up to overall sign, and one of the full extensions would have magnitude sixteen.

Consequently the three lists satisfy the cross-cell prohibition

    #{(x₁,x₂,x₃)∈P₁×P₂×P₃ : x₁+x₂+x₃=0}
       = (12³−27·4³)/64 = 0.

Conversely, given the same count of common bright positions and the individual magnitudes, zero triples force all 27 products negative. This pins a **relative** phase: independently translating the lists by h₁,h₂,h₃ changes the target from zero to h₁+h₂+h₃. One may set the plane label to zero and shear by a single linear map B→F (lifted to E) to translate two independent nonzero labels, but the third translates by their sum. This preserves the triple relation, and only permutes the four extensions at each t. No three independent translations are licensed.

## 5. Local checks

Run `python3 -BS controls.py` with assertions and compare controls.log. It checks the representative's 64 Walsh entries, all triples, planes and 4096 candidate dependencies, and all 27 nonprincipal input patterns of three values in {0,±4} against the literal four-character map. These are controls, not a search over simultaneous triples or eight-dimensional lifts.
