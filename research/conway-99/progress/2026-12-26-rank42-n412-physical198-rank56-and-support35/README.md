# Five or six ordinary defect directions at physical price 198; seven real −4 fields never fit on 34 sites

Zhang, Yongxian

**Rank-free statement.** In any SRG(99,14,1,2), no seven independent real −4 eigenfields are jointly supported on 34 vertices. Also, a 29-point set supporting five such directions spans at most one triangle, and a 32-point set supporting six spans at most three. These statements require no native rank, determinant, symmetry, short-shell or station assumption.

**Selected station face.** On the determinant-49 no-Fano, rank-42 N333=412, (M,S)=(0,1) face, if the true price is **E=198**, the real rank of the integral defect K is either five or six, and its fields have common support inside at most 35 vertices. This covers all C=170,184,198; it assumes neither minimum pricing nor equal prices at every site. It does not exclude E=198, the whole 412 face, or Conway's graph.

## An unrestricted fourth moment beyond the single-polynomial estimate

Use the [induced-subgraph fourth moment](https://github.com/mxym/math/commit/1cd23a808cd7bdc2e28196001a74a7c43f9d652b). For the induced adjacency on n sites, let e be the edge count, m the sum of squared internal degrees, t the number of internal triangles and λ the largest eigenvalue. Its first five power sums are n,0,2e,6t and a fourth sum **at most 3m−4e−6t** by the graph codegrees. Removing k eigenvalues −4 gives the five relaxed sums s_j (j=0…4) by subtracting k(−4)^j. Form H₀=(s_{i+j})_{i,j=0}². If the k prescribed modes exist, then after also removing λ the matrix H₀−wwᵀ, w=(1,λ,λ²), is positive semidefinite: the true monomial evaluation Gram of the remaining eigenvalues has only received a nonnegative addition in its bottom-right entry. Thus
```
          det H₀−wᵀadj(H₀)w ≥0 .
```
The left side is a polynomial of degree at most four in λ. The [previous scalar square test](https://github.com/mxym/math/commit/3c5cfbbb18709f7263adefdf384bc32c076619f7) first bounds t using its exact unused margin, at 306 units per internal triangle. Apply the determinant to every resulting tuple relevant to the three claims. Translate λ=x+b with b=max(2e/n, floor(1000√(m/n))/1000)≤λ. Every coefficient, including the constant, is strictly negative on the cases at issue, contradicting the requisite determinant without any maximization or rounding in the favorable direction. Exact domain sizes:

| n,k | previous eligible e,m | full (e,m,t) checked here | desired exclusion |
|---|---:|---:|---|
| 29,5 | 81 | 35 | t≥2 |
| 32,6 | 102 | 11 | t≥4 |
| 34,7 | 7 | 7 | t≥0 |

The n=34 case had not been excluded by the earlier one-square test (all seven moment pairs require zero triangles). No symmetry of the vertex subset is assumed.

## The physical container at E=198

Use the [whole E184 result](https://github.com/mxym/math/commit/8eefcdb7747ee48d4a49826f4d3b2c8deee5a5be). Write e_x=||Δ_x||²−23 and c_x its minimum residue price. Each difference is a nonnegative multiple of 14. The u nonzero residues have u≤33 at C=198, u≤30 at C=184 and u≤27 at C=170. A zero-price column is a native d_z or the unique other charge-one short field s. If Δₓ=d_z, symmetry gives Δ_z(x)=3 and ∥Δ_z−dₓ∥²=e_z. Consequently such pairings are reciprocal unless z is one of the at most two expensive sites (the minimum nonzero neutral square is 22). A +14 site has e_z≤32 and at most one native source pointing to it, by [the one-expensive-site argument](https://github.com/mxym/math/commit/3c5cfbbb18709f7263adefdf384bc32c076619f7). A +28 site has e_z≤46 and at most two sources. Indeed three sources x₁,x₂,x₃ would give a neutral −4 field v=Δ_z−dₓ₁ of square ≤46 whose coordinates at x₂,x₃ are both ≥3. As v·d_x=7v(x) and two distinct station fields have product at most 2, v−dₓ₂−dₓ₃ would be a charge-two field of square ≤46+46+4−84=12, below its known minimum 28.

Mark the u nonzero residues, possible extra-cost sites and any unmatched native sources as the h-site core. Then h≤33: at C=198 there is no extra cost, at C=184 add at most two to u, and at C=170 add at most four. Outside the core and the m sites with Δᵢ=s all native pairs are reciprocal and K vanishes, as in the one-expensive-site proof. That proof's same-neighborhood and mixing argument still gives m≤41 (among the six positive s sites choose one of ordinary cost), common paired degree ℓ≤1 for m≥3, and m(29b−198ℓ)²≤49b(99−m)(99−b), b=99−h−m. When h=20,…,33 and m=3,…,41 the only numerically permissible cases all have h+m−3<35. But choosing any three repeated sites forces their neighborhood union off those three and the paired set to have ≥35 members by the same Bonferroni proof. Extra repeated sites off the chosen three are allowed: at most h+m−3 vertices remain. Contradiction. Hence m≤2, n=h+m≤35. If n=35, two repeated sites each have internal degree ≥12 so they force at least nine internal triangles (their respective link matchings deliver ≥5 each, with at most one shared). The fourth-moment bound on seven directions at n=35 permits at most eight. For n≤34 seven are already impossible by the new rank-free statement. This proves ordinary rank at most six. At every stage all assertions pertain to K's real directions, not merely a modular rank.

## Excluding real rank three

The [binary bound](https://github.com/mxym/math/commit/e56f6f9e10d703a119ce153c12a941b91464a4a8) excludes real rank two below E=296. Repeat the complete [ternary Gram and operator test](https://github.com/mxym/math/commit/602ab16bb5f80a7c74d2cbcd02add09a2a24730a), now at tr B²=345. The 131 spectrum/determinant pairs, 101 different determinants, 3,057 reduced Gram entries and 3,207 spectrum-labelled entries leave exactly three integral operators B. Two contain a true 022 and a true 026 of product 8 or 9. Their difference has square 32 or 30 and is signed unit, so the two unit supports meet only in like signs, in 8 or 9 points; their union is ≥39, contrary to the bound 35.

The remaining Gram has diagonal (22,34,34) and off-diagonal (10,9,−7). For each physical row z of its integral basis, use the projection bound zᵀG⁻¹z≤4/9, the three-column short translates, and
```
 e_z=zᵀLz∈{c_(e_z mod 7), c_(e_z mod 7)+14, c_(e_z mod 7)+28}.
```
This leaves just 16 nonzero row types up to sign. Each of these has **positive residue cost**; therefore the count of nonzero rows is exactly u, not just at most the container size. The first coordinate is signed unit or zero and is nonzero at exactly 22 sites. Enumerate the unsigned multiplicities of the seven first-zero row types (total ≤11), then the nine nonzero-first row types (total exactly 22). Match all six entries of the true second moment G=Σzzᵀ and the aggregate surcharge 0,14 or 28 with its applicable u-range. Just six nonnegative integral populations survive. Primitivity of H makes every nonzero binary combination a nonzero A-even codeword, of weight ≥8. This rejects three populations (each has a weight-six binary projection). On the native side use exactly the eight projective forms from im(L mod 7), since im Φ=im(HL) mod seven. The three other populations give either a weight 14/15, below 16, or a weight-16 absolute histogram (12,3,1) not in the [true weight-16 list](https://github.com/mxym/math/commit/9ac2d6efee74205e1aabaacff5589528c512ca69). No assumption that all three ternary basis coordinates are native is made.

## Excluding real rank four

Repeat the [four-dimensional native enumeration](https://github.com/mxym/math/commit/73a98c0b6d9cceb7cfbc3d59331191796201583f) with tr B²=394 and the **unrestricted** det G≥403³/968 floor. The physical short tests are adapted to 35 rather than 32 sites. Two 022 fields have |dot|≤9, with 6 or 7 ruled out because their difference would be unit 032/030 and their union ≥37. Both 8 and 9 are allowed in the enumeration. A 022 and 026 cannot have |dot|=8…11: their support overlap is ≥13, whereas at 8,9,11 their difference is unit and at 10 its square 28 permits at most one opposite overlap, giving at most 12. Two 026s cannot have |dot|=10…13: their overlap ≥17 contradicts the same short-square test. Two distinct 032s are impossible since their parity distance would be ≤6<8; a 030 and a 032 or two 030s are not deleted by that argument. The spectral coarse bounds 49^(4−k)[(198+49(4−k))/k]^k and det G floor justify all determinant factor loop endpoints. The largest enumerated Gram determinant is 261121, for which all the earlier KZ diagonal limits still suffice.

| positive eigenvalues k | spectrum/determinant pairs | distinct det G | ternary prefixes | full Grams | signed permutation orbits |
|---|---:|---:|---:|---:|---:|
| 1 |61|54|424|219|46|
| 2 |1146|443|1413|8170|1708|
| 3 |479|216|209|327|83|
| 4 |11|11|19|0|0|

Lift L mod seven as in the preceding paper. The trace on each residue/diagonal chart can be imposed by solving exactly for one off-diagonal entry rather than looping over it; the assertion on the full pre-trace domain is still the product of six interval lengths. Integrality of B supplies the final constraint. For the fixed candidate quartic f(x)=x⁴−hx³+p x²−c x+t and S=LG+49I=B², Cayley–Hamilton gives B(hS+cI)=S²+pS+tI. Traces through tr B⁶, det L, and the squared version of this matrix equation leave just twelve candidates, all with (det G,h,p,c,t)=(215600,−2,−195,−392,−196). In all of them det(hS+cI)=93489177600≠0. The unique rational B forced by this equation fails integrality in every case (integer adjugates and modular remainders). Hence no real rank-four possibility remains. This leaves exactly the necessary ordinary rank range {5,6}; no existence in either range is inferred.

Run `python -I -B support.py`, `python -I -B rank3.py`, and `python -I -B rank4.py` (NumPy for the integral lattice modules; no floating roots, no numerical optimization).