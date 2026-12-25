# Exchange rectangles of genuine 333 sets; improved intersection-4, 5, 6 inverse prices

Zhang, Yongxian

Work on the selected rank-42 determinant-49 {026,228,230} face with the [actual signed 333 spectrum](https://github.com/mxym/math/commit/81df9236fd992ac2fcceac867f91ac3cab0d3abd). The last two restrictions on the **shore** edges of a difference axis specialize to the no-Fano, G333=412, (M,S)=(0,1), G335=G444=0 face where the [actual common-shape prices](https://github.com/mxym/math/commit/e72ea292f6095f7a2e281353f481250bfa3d2e66) were proved. All vector equalities below use actual 99-coordinate indicators. We do not exclude any whole rank or assert realizability of a surviving price.

## Which exchange rectangles can actually be charged?

Take two different splittings of the same sum of two 333 indicators. They have the same common k-set K, the same 33+k omitted sites O and the same 66−2k singly occupied sites Z. The four constituent marks are distinct. If the two cross-intersections have orders i and j, each occurs on exactly two cross-pairs and i+j=33+k. Every genuine intersection is in {3,4,5,6,9,10,11,12,13,16,17,18,19,20}; already k≥8 makes a repeated splitting impossible. For k=3,4,5,6 the full list is

|k|unordered cross orders {i,j}|
|---|---|
|3|{16,20}, {17,19}, {18,18}|
|4|{18,19}|
|5|{19,19}|
|6|{19,20}|

Indeed in physically normalized F₇² coordinates the signed residue of any centered mark r_T=1/3−1_T is on c²=1 and r_T·r_U=|T∩U|−11 reduces to c_T·c_U. The four residues sum in pairs. verify.py checks all 8⁴ ordered signed choices and both cross-products, without assuming this necessary table proves realizability. In particular *all* alternative splits at k=6 have cross orders 19/20, not an optional subset.

A **rectangle** is one unordered pair of different splittings of a fixed sum. Its two side directions are unoriented actual differences of indicators. Each occurs on a pair of parallel sides; distinct rectangles are not implicitly quotiented by any graph symmetry. Let R_k count all rectangles at common size k, with a subscript i,j when a particular cross type is distinguished.

For a signed representative q of an unoriented true 026 which actually occurs as a difference, orient each intersection-20 edge T,U by r_T−r_U=q. Its two 13-point shores are fixed and only its common 20-set K varies. The possible signed residues of r_T are the two intersections of c²=1 with c·ρ(q)=13 in F₇ (they are interchanged by c↦ρ(q)−c); let m_+,m_- denote their actual counts. For any two different exchange edges their common 20-sets meet in h: the two same-side cross-orders are 13+h, the other two h, so h=3,4,5,6 initially. Equal r_T label forces 2+h≡1 mod 7 and h=6. Unequal labels force 2+h≡13−1 mod 7 and h=3. The opposite cross-pairs are the two splits of the same sum. Consequently
```
 Σ_026 [binom(m_+,2)+binom(m_-,2)] = R₆,
 Σ_026 m_+m_- = R₃;₁₆,₂₀ .
```
Every rectangle in either indicated type is counted once: exactly one of its two side directions is 026. Nonexchanging axes have zero counts.

For an exchanging 028 orient similarly. It is a unit field with 14 points per shore (as an indicator difference), has zero residue, and each oriented T,U has the same signed mark label c. Write n_c for the actual exchange counts. Two different common 19-sets meet in h. Equal-side cross pairs meet in 14+h, other pairs in h. Thus 3+h≡c·d (mod 7); the four possible h=3,4,5,6 correspond to c·d=−1,0,1,2. In particular labels with product −2 cannot coexist on that oriented difference; c·d=1 means c=d. The same physical rectangle count gives
```
 Σ_028 Σ_c binom(n_c,2) = 2R₅,
 Σ_028 Σ_{c<d, c·d=0} n_c n_d = R₄,
 Σ_028 Σ_{c<d, c·d=2} n_c n_d = R₆,
 Σ_028 Σ_{c<d, c·d=−1} n_c n_d = R₃;₁₇,₁₉ .
```
The factor two at k=5 is because both side directions are distinct 028 axes. The other types have only one 028 direction each. All sums are unchanged by reversing an axis. The forbidden −2 relation on the eight signed mark labels is an eight-cycle, so at most four labels occur at a single oriented 028 axis (the verifier checks this directly).

On the N412 face an actual 026 exchange cannot use a shore with four or more edges, and an actual 028 exchange cannot use a shore with five or more. For either side P=T∖U, |P|=33−k. Both U and T induce two-regular graphs: counting the K−P edges from either end gives 2k−2e(K)=2(33−k)−2e(P); similarly for Q. Hence e(P)=e(Q)=e(K)−2k+33. At k=20 and 19 the previously certified bounds on e(K) are 10 and 9, giving the asserted 3 and 4. In particular the entire four-matching 026 shore class is unavailable for R₆ and R₃;₁₆,₂₀. This is not an exclusion of the axes themselves.

## Local leverage: cheaper upper bounds on all the 341/343/345 inverses

The numbers of unordered true splittings p of any one sum at k=4,5,6 satisfy respectively **p≤11,10,10**. If some z∈Z has two neighbors in K, the bounds improve to **8,6,6**. Thus R₄≤5J₄, 2R₅≤9J₅ and 2R₆≤9J₆, where J_k counts unordered actual pairs of marks at overlap k. The inequalities also hold when a true coordinate sum has no or only one splitting. At k=5 the old upper bound was [12](https://github.com/mxym/math/commit/0f574a02fe93851949e4350a82c57e94211f2528). The bounds are scope-wide, not averages.

Let σ_i be the difference of the two indicator vectors in splitting i. It vanishes on Y=K∪O, has ±1 on every z∈Z and lies in the actual −4 space. The cross table above gives Gram G for these vectors as follows. At k=5 G=56I. At k=4 or 6, all their residuals are on the same projective line: the off-diagonal products are ±2, their equal squared residues are respectively 2 and −2, and the only points on that norm circle giving product ± its own norm are the equal/opposite points (or check the eight labels). Orient the splitting signs consistently; then G=56I+2J when k=4, G=56I−2J when k=6. This statement concerns any chosen subset of splittings. Wherever an inverse is used below the tested subset has fewer than 28 members and its Gram is positive definite.

Take an actual z∈Z; let b be its number of K-neighbors. In either splitting z belongs to one mark, so b≤2. Subtracting the two equitable partition equations, or applying the field equation to 1_K−1_O, gives |N(z)∩O|=6+b. Hence d=6+2b of its 14 neighbors lie in Y and all σ_i vanish there. Those d vertices induce a matching of t edges and singles, with t≥max(0,d−7) since N(z) consists of seven disjoint edges. For the actual −4 projector P, W=63P=27I−9A+J. The W-principal block on those d neighbors is 27I−9M+J with M the matching; its entries against z are all −8. In the inverse of 27I−9M the contribution to 1ᵀ(27I−9M)⁻¹1 is 1/18 per matched vertex and 1/27 per singleton, totalling (d+t)/27. The elementary rank-one update therefore bounds the diagonal of the projection onto the span of the σ_i by
```
   (28−64(d+t)/(27+d+t))/63 .
```
Indeed that span is orthogonal to the projections of all these d coordinate vectors. The displayed number is the squared length of the physical projection of e_z after subtracting their span. It is ≤4/21 when b=1 and ≤4/35 when b=2.

For k=5,6 the diagonal of the projection onto any m chosen signs equals σ(z)ᵀG⁻¹σ(z)≥m/56. At k=6 one can test an 11-subset, so there is no issue at the formal singularity m=28. There is some b≥1 because Σ_Z b=4k−4e(K)>0 (the k=5 core is independent by the forbidden 127; at k=6 three core points spanning 2 or 3 edges would give the neutral field (1_K−1_O)−Σd_x of square 48−14e = 20 or 6, both banned, so the core is at most a matching). This proves p≤10, and p≤6 if b=2 occurs. If the four Z-neighbors at such a b=2 site have 0,1,2 edges among them then the d Y-neighbors have t=3,4,5 respectively, lowering its price to 6,5,4.

At k=4, K is independent: a common edge at k=4 would yield the [forbidden charge-one square 25](https://github.com/mxym/math/commit/f914c38b11d1fef3c6ab64cc4e3da182a1158e6d). In an m-subset of consistently oriented splittings write r(z)=Σ_i σ_i(z). Its projection diagonal is (m−r(z)²/(28+m))/56, at least m/[2(28+m)]. For m=9 this already exceeds the b=2 upper budget, so a b=2 site allows at most eight splits. If no such site exists there are exactly sixteen b=1 sites, since Σ_Z b=16. For m=12 their leverage bound forces r(z)²≥(12−56·4/21)·40, hence |r(z)|≥8 by parity. But over all sites Σ_z r(z)²=1ᵀG1=12(56+24)=960, less than 16·64=1024. Thus 12 splits are impossible also in this case.

The old no-overstatement rule remains important: a small inverse tariff is not a full nonexistence proof. Standard-library exact check: `python3 -I -B verify.py`.
