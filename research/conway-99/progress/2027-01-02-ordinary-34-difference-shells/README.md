# Short differences for a perpendicular 34-axis configuration

Zhang, Yongxian. Work in any hypothetical SRG(99,14,1,2), with no rank or palette assumption. Suppose two perpendicular ordinary families have sizes (18,16) or (17,17), each oriented with every internal product +2. The following is **conditional on that finite graph configuration**, not a nonexistence claim about it. At Seidel rank 42 these are the only outstanding configurations with 34 ordinary axes. Their ordinary fields have sixteen signed unit entries, sum zero and adjacency eigenvalue −4. Coherent fields agree in sign everywhere they overlap; see [no light](../2027-01-02-all-rank-ordinary-no-light-pair/README.md).

Write A for adjacency, V for the matrix of the 34 actual field columns, s and t for the sums of the two families, J for the all-ones matrix and
```
H = 2A − 6I + VVᵀ ,      Λ = { Hc : c integral, Σc=0 }.
```
Every vector Y=Hc in Λ is a neutral integral −4 field. Indeed A²=12I−A+2J and AV=−4V give (A+4I)H=4J and H1=22·1. On the two family blocks VᵀV=14I+2J; direct multiplication gives
```
H² = 8J − 14H + 2ssᵀ + 2ttᵀ.
```
Set a=c·s, b=c·t. The products of Y with the fields in the first and second families are the constants 2a, 2b. In particular they are intrinsic to Y. Its squared norm N obeys N≡2(a²+b²) (mod 14) and N≡0 (mod 4), the latter because cᵀHc≡a+b (mod 2) by H≡VVᵀ (mod 2). More generally for two such vectors, Y·Y'≡2(aa'+bb') (mod 14).

**The only vectors of squared norm below 24 are zero.** For clarity the short-field inputs used here admit elementary proofs. Use the literal dₚ=(3I−A)eₚ of charge one, squared norm 23; a charge q field has sum −11q, (A+4I)w=−2q·1 and w·dₚ=7wₚ+2q. A nonzero neutral field of norm at most 12 with an entry of absolute value ≥2 shifts by the appropriate signed dₚ to absolute charge one and cost at most 7, below its mass 11. If unit, write k≤6 for the number of positive entries. Every positive station sees at least four negatives, so 6k≤2 binom(k,2), impossible. The same reasoning rules out all nonzero neutral cost below 14, since neutral cost is even. A charge-one field of cost ≤19 cannot have a positive double: shifting it produces a nonzero neutral of cost ≤10 (the literal itself costs 23); a negative double instead shifts to charge two of cost ≤18, below mass 22. If unit, there are k≤4 positives and 11+k negatives, each seeing at least two positives; this requires 11+k≤2 binom(k,2), impossible. Thus absolute charge one costs at least 21.

A neutral of cost 16 is therefore unit, and is ordinary. (Its shores are independent by the ordinary 016 classification.) It cannot itself be ± a member: it has constant products with a family of size bigger than one. Products of distinct ordinary axes have absolute value at most four. Up to order, the mod-seven possibilities for (|a|,|b|) at 16 are (0,1),(2,2). The former extends the nonzero bucket by one while keeping perpendicularity; this either violates the [coherent cap 18](../2027-01-02-ordinary-cut-cap18/README.md) or produces the forbidden [18+17](../2027-01-02-ordinary-orthogonal-eighteen-seventeen/README.md). In the latter, the new ordinary field has at least sixteen heavy neighbors in the same coherent bucket, contradicting [at most twelve](../2027-01-02-ordinary-coherent-heavy-twelve/README.md).

At N=20 the mod-seven condition forces at least one of |a|,|b| to be ≥3. For its bucket of size k let m be its unsigned physical load. Then Σm=16k and Σm²=14k+2k². For any integral Y in the preceding setup with corresponding constant product 2a,
```
2|a|k ≤ Σ m|Y| ≤ 2N+sqrt( N (2k²−50k+396) ).
```
This follows from Σ|Y|≤N and Cauchy on (m−2)·|Y|. The right side is strictly below 6k for k=16,17,18 and N=20; no unit assumption at cost 20 is needed.

**First two possible shells.** At N=24 every field is unit: an entry of absolute value ≥2 shifts to absolute charge one of cost at most 19. Modulo seven one square is 1 and the other 4. Any representative except (|a|,|b|)=(1,2) or (2,1) would have magnitude ≥5, excluded by the displayed bound. At N=28, −1 is not a square mod 7, hence a,b are both multiples of seven. The bound now rules out magnitude seven. Thus every cost-28 vector in Λ is perpendicular to every constituent field.

Write Y=Hc for any vector on this last shell. It satisfies HY=−14Y and (Y·Z)/14 is integral for all Z in Λ. Consequently the reflection Z↦Z−(Y·Z)Y/14 permutes Λ and preserves each ordered pair (a,b). The length-28 vectors divided by sqrt(14) form a possibly empty, reduced simply-laced root system in their span, in the at-most-ten-dimensional space perpendicular to the 34 independent axes inside the −4 eigenspace. Each length-24 vector has product 0 or ±14 with each unscaled root. Two different length-24 vectors of the same (a,b) have mutual product −4 or 10: both their sum and difference are nonzero and cost at least 24, and their mutual product is 10 modulo 14.

In particular, if two physical columns Hₓ,Hᵧ differ by cost 24, their signed load differences have absolute values 1 and 2 in some order. Put Tₓ=Vₓ·Vₓ, the total unsigned load. Hₓₓ=Tₓ−6, and the pair norm identity gives Tₓ+Tᵧ=11+2Hₓᵧ. The two integers Tₓ−6−Hₓᵧ and Tᵧ−6−Hₓᵧ both have absolute value at most one because the difference is unit, and sum to −1; hence the two total loads are exactly 5+Hₓᵧ and 6+Hₓᵧ, in some order.

Run `python3 -IBu verify.py` for the exact integer scalar and congruence checks. Nothing in this argument assumes that the 24- or 28-shell actually occurs.
