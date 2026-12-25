# Rank 40: a four-stock population with arbitrary 026, and an unrestricted 020 splitting constraint

Zhang, Yongxian

These are necessary conditions on a hypothetical rank-40 graph, not exclusion of the rank.

**1. Unrestricted.** Let E8 count unordered true 018 pairs with absolute product eight, L20 unoriented 020 axes, T the actual (020,024,028) boxes, and Z the actual (020,026,026) boxes. Without *any* shell absence:

    E8² ≤ L20 [4 E8 + 8(T+Z)],     E8 ≤ 4 L20+T+Z.

At a physical q of norm 20, orient q and write its splittings q/2±t with t²=13. By the [full angle table](https://github.com/mxym/math/commit/5514aa6f9b185959e190334e439f02cab490720f) the absolute centered products between distinct splittings are 0,1,2,3,5. The first two precisely give Z,T. In a subfamily avoiding both, projected rays are distinct (signed repeats would give ±13≡±1 mod 7), and pair residues have centered magnitude 2 or 3, **including the real product of magnitude 5**. In the true rank-40 nonsplit four-space fix q mod 7 by Witt extension and enumerate its perpendicular norm-13 rays. The maximal compatible subsets are 28 triples and 56 fours. Thus with n actual splits and b bad pairs at q we have n≤4+b by deletion, and n²≤4n+8b by Turán. Sum, use Cauchy over actual q, and count each T and Z on its unique 020 axis. No independent nonemptiness assumption is needed.

**2. Actual inverse at an all-2 four.** Suppose raw 016 is absent. Among four splittings on a fixed true 020, call a set pure when all six real centered products have magnitude two. There are fourteen possible projective four-sets (the other 42 fours each have four finite edges of magnitude three). Every pure set has signs, unique up to simultaneous reversal, for which all six products equal −2. The four finite signed residues sum to zero (the checker verifies all fourteen). Consequently W=sum t_i is integral (four 018 endpoints minus twice q), neutral, original/native and has norm 28; W·q=0 and W·t_i=7. No prior existence of native 028 is assumed.

For a fixed pair of actual unoriented axes q, W there are at most **two** pure sets yielding that ticket. Fix the sign W and a realizing signed four. Any participant of a second four not among the first four has W·t=7. All its products with first-four members lie in [−3,3] because raw 016 excludes |5|, so are the unique signed lifts of their residues. Of the 56 oriented finite rays, exactly the four negatives of the first four have signed-lift sum 7. For a new participant in class i the products with the originals are +1 on i and +2 elsewhere. No mixed four can have sum W, since mutual products must be −2. A second all-new four has at most one per opposite class: on the same aligned finite ray two different splits have product −1, not −2. Once all four classes are chosen, any additional distinct candidate in these new classes has product sum −1−2−2−2=−7, not 7, against the second four. This proves the two-preimage assertion.

If two distinct preimages exist, match their oriented t_i and t'_i by opposite residues. The four integral native U_i=t_i+t'_i have norm 28, are mutually orthogonal, are perpendicular to q, and sum to 2W. Their four lines and the eight lines of the half-sums (±U_1±U_2±U_3±U_4)/2 give **twelve distinct actual native 028 lines** perpendicular to q. The half-sums are integral native because each differs from W by an integral sum of native U_i. No claim that every such field has unit entries.

**3. Population when raw 016 and raw 020 are absent.** Unlike [the previous population cut](https://github.com/mxym/math/commit/0a85b202b3012cad0ba0b3c514b2e3ac537e849b), raw 026 is completely unrestricted, as are 024 and 337. Write N_t for the genuine signed-unit inventory in the conventions of that certificate. Then

    N125+B337+N026+7N121 ≥ 503.

If the entire payment comes from N026 then N026≥574 (antipodal); if from N121 then N121≥74. More precisely the coefficients of the four actual populations in the bound with right side one are respectively
6313067/3174535080, 1213445/634907016, 23575309/13491774090, 1467285937/107934192720.

Use exactly the old rational prices. Besides releasing u026 and u121, opening raw 026 changes the 018 angle list: let E5 count the new pairs at angle 5. The two squared-count inequalities each acquire +2 E5 and each finite-real probe acquires twice its independent-vector product at angle 5, using the real normalized spherical factor of its own degree. (5 is not ±4 mod 7, so there is no same-ray correction.) The priced total gain is A5 E5, A5=16401/176363060. The 028-chord inequalities remain valid: across two splits on 028 the products are 7±h, with h=0 producing the two 022 axes and |h|=1 producing a 020; |h|=2 requires angle nine, |h|=3 raw 016, and larger products are impossible. All retained colored atom/nonnegativity rows are unchanged. The fixed-extension L022 expression gains (L026+B337)/2, with L026=G026/2. In particular that gain is not B337/2 alone.

Let Y count actual (022,024,026) boxes. At any 026 the distinct doubled centers have norm 46 and must have mutual products ±2: the other two possibilities need 016 or 020 as shown in the [full angle table](https://github.com/mxym/math/commit/5514aa6f9b185959e190334e439f02cab490720f). Their projective images are distinct, and maximal cliques in the single magnitude-two relation on 21 rays all have size three. Thus E5≤3L026 and Y≤3L026; every pair on such a 026 is one Y. At a true 024 the centered products are 0 or ±1 (±2 needs 020 and ±4 needs 016). Images are distinct and maximal cliques have size four. Removing one member per |1| edge leaves ≤2, by the finite census; hence E6−2L024≤Y.

At a true 022 the doubled centers w have norm 50 and pair products ±2, ±6 only. The former give Y and the latter a (022,022,028) complementary box. Within an aligned fiber the real product is −6. A coherently switchable −6 set has at most seven physical members: the half-sum of eight would give raw 016. Fix the first ray by transitivity; direct maximal-clique enumeration on the 28 rays gives 26,30,6,2 cliques of sizes four through seven. Canonize under genuine permutations and signed changes. On each template assign nonnegative integer multiplicities respecting the ≤7 bound on *every* coherent subset; no PSD relaxation is needed. Write n for size, d for same-ray pairs, e for distinct-ray |6| pairs, and y for |2| pairs. The resulting 1,136 tuples cover every true case (converse not required). Native/nonnative complementary boxes sum globally with factors 2 in d,e, whereas every y is seen once on the 022 shelf.

With a,b,c,d0 the old positive prices of stock22/4, stock22/6, 22no20, 24no20, respectively, put

    H=a(n+d−29)+b(d+e−n−40)+c(n−10).
    
All y=0 tuples have H≤0, all y>0 have H/y≤k=145621/1199268808. These are the only 022 capacity inequalities paid in the original dual. Thus all these deficits together cost at most kY. Let theta=29a+40b+10c and alpha,beta be the original population coefficients. Correct the old 153-coordinate price identity using the terms just listed (T0=T1=E8=u020=G016=0). This gives

    1 ≤ alpha N125 + beta B337 − e(u026) N026 − e(u121) N121 
           + (theta/2) L026 + A5 E5 + (k+d0)Y.
    
Here e denotes the old signed equality prices. Replacing E5,Y by 3L026 gives coefficient Z=5955551/1499086010 for L026. The original rank-40 atlas identities in each of its 139 coordinates give G026=N026+8N121 (N121=G121). Substitution gives the four rational prices above; the last two are below alpha and 7alpha respectively, and ceil(1/alpha)=503. All prices nonnegative after substitution.

**Reproduce.** Run the previous population verifier on its two pinned inputs as in its README. Run `python3 -I verify-four.py` and `python3 -I verify-pop.py PREVIOUS_POPULATION/prices.json RANK40.json.gz`. The latter uses only the standard library, the identical earlier prices, and the original atlas. No optimizer or sampled inequalities. These are inventory restrictions, not a proof of nonexistence.
