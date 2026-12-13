# A fourfold projection cannot occur opposite the bright four-cell

Keep **all** the [three-profile hypotheses](https://github.com/mxym/math/blob/11bb44ac00ee69f11739e093daf8f3ec041ee091/research/theory-2026-12-13/sidon12-size76-40-bright-four-cell-projections/README.md): a binary Sidon set of size 76 in dimension twelve, width at most 45, nonzero total sum, second weight bit of polar rank ten, q(a)=0 at the nonzero radical point, 36+40 split, projected 40-side rank two, **λ=1/8, Z empty, L identically zero and profile (12,12,12,4)**.

In the common six-space F=E/D=W⊕J the four-cell is four copies of zero. The three twelve-sets indexed by i=1,2,3 have projections to the four-space J. We prove that none of them can be of type Q. Each must consist of eight singles on an affine three-flat and two doubletons off it with equal W difference (types N or P). This does not claim the three remaining cells have compatible lifts.

## 1. Coordinating the three sheets

Choose one heavy position aᵢ∈J in each cell. In local coordinates z measured from aᵢ the singles lie on θᵢ(z)=1 for a nonzero θᵢ∈J*. Type Q has a quadruple at zero. Types N and P have doubletons at zero and rᵢ≠0, with θᵢ(rᵢ)=0; denote their common W difference by dᵢ. Write rᵢ=0 for Q. Use W characters 0,1,2,ξ where 0 is trivial, 1 and 2 are the independent nontrivial positive-sheet characters and their product is ξ. The characters 1,2 are both negative on a type P difference, and exactly one is negative on a type N difference.

For each sheet η let Fᵢη(t) be the cell Walsh coefficient in these local J coordinates with the actual W signs. Its original coefficient is χ_t(aᵢ)Fᵢη(t). Put A=a₁+a₂+a₃, so the product of the three coefficients picks up χ_t(A). No relative phase is dropped. By the preceding result, on sheets 0,1,2 the three cell coefficients are 0,±4 outside the principal exception, and bᵢη=Fᵢη/4 modulo two is affine on J*. Write zᵢη∈J for its linear part. The coefficient at the principal point on sheet zero is 12. At every positive-sheet position

    ∑ᵢ bᵢη=1 mod 2,      ∑ᵢ zᵢη=0,        zᵢ₀+zᵢ₁+zᵢ₂=0.             (1)

The first statement uses divisibility by eight of the full 40-side coefficient and the four-cell's contribution 4. The second follows by taking linear parts; the third is the single-cell linear-parts identity of the preceding proof. Wherever all three are bright (bᵢη=1), apart from the principal exception,

    χ_t(A) ∏ᵢ Fᵢη(t) = −64.                                         (2)

Indeed an even number of negative signs among the four terms, including the four-cell's +4, would allow a label character up to global sign to align them and produce magnitude sixteen. On sheet ξ the nonzero coefficients have magnitude eight and their three supports must be disjoint.

## 2. The ordinary phases when a Q occurs

Off zero the ordinary coefficient in these coordinates is

    Fᵢ₀(t)=4·1_{t(rᵢ)=0}·(−1)^[t=θᵢ].

The heavy terms give 4 on the indicated hyperplane (the entire space if rᵢ=0); the eight singles contribute −8 at θᵢ and zero elsewhere off zero. Thus zᵢ₀=rᵢ. On the common bright subspace B=⟨r₁,r₂,r₃⟩⊥, (2) requires the nonzero points of the kernel of A restricted to B to occur with odd multiplicity in the list of the three θᵢ, and other nonzero points of B with even multiplicity.

Since the rᵢ add to zero, if at least two cells are Q all three are Q. Then dim B=4, and a kernel with at least seven nonzero points cannot occur this way. So take just the first cell Q. Then r₂=r₃=r≠0; dim B=3. Its kernel must be a two-space

    H=⟨θ₁,θ₂,θ₃⟩=⟨r,A⟩⊥,

and the θᵢ are its **three different** nonzero elements. In particular all kill r, and A is not a multiple of r.

## 3. The signs on the two other positive sheets

For a nontrivial positive character η call a cell graph-only on that sheet if it is Q, P, or an N whose dᵢ is negative under η. Its heavy terms cancel, leaving just a signing of the eight single positions. Its squared norm in J is eight, so Fᵢη has magnitude four on an affine hyperplane with nonzero normal zᵢη, vanishing elsewhere. Translating the frequency by θᵢ negates the graph sum, so θᵢ(zᵢη)=0.

For the other sheet of an N, the two heavy terms of magnitude two add to magnitude four on one half t(r)=c and cancel on the other. Translation by θᵢ leaves the heavy terms unchanged and negates the graph. The total has magnitude four everywhere by its squared norm sixteen, so the graph vanishes on the heavy half and gives magnitude four alone on the other half. In this case zᵢη=0. Thus the two linear parts of an N are r and zero in some order by (1).

We use a sign fact on every three-dimensional affine hyperplane of graph contribution just described. The sign exponent of the magnitude-four graph sum there is a quadratic with polar rank two, radical ⟨θᵢ⟩ in the hyperplane direction space, and derivative one in that direction. To see this, write z for the active normal (r on the graph half of the last N case). The graph's transform is supported on t(z)=c, so its sign function on the eight singles changes by the fixed sign (−1)^c under translation by z. Identify that affine three-flat with two bits plus the z bit. After removing the fixed character in the latter bit, the signing on two bits has every Walsh magnitude two, since the sum doubles in the z bit. Its Walsh sign is a quadratic with nonzero polar part: a Boolean function on two bits is at most quadratic and an affine Walsh sign would invert to a single point, not four signs. Returning to the three-dimensional frequency hyperplane, we pull back this quadratic from the quotient by ⟨θᵢ⟩ and add only an affine phase from the chosen origins. Translation by θᵢ flips the whole graph sign, as asserted. The signing on the singles themselves likewise has quadratic exponent with radical ⟨z⟩ on their direction space. In particular it restricts to an affine exponent on any two-flat in those singles whose direction contains z.

## 4. Cases QNN and QNP

**QNN.** By (1) the two N's must cancel their heavy terms on different nontrivial positive sheets (otherwise both Q linear parts would be zero). The Q normals on those sheets are both r. On each such sheet the two graph-only cells have identical bright halves by (1), since the third cell is bright everywhere. On this common half the third cell cannot contribute from its heavy terms. That would give an affine sign, while the two graph signs have different polar radicals θᵢ, contradicting the affine product condition (2). Thus on each sheet all three graph supports are the same half t(r)=cη.

For every cell the ξ signing on the singles is the product of the two graph signings. Translation there by r changes it by the sign (−1)^(c₁+c₂). The ξ heavy terms always cancel for Q and N. Its two high frequencies therefore lie on the same affine three-space t(r)=c₁+c₂ for all three cells, and in each cell they form a line of direction θᵢ since the graph sign reverses under θᵢ. There are only two cosets of H in this three-space. Two lines must lie in the same coset, and their different directions then force an intersection. This violates disjointness.

**QNP.** Use cell 2 for N and cell 3 for P. Take the positive character on which N contributes heavy terms on one half. By (1) Q and P have the same nonzero normal a and same bright half. Here a≠r, since the other P normal a+r is nonzero. The vectors θ₁ and θ₃ kill a; hence so does θ₂. Thus H=⟨r,a⟩⊥. The common bright half is the union of two parallel H-cosets distinguished by t(r).

Compare the sign derivatives in the direction θ₂ on these two cosets, at frequencies differing by any fixed displacement in the common bright half's direction but outside H. For Q and P the difference of these derivatives is one in each case: their rank-two polar forms on that three-space have radicals θ₁ and θ₃ respectively, so H modulo either radical is a line, and the displacement is outside that line. For N the same difference is also one: the graph sign flips under θ₂ whereas both heavy terms are unchanged. The derivative of the total sign in (2) must instead be constant by the linearity of t(A). The three differences cannot add to zero.

## 5. Case QPP

Use a,b,a+b for the three nonzero normals on sheet 1. By (1) the normals on sheet 2 are a,b+r,a+b+r. We know θ₁(a)=θ₂(b)=θ₃(a+b)=0, so θ₁(b)=θ₂(a).

If this value is one, the common bright set on sheet 1 is an affine two-plane with direction ⟨a,b⟩⊥. Indeed the first two bright equations are independent and the third follows by (1). None of θ₁,θ₂,θ₃ belongs to its direction. Each polar form of §3 thus restricts to the nonzero alternating form on the same two-space, which is unique. Three copies cannot cancel, contrary to (2).

Otherwise H annihilates a,b. Write R=⟨a,b⟩=H⊥. The nonzero r belongs to R and is neither b nor a+b, so r=a. On each nontrivial positive sheet the common bright set is one coset of H. We describe it by its restriction pη∈R*.

In the local coordinates for cell i the eight singles split into two R-cosets, indexed by h∈J/R with θᵢ(h)=1. The exponent on each coset is affine by §3, since its direction R contains the corresponding active normal. Its slope is a member of R*. The two slopes for a fixed sheet are different: equal slopes would support the graph transform on at most four frequencies rather than eight. Both slopes have the prescribed value on zᵢη. Therefore their difference βᵢη is the unique nonzero element of R* killing zᵢη.

For each cell exactly one of these two cosets, say hᵢη, has slope pη. It alone contributes at the common bright frequencies. Translation of the frequency by t∈H multiplies that contribution by χ_t(hᵢη). Hence (2) implies ∑ᵢ hᵢη=0 in J/R since A lies in R. For each i the change hᵢ₁+hᵢ₂ is either zero or the unique nonzero element of J/R killed by θᵢ. Since those three possible nonzero changes are different and the changes sum to zero, the cosets either all stay fixed or all change between the two sheets.

If they all stay fixed, each of the three ξ graph signings has a coset of slope p=p₁+p₂. For Q both cosets have that slope since β₁₁=β₁₂. Its ξ transform has two high positions in this four-frequency block. For either P the other coset has different slope since the two normals differ. Its graph sum is then of magnitude four on the block, so the heavy terms must also contribute magnitude four there, as the total is zero or of magnitude eight. They have constant sign there since r∈R. The contributing graph sign changes according to the nonzero hᵢ₁ on H, giving two high positions per P. Six disjoint positions in a block of size four are impossible.

If all change, the ξ graph slopes in each P at hᵢ₁ and hᵢ₂ are p+βᵢ₂ and p+βᵢ₁, respectively. For both P's these are the same two distinct blocks in some order, since the normals b and a+b interchange between cells. In each block each P again contributes two high positions, forming a line with normal the corresponding hᵢη on H. Disjointness forces equal normals in that block. This would make the two-element sets {h₂₁,h₂₂} and {h₃₁,h₃₂} equal. But they are the different sets defined by θ₂=1 and θ₃=1 in J/R. This contradiction concludes the proof.

## 6. Independent common-quotient check

Run `python3 -BS controls.py` with assertions and compare controls.log. The check works in the six-space F, not in a further lift. Its input reduction after §2 is as follows.

* A single linear change sets r=1, θ₁=4, θ₂=8, θ₃=12 in four-bit coordinates, using the ordinary bit dot product. This is possible since r belongs to the two-space H⊥. The aggregate A, which lies in H⊥ outside ⟨r⟩, is retained as **both** 2 and 3.
* The code takes the heavy positions to be zero and 1 in local coordinates, with W-valued graph labels on the eight θᵢ=1 positions. For each doubleton type its first heavy W pair is normalized to {0,d} and the second has either relative coset modulo ⟨d⟩. The aggregate of the omitted W translations is retained via one sign correction per independent positive character in (2). This allows a genuine W translate for either sign choice jointly. It does not change the ξ magnitudes.
* In Q the product of the two positive graph signs has transform supported at just the two ξ high positions, differing by θ₁. It is thus an affine character on the eight singles up to global sign. Every affine bit on these eight positions is the restriction of a linear bit on J, since θ₁=1 there. The common shear (w,z)↦(w+Γz,z) in F can subtract any two such linear bits, one per W coordinate. Thus we may set the two Q graph bits equal and take the least representative modulo adding a linear bit. This gives seven Q rows out of 1792. The same shear acts on both other cells and their relative heavy cosets, all enumerated. On sheet η it shifts every spectrum by Γᵗη in the **same** frequency coordinates, so in particular the three ξ high sets are translated together. Re-centering at the local heavy positions changes the W origins by Γaᵢ, already allowed by the aggregate sign correction.
* Each row records the two positive support and minus-sign masks and the ξ magnitude-eight mask. The two remaining cells have 256 rows for each N difference or 1536 rows for P. On each positive sheet the third support mask is forced by (1). The common bright mask is then the intersection of the first two. On it the product sign corrected by χ_t(A) must be constant, checked separately for both positive sheets. Only then are the three ξ supports tested for disjointness.

The two aggregate displacements and nine ordered choices of nonzero W differences give 18 entries. The running totals after the support test, first phase, both phases and ξ disjointness are 917504, 53248, 4352 and 0. At every entry reaching both phases the log gives an actual three-row witness in F: low four bits for J, high two bits for W. All positive full coefficients are recalculated directly; the common ξ shifts are tested on these witnesses for all 256 shears. This auxiliary check does not use the details of §§3–5, and no count is asserted to be an orbit count.
