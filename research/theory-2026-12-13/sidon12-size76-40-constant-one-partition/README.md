# The constant-one positions: a partition into four affine four-flats

Assume the hypotheses of the [positive chart parity theorem](https://github.com/mxym/math/blob/46f7eb2c50f0007057efe773e271195080c002cf/research/theory-2026-12-13/sidon12-size76-40-positive-high-parity/README.md): binary Sidon size 76 in dimension twelve with width at most 45, nonzero sum g, polar rank ten, q(a)=0 at the nonzero radical element, split 36+40, projected 40-side rank two, λ=1/8 and Z empty. Assume **L is identically one**.

We show that the size profile **(12,12,12,4) is impossible**, and give restrictions on the remaining profiles (12,12,8,8) and (16,8,8,8). In particular at most one eight-cell has rank six on K and at most one eight-cell has a coincidence on projection to Y. Neither the constant-one case itself nor any nonconstant L is excluded here.

Use the same splitting X=Y⊕W and Y=K⊕B with K a binary six-space and W,B two-spaces. The four cells indexed by B have sizes nᵢ divisible by four and zero sums in X, and at most three pairs in the 40-list are identified on Y, by the [occupancy result](https://github.com/mxym/math/blob/ffd93177f65da3fcae5755227fe54bcf472d77d5/research/theory-2026-12-13/sidon12-size76-40-positive-repeat-cut-identities/README.md). The negative chart character on W is ξ; write vᵢ(t) for the ξ-weighted transform of cell i on K*, gᵢ=vᵢ/4 mod 2, bᵢ=wt(gᵢ). Let Mᵢ=∑ yyᵗ on the K coordinates y of its entries, retaining all multiplicities. By the even sizes and zero sums the gᵢ are quadratic with polar matrices Mᵢ: for the even number c of negative summands, gᵢ=nᵢ/4+binom(c,2) modulo two. A fixed character on W changes only the affine terms.

## 1. Flipping the one-sets

Let s be the quadratic sign of the parity theorem on K*, write p=1_{s=+1} and let k count marked magnitude-twelve extensions at each t. The positive set has size 36 and s is nondegenerate. Since L=1, k is 1 or 3 at positive positions and zero at negative ones. Exactly three gᵢ equal one in the former case and one in the latter. Therefore

    dᵢ = gᵢ + p

are four quadratic functions whose one-sets partition K*. Moreover ∑(vᵢ/4)²=1+2k is 1,3 or 7, so all |vᵢ| are 0,4 or 8. An eight occurs only for k=3, in the single even cell there; in particular dᵢ=p=1 at that position.

Let mᵢ count pairs of distinct indices within the cell at the same K-coordinate, weighted by the product of their two ξ signs. Let hᵢ count positions of |vᵢ|=8. Parseval gives

    bᵢ + 4 hᵢ = 4 nᵢ + 8 mᵢ.                                      (1)

If dᵢ were identically zero, then bᵢ=36 and hᵢ=0, impossible since the right side of (1) is a multiple of eight. Every nonzero quadratic Boolean function on six bits has weight at least sixteen; hence all dᵢ have weight sixteen. Equality forces rank two and constancy on the radical, by the quadratic sign formula. Thus each one-set is an affine four-flat

    Dᵢ = {t∈K* : t|_{Eᵢ}=aᵢ}

for a plane Eᵢ in K and a linear functional aᵢ on it. For any two cells the selectors disagree at some nonzero common vector of their planes: otherwise they extend to one functional on the sum and the flats intersect.

Let J:K*→K be the invertible polar matrix of p. Writing Eᵢ=⟨u,v⟩ gives Mᵢ=J+uvᵗ+vuᵗ, so every Mᵢ has rank at least four. A four-cell of zero sum lies in an affine plane on projection and its Mᵢ has image in that direction plane, a contradiction.

## 2. The possible intersections with the positive sign

Put B(x,y)=⟨J⁻¹x,y⟩, an alternating nondegenerate pairing on K (here B with arguments denotes a pairing, not the label space). The sign transform satisfies ŝ(x)=8(−1)^Q(x) with Q(0)=0. Indeed if s=(−1)^q₀, shifting the sum by J⁻¹x gives Q(x)=q₀(J⁻¹x)+q₀(0). In particular the polar form of Q is B. Write rᵢ for |Dᵢ∩{p=1}|. Expanding the four characters selecting Dᵢ gives

    rᵢ = 8 + ∑_{x∈Eᵢ} (−1)^(Q(x)+aᵢ(x)),       bᵢ=52−2rᵢ.

The term at zero is positive. The parity of the number of negative terms on the plane is B(u,v). Also every kernel vector of Mᵢ belongs to J⁻¹Eᵢ; on J⁻¹u,J⁻¹v the matrix acts by sending them to (1+B(u,v))u,(1+B(u,v))v. Thus:

| B on Eᵢ | negative terms | rᵢ | bᵢ | rank Mᵢ |
|---|---:|---:|---:|---:|
| nondegenerate | 3 | 6 | 40 | 4 |
| zero | 2 | 8 | 36 | 6 |
| nondegenerate | 1 | 10 | 32 | 4 |
| zero | 0 | 12 | 28 | 6 |

There is at most one row with rᵢ=12, since two such selectors would both equal Q on their common vectors. Similarly at most one row has rᵢ=6, by comparing on the common nonzero vectors. Since ∑rᵢ=36 the sorted possibilities are

    (6,10,10,10),     (6,8,10,12),     (8,8,8,12),     (8,8,10,10).

## 3. Actual eight-cell alternatives

For an eight-cell let d be the affine dimension of the K projection, D its direction space (unsubscripted D is not a selector flat), and ρ its number of coincident pairs. Since the augmented columns (1,y) have rank d+1 and their Gram matrix has zero first row and column, rank Mᵢ≥2(d+1)−8. Also im Mᵢ⊆D by the zero sum. The signed eight positions, if any, form a coset of D⊥ since they specify that all eight signed character terms agree. Moreover gᵢ is invariant along D⊥ whether or not any signed eight occurs.

Here are all alternatives required as necessary conditions:

| d | ρ | mᵢ | hᵢ | bᵢ | rᵢ |
|---:|---:|---:|---:|---:|---:|
| 6 | 0 | 0 | 1 | 28 | 12 |
| 5 | 0 | 0 | 0 | 32 | 10 |
| 5 | 1 | 1 | 2 | 32 | 10 |
| 4 | 1 | 1 | 0 | 40 | 6 |
| 4 | 3 | 3 | 4 | 40 | 6 |

To prove completeness, at rank six d=6 and the list is injective: if a pair were removed, the remaining six would have zero sum and affine dimension at most four, with the same matrix. The only augmented dependency in dimension six is the all-ones word. The ξ labels have even negative count, so they are the restriction of an affine sign (the augmented row code is exactly the even words). This gives hᵢ=1 and the first line. In particular at most one eight-cell has rank six; the intersection pattern (8,8,8,12) is impossible since there are at least two eight-cells.

At rank four d is four or five. Two disjoint coincidences are impossible, since removing them leaves four points of sum zero and matrix rank at most two. Thus the list is either injective, or consists of six distinct single representatives of sum zero plus two additional copies of a point. In the latter expression the six distinct representatives span a four-dimensional affine subspace: the all-ones dependency gives the upper bound, and their matrix has rank four. This admits a doubleton or a tripleton, but a tripleton requires d=4.

* For bᵢ=32 the function is balanced, impossible at d=4: then D⊥ is its entire polar radical and invariance there gives nonzero bias. For d=5 the possible hᵢ are 0 and 2, so (1) gives mᵢ=0 or 1 respectively. This yields both the injective and the doubleton alternatives.
* For bᵢ=40, (1) gives mᵢ=1+hᵢ/2. At d=5 only the doubleton with mᵢ=1 and hᵢ=0 could qualify. Its two signs agree, so the six other signs have even negative count and are restrictions of an affine sign on their affine four-space, again by the unique dependency. The doubleton is outside that space; one can extend to prescribe its common sign. This contradicts hᵢ=0. At d=4, hᵢ=0 gives mᵢ=1, hence one doubleton (a triple contributes 3 or −1); hᵢ=4 gives mᵢ=3, hence a tripleton.

## 4. Compatibility of the eight-cells

For a rank-four eight-cell and n a nonzero member of Eᵢ one has the derivative formula

    gᵢ(t+J⁻¹n)+gᵢ(t)=1+Q(n)+aᵢ(n).                                  (2)

Indeed the derivative of p is Q(n)+t(n). On restriction to Eᵢ, translation adds the nonzero functional B(n,·), which kills n. The two possible restrictions exchanged across the one-set of dᵢ are exactly the two with t(n)=aᵢ(n), yielding derivative 1+t(n)+aᵢ(n).

The trivial transform has magnitude eight exactly on D⊥. This space equals the whole kernel J⁻¹Eᵢ for d=4. For d=5 it is a line therein; by invariance and (2) its nonzero point corresponds to the unique n with Q(n)+aᵢ(n)=1. Thus in both cases each negative term in the plane sum in §2 supplies an actual trivial magnitude eight at J⁻¹n.

Take any two rank-four eight-cells. Their selectors disagree at a common nonzero n, so exactly one has a negative term there and therefore a trivial magnitude eight. The other must vanish there on the trivial sheet by the cell energy bound. But if that other cell has a projected coincidence, its six distinct representatives span a translate of im Mⱼ, and J⁻¹n lies in ker Mⱼ. The six terms have equal sign, and the two copies cannot cancel them. This rules out two coincident eight-cells. It is essential here that the two signs on the trivial sheet of any repeated pair agree, even when discussing a tripleton.

One more constraint holds if an eight-cell i has d=4. On the plane J⁻¹Eᵢ all three nonzero frequencies have trivial magnitude eight. Hence for j≠i, the trivial parity function of j is zero on those three points and equals nⱼ/4 mod 2 at zero. Its polar restriction is therefore nonzero exactly for nⱼ=12. To compute that restriction, choose a nonzero common vector n of Eᵢ,Eⱼ and complete it by u,v in the two planes respectively. Evaluating Mⱼ=J+nvᵗ+vnᵗ on J⁻¹n,J⁻¹u gives 1+B(n,v), since B(n,u)=1. Consequently the other twelve-cells must have isotropic Eⱼ, and the other cells of sizes eight or sixteen must have nondegenerate Eⱼ.

## 5. Local checks

Run `python3 -BS controls.py` with assertions enabled. For a fixed six-bit nondegenerate quadratic sign of sum eight, the code checks every plane and selector (651×4 choices), the rank and intersection table and (2) when applicable. It also tests a representative of each of the five local eight-cell rows with actual W coordinates, zero sum in the projected X and an additional bit giving 28 distinct pair sums upstairs. In particular the d=5 doubleton cannot be silently deleted on single-cell information. None of these controls asserts compatibility with a full configuration.
