# The entire second entrance requires 349,108 genuine 234s and 120,868 distinct charge-four sums

Zhang, Yongxian

Let G count actual charge-positive 234 fields Z (six positive stations, 28 negative stations, squared norm 34), B the charge-positive 337 population. The rank-38 entrance in which genuine 018 is absent and genuine 026 is present satisfies G≥349,108. No upper or lower restriction on B is imposed. Form the graph on these G fields in which two fields are linked when they share at least three physical positive stations and their uncentered scalar product t is at least 15.

| Domain | G lower | pairwise vertex-disjoint links | distinct vectors Z+Z′ from links |
|---|---:|---:|---:|
| entire second entrance |349,108|58,408|120,868|
| furthermore B≤5,000 |564,502|166,105|576,994|

Each counted sum is a genuine sum of two different fields, of charge four and squared norm 98–122, with at least three coordinates equal to +2. We **do not** call such a sum a signed-unit field. Its largest positive entries recover all the common positives. The two rows overlap. The earlier [high pairs marked by a shared positive edge and negative triangle cap](https://github.com/mxym/math/commit/4435a373446660f907fae44576a603251b3c3da7) are not counted additively here: unlike that graph, our link requires three common positives but no adjacency. The lower bounds do not exclude the second entrance.

## Counting all fields, then their positive triples

Use the proved [genuine 234 stock](https://github.com/mxym/math/commit/7c49dc92d98efe5d83c5e0d568675195c3d5beaf), the entire raw charge-two cost-34 shell minus 16g+2B where g is the true 121 count. Its 83-term price gives G≥564,502 when B≤5,000. Here a separate 45-term price gives G≥1,139,834,666/3,265 on the full entrance. The checker reconstructs the stock and all 221 coordinates, uses no B-truncation row, and checks signs on every inequality. The row names and sources (ordinary star bound, whole-rank grid row, Fano cap etc.) have the same conventions as in the cited 234 stock proof and its original-221 predecessors.

There is no triangle in the positive shore of a true 234: summing its three station columns on a positive triangle and subtracting Z would give charge one and squared norm 7. Thus each six-point positive shore marks exactly 20 triples among the 98,406 independent triples, 49,896 one-edge triples and 8,316 induced paths of the physical graph. These bin counts follow from the SRG parameters: 231 triangles; open paths number 99 binom(14,2)−3·231; the one-edge count is 693·97 minus twice the path count and thrice the triangle count.

For a fixed triple Q of type e=0,1,2, center every field positive there by x=Z+2/9. It has sum zero, lies in the real −4 space, has squared norm 262/9 and has value 11/9 at each of the three sites. Let P=(3I−A+J/9)/7 be the real orthogonal projector. All x in the bin have identical projection onto the span of the three columns of P indexed by Q. Adding back the centering constant 44/9, its squared length is
```
rho[e] = 44/9 + (11/9)^2 1^T (P_QQ)^(-1)1 = 143/10, 528/31, 1595/76.
```
For n fields in this bin the sum of **ordered** raw products (including diagonal 34) is therefore ≥rho[e]·n².

The Gram of the x has rank at most six modulo 7: indeed 9x=9Z+2·1 is an integral neutral −4 field and 9 is invertible. The familiar rank bound follows by reducing the saturated rank-44 neutral eigenlattice: the rank-38 column space of 27I+J−9A is in its mod-7 radical. A set of seven distinct fields all of whose pair products are exactly 14 would have centered Gram 20I+(82/9)J, nonsingular in size seven mod 7, impossible. Thus at least τ(n)=6 binom(floor(n/6),2)+(n mod 6) floor(n/6) unordered pairs have raw product unequal to 14. Subtracting 14 from each product and absorbing the deficit of every low unequal pair yields
```
sum_{unordered pairs in bin, t>=15} (t−13) >= H_e(n),
H_e(n)=max(0, (rho[e]−14)n²/2 − 10n + τ(n)).
```
This applies to **any subset** of the fields in a bin. For a subset without links the corresponding n is at most 44, 6, 2. Dividing the total triple capacity by 20 gives at most 232,293 fields unmatched in any maximal matching. Pairwise vertex-disjoint links therefore number at least ceil((G−232293)/2).

For a separate total incidence count, each H_e is discretely convex. At slope L we use the global supporting line H_e(n)≥Ln+min_j(H_e(j)−Lj). Minima are checked by the script, including the increasing tail. Since the total bin load is 20G, at G≥349,108 the slope 614/31 forces total weighted incidence at least 3215087378/95. At G≥564,502 the slope 779/20 gives at least 951577575227/5890. An individual pair with k common positives and half squared distance r=34−t contributes exactly binom(k,3)(21−r), with k≤6, 7≤r≤19.

## Controlling the actual long-sum multiplicity in the absence of 018

Fix one sum 2c. Its splittings as two actual equal-norm charge-two fields are c±v_i, with ||v_i||²=r/2. Distinct unordered splittings have *both* v_i−v_j and v_i+v_j nonzero integral neutral fields (differences of endpoints), and their squared lengths sum to 2r. The minimum neutral norm squared is 14. Hence for r<14 only one split is possible. For r≤16 a sum admits at most two splits by the [short same-angle argument](https://github.com/mxym/math/commit/96295b3470a15b8c02ff0a11e2cd293eeec44d59): for three splittings one vertex has two same-typed shorter differences of cost 14 or 16, with product at least (28−(2r−14))/2≥5, which is impossible. This uses only integral neutral *differences* and the equal endpoint costs, not the charge of the endpoints. The two incident short fields are distinct even up to sign: equality identifies the opposite splittings, and opposite equality would make the base vector a midpoint of two distinct vectors of the same length. Neutral fields of these small norms are genuine units, since translating a double coordinate would give charge-one squared norm at most 11, below 21.

For r=17,18,19 the shorter cost per pair of splittings is even and at most r; 18 is absent in this entrance (every neutral cost-18 field likewise has no double). Therefore its cost L_ij is 14 or 16. Both are strictly less than r. Write H=2 Gram(v_i), H_ii=r, H_ij=s_ij(r−L_ij). The short physical field on edge ij is f_ij=v_i−s_ij v_j. Four splittings would yield a labelled K4 of six short fields. Independently flipping v_2,v_3,v_4 permits all three first-row signs to be positive, leaving precisely 2^6·2^3=512 signed tables at each r. For every two short edges ij,kl check exactly
```
2<f_ij,f_kl> = H_ik − s_ij H_jk − s_kl H_il + s_ij s_kl H_jl.
```
Distinct Fano lines have [absolute product 1,2 or 4](../2026-12-20-norm14-all-intersect-orthogonal-ten.md); distinct ordinary 016s have [absolute product at most 4](https://github.com/mxym/math/commit/a71ca16304148ea382621e65b70d710c59a7c05d); [the mixed absolute product is at most 6](../2026-12-24-all-fano-016-mixed-sidon-and-wedge-inventory.md). For edges incident to a common vertex the two lines are distinct by the midpoint argument. For *disjoint* edges we explicitly allow equality up to sign at the full diagonal absolute product, since their lines might coincide. All three sets of 512 tables give zero survivors, even without checking real PSD. At most three splittings are possible.

Finally k is determined by the fixed sum (its number of +2 entries), and r by its norm. A sum can contribute at most 20 times the maximum of (21−r) times the appropriate split cap 1,2,3 over 7…19, namely 20·14=280. Dividing the weighted incidence counts by 280 yields the table. No unproved maximum on the total supply of these sums is assumed.

Run `python3 -IBu verify.py` in this directory in the full repository, or pass the three pinned inputs `atlas.zip base.py stock.py` as in the genuine-stock proof. `python3 -IBu triangles.py` is the standalone exact physical and finite-count replay.
