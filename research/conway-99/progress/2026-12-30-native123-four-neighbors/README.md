# At most four neighbors in the native 123 graph; the eleven-word pentagon is impossible

Zhang, Yongxian

In any hypothetical rank-38 Conway graph, at every palette, a genuine original-native 123 field has at most four genuine original-native partners of scalar product −12. Consequently the previously open five-cycle type of a binary dependence on eleven distinct original-native Hoffman 22-cocliques is impossible. The only remaining necessary eleven-word shape is **one nine-cycle plus two isolated labels**. On the kw support (precisely genuine 018, 026, 024, 230), **no eleven-word exists**. This does not exclude kw, nor does it assert that the nine-cycle is realizable elsewhere.

**Set-up.** Negate the conventional 123 fields so their total mass is +11: write Y=+1 on a large shore B of size 17, −1 on a small shore P of size 6, and zero on Z of size 76. The field equation is (A+4I)Y=2·1. The [girth-six theorem](../2026-12-30-native123-018-frame/README.md) proves that, for neighbors Y_i of Y, Y+Y_i=χ(C_i), with distinct original-native Hoffman 22-cocliques C_i, pairwise meeting in exactly eight. Indeed labels C_i contain eleven points of B, none of P, and eleven of Z. Two such labels meet in at least five points of B; the only possible native intersections at this rank are 1 and 8. Set A_i=B outside C_i (six sites), U_i=C_i∩Z (eleven sites). Y_i has small negative shore A_i and large positive shore P∪U_i.

Let e count edges inside P. At a site of P the degree into B equals 6 plus the degree into P; at a site of B the degree into P equals 2 plus the degree into B. Counting P–B edges at both ends shows that B spans exactly e+1 edges. All unordered pairs in P have together 30−e common neighbors, counted with multiplicity. Sites in B already contribute at least 17+4(e+1), since binom(2+d,2)=1+2d+binom(d,2). Thus e≤1, and the same applies to the small shore of **every** genuine field, so e_i=|E(A_i)|≤1. For z∈Z let h_z count neighbors in P. Counting all P-incident edges gives Σh_z=48−4e. The preceding pair count gives Σbinom(h_z,2)≤9−5e. Hence the number of sites in Z blind to P is at most 76−(48−4e)+(9−5e)=37−e, using (h−1)_+≤binom(h,2).

**Two exact local counts.** A_i covers every edge of B, because B outside A_i belongs to independent C_i. Summing the B-site degree formula on A_i therefore gives E(P,A_i)=12+(e+1)+e_i. On P the field Y_i gives d(A_i)=2+d(P)+d(U_i). Subtraction yields E(P,U_i)=1−e+e_i. Thus at most this many sites of U_i fail to be blind to P.

For two indices write m=|A_i∩A_j|. Their two large positive pieces inside B meet in 17−(12−m)=5+m, so |U_i∩U_j|=3−m. At **any** z in this latter intersection the original field gives d_B(z)=2+h_z≥2, but the independence of both C_i,C_j puts every such neighbor inside A_i∩A_j. Thus either m=3, or m=2 and U_i∩U_j is one point adjacent to both points of A_i∩A_j. In particular distinct U's intersect in at most one point.

**Five leaves lead to a contradiction.** Select five if there are at least five. Write w for the number of empty U-pairs, h(z) for the number of selected sets U_i containing z, and D=Σ_{h(z)>0}binom(h(z)−1,2). Double counting the first two incidence moments gives exactly
~~~
|union U_i|=55−(10−w)+D=45+w+D.
~~~
But the blind-site budget and the five individual nonblind-site budgets give |union|≤37−e+5(1−e)+Σ e_i. When e=1 the latter is at most 41. When e=0, B has a single edge ab. All five A_i meet it, and exactly t=Σ e_i contain both a and b. The bound becomes w+D≤t−3, hence t≥3.

For those t double-covering indices, any nonempty intersection U_i∩U_j must have m=2, so the two common sites of A_i,A_j are exactly a,b. Its unique member is therefore **the** common neighbor c of the adjacent vertices a,b (λ=1). If k of these t sets contain c, at least binom(t,2)−binom(k,2) of their pairs are empty. If k≥1, c contributes at least binom(k−1,2) to D; if k=0 all pairs are empty. In every case w+D≥binom(t−1,2)>t−3 (t=3,4,5). This proves the bound on degree. Only the rank-38 native label intersection rule is needed beyond the physical field equations and genuine shores.

**Eleven-word consequence.** Edges of the eleven-label intersection diagram indicate intersection 1, nonedges mean 8. For the five-cycle write D_1,…,D_5 for its five cocliques, C_1,…,C_6 for the isolated cocliques, and identify each with its indicator. Then
~~~
Y=(Σ C_i−Σ D_j)/2,       Y_i=C_i−Y  (1≤i≤6).
~~~
The binary word makes these integral; the [original-native eleven-word invoice](../2026-12-30-kw-native123-window/README.md) proves they are actual genuine original-native 123 fields (sign here is mass +11). Explicitly, all seven squared norms are 23, their mass is 11, and each has inner product 11 with a C_i, excluding the 99 literal station fields, whose products are −3 or 4. The rank-38 original-native membership follows by division by 2 in the mod-7 native test. For fixed i, Y·C_i=11 implies Y·Y_i=−12, and distinct C_i give six distinct partners. This contradicts the bound just proved. The [eleven-word reductions](https://github.com/mxym/math/commit/5b0e283d7cba2fceec4ed55f12e765f3d4cb5c32) leave only the five- or nine-cycle. On kw the nine-cycle needs 36 distinct genuine original-native 123 fields while at most 15 are available, by the cited invoice and its exact original-coordinate certificate.

**Verification.** Run `python3 -IB verify.py`. The script independently checks the integer height bound by a dynamic program, enumerates the leaf/unique-cap arithmetic, checks the exact seven-field Gram products, and reconstructs the 36 genuine fields for the other eleven-word shape. No optimizer is required.
