# A connected-component price for actual short 337 exchanges

Zhang, Yongxian

In rank 38 on the seven-marker face `{016,020,121,125,127,226,337}`, let N_m count unordered pairs of actual 337 sources of exchange radius at most 18 among m distinct sources with the same positive pair P. For every m,

    3N_m ≥ 4m−73.

This forces at least **27,413 actual short pairs** over the whole graph, or **28,228** in its S=1 subcase, up from [23,053/23,715](https://github.com/mxym/math/commit/7d888dce551ff207a700e282b1e69178c2f18013). No entire palette is excluded. Without assuming seven colors, on the **entire no-genuine-026 entry**, `3N_m + e_m ≥ 4m−73`, where e_m counts actual pairs at exceptional radii 7,8,9,12. These are not counts of axes. The same P cannot occur in two fibers; summation uses 4,158 nonedges.

### Inputs and distance assumptions

The [general twenty-source theorem](https://github.com/mxym/math/commit/7d888dce551ff207a700e282b1e69178c2f18013) gives N_m≥m−17 for m≥20. In particular if the short-pair graph has independence number 18 and m>18 then N_m≥2m−37: fix a long independent 18-set T. Each other source has at least one short edge into T. Those having exactly one are all mutually short, since otherwise two of them plus T give the forbidden 20-set with only two short pairs. If there are u such sources, the total is at least `2(m−18)−u+binom(u,2)≥2m−37`. This argument does not apply to a graph with independence number at most 17.

In the rest of the proof the only seven-specific conditions used are absence of radii 8 (the [same-pair midpoint yields genuine 230](../2026-12-20-conway-337-common-pair-midpoint/)), 9,12,13 (the actual signed differences would be true 018,024,026), and the fact that disjoint groups with all cross-radii long cannot contain radius-seven pairs at two distinct groups. For the last condition use [at most one physical Fano](https://github.com/mxym/math/commit/a00dc81a96d0fcedc78604fb3ce306c58bd49415): orient two pairs along the same f so their starts b,c have b·f=c·f=−7, giving r(b,c+f)=r(b,c)+7≥26, beyond the universal 25 cap. The no-026 setting supplies the physical square/corner model and [rank-six weights](https://github.com/mxym/math/commit/370028d0a0198c81d44cec4abd8ad7a69cfeb109). No assumption is made about the number of genuine 121s, 022s or about S for the local lemma.

### Parallel batches of genuine sources

Consider t groups, each a single source or a pair, with all radii **between** different groups at least 19. Inside a pair its radius is not required to be short. Write W(T)=Σ(r−19) for a transversal of one source from every group; because it is all long this is exactly the sum of its least native residues. Let ℓ_t be the universal lower native weight supplied by the existing finite anchor comparison. With D=3I−A, choose the field f_T=aD_P+c·1−Σ_(b∈T)b. Its charge, two identical values at P, two identical values at the opposite pair H, and maximum squared length are computed directly from `D_P²=50`, `D_P·1=−22`, `D_P·b=26`, source sum −33, and `||Σb||²=18t²+19t−2W(T)`.

|t|ℓ_t|a,c|max f_T² at W=ℓ_t|min squared norm of y=2 mean f_T|Σ group radii ≤ at W=ℓ_t|
|---:|---:|---|---:|---:|---:|
|14|20|6,−3|97|98|145|
|15|24|6,−4|87|88|130|
|16|28|6,−4|80|120|100|
|17|32|7,−4|51|54|75|

Each of the last bounds decreases by `4(mean W−ℓ_t)`. Indeed y is integral; with charge q and sums p,h on the two P and two H corners the exterior sum is d=−11q−p−h. In the usual four blocks of sizes 4/20/20/51 let z be the sum on the four caps. The other block sums must be x_P−z, x_H−z, d−x_P−x_H+z, where x_P=−4p−4q−2h and x_H=−4h−4q−2p. Minimize the sum of the squares of integer coordinates separately in each block, adding both corner pairs. For sum u over k positions the sharp universal lower bound is `k j²+(u−kj)(2j+1)` for j=floor(u/k), valid also at negative u. The integer search on z is exhaustive since by Cauchy and Jensen, z²≤4y²≤16 max f_T². Finally independent fair choices in the groups give `mean f_T²=y²/4+(1/2)Σr`. This is the actual physical, not formal mod-seven, center constraint. At t=17 it reads `4 mean W+Σr ≤203`.

*For fifteen or sixteen groups.* At W≤ℓ_t+1 the six-anchor comparison leaves only the completely same-oriented line multiplicities (2,2,2,3,3,3) or (2,2,3,3,3,3), respectively, with W=ℓ_t and no off-axis points. k≤5 and opposite copies are strictly too expensive. Suppose thirteen of fifteen, or ten of sixteen, groups contain pairs (freeze arbitrary others if more). Each radius is at least ten apart from at most one seven. One radius ≥19 would exceed 130 or 100 already. Moreover some radius is not fourteen. Along this particular toggle adjacent transversal vertices cannot both have W=ℓ_t. All groups in a minimizing frame have multiplicity at least two, so the common t−1 points fix its six oriented directions. Replacement by a different line would have r≡19, with neither 5 nor 12 nor 19 allowed here. On its own line the orientation is unchanged and hence only 14 is available: 7 would have native square-14 difference, impossible in rank 38 [by the native inventory theorem](https://github.com/mxym/math/commit/bbf62ce31e254c7a861359fcfc2df1e815011962). Therefore at most half of transversals minimize and all others cost ≥ℓ_t+2. This loses four from the physical sum cap, incompatible with the minimum 127 or 97. Thus there can be at most twelve paired groups out of 15, or nine out of 16.

### The 17-group six-switch lemma

**Seventeen such groups cannot have six paired groups.** If there are at least six, freeze all others. Their minimum radius sum is 57, so a minimum-W transversal costs at most floor((203−57)/4)=36. The [previous full-fiber checker's](https://github.com/mxym/math/commit/79468a4966ca87cfecf3e948651146fcd6587dda) k=5 partition gives zero possible inventory boxes at 36, while k≤4 is already too expensive. The six-frame then gives only fully oriented multiplicities (1,3,3,3,3,4), (2,2,2,3,4,4), (2,2,3,3,3,4), (2,3,3,3,3,3), or the last one with its two-group split one each way. This is checked before enumerating replacements.

Assign the six original endpoints to these groups, using simultaneous permutations of indistinguishable lines, same-sign sources, and reversal of the split 1+1 line. Enumerate all possible alternate native directions by their six least digits t_i=−v·e_i, satisfying Σ t_i²≡4 mod 7. The pair weight for two digit vectors is `4Σ t_i u_i mod 7`. The minimum transversal may switch at a site only if the resulting W increases by an integer between zero and 47−W, since every 17-long set obeys the actual four-block upper L(17)=47. Use the least allowed physical radius in 7,10,11,14,…,25 congruent to 19 plus the actual native weight. Delete 7 if the two endpoints have identical native residue. Each further copy of 7 in this minimum-radius ledger must pay at least seven more, because at most one true 7 switch is permitted; replacing an actual by a cheaper permitted radius in the bound never rules out a real group.

Now `4 mean W+Σr` has four times the sum of the singleton–singleton weights, two times each singleton–paired-end weight, once each of the four weights between two paired groups, and once each internal radius. The exhaustive `cube.py` solver discards a choice only if accumulated charges plus minima for still-unassigned single and pair terms exceed 203. Sorting per-choice domains has no mathematical effect. There are 176 original switch multiplicity patterns, 118 after the first rigorous lower charge, and 11,177 integer search nodes. None fits. This excludes the geometric shape, not all 17-point long sets.

### From groups to a whole-fiber integer bound

Let the short graph have c connected components and independence number α. The case α=18 was priced above; α≤17 implies c≤17. For 0≤m≤32 the DP enumerates component sizes n≥1 and their independence numbers u. Use u=1 for a singleton and 1≤u≤n−1 otherwise. A u=1 component is a clique and costs binom(n,2). Every other component costs at least the maximum of:

1. n−1 by connectivity;
2. T_u(n)+1: equality in the unweighted Turán lower bound would be a disconnected union of u≥2 balanced cliques;
3. n−1+ceil(n/2)−u: a spanning tree has an independent bipartition side of size ≥ceil(n/2); each additional edge can destroy at most one member of this independent set.

The state records m, α=Σu, k=number of nonsingleton clique components, and j=number of nonclique components. It retains the least lower price. Components are never glued: between different components every source pair is long. Test the batch constraints twice. Taking a diametral pair in each nonsingleton component and one source from singletons gives `t=c`, `k+j` paired groups, `j` with diameter ≥19. Alternatively choose a full maximum independent set in each nonclique component, splitting that set into singletons, and pair only the k nonsingleton clique components: `t=α`, `k` paired groups, zero obligatory long diameters. In a test with z paired groups of which u0 are obliged long, their radii total ≥10z+9u0−3. The 14/15/16 caps and the 17/16/15 group exclusions just proved are then exact necessary restrictions. The 20-edge cutoff is sufficient: 20 edges already meet the desired bound at all m≤32. No graph or component type is presumed uniquely reconstructed by the states.

The lower list for m=18..32 is `0,1,3,4,5,7,8,9,11,12,14,15,17,18,20`. For larger m average over its 32-subfamilies to get `N_m≥20m(m−1)/(32·31)`, which implies `3N_m≥4m−73` by the quadratic of negative discriminant. Sum on the positive pairs and substitute [B≥96443, or ≥97054 at S=1](https://github.com/mxym/math/commit/81d67953f1e7d8b261581640c1217725acfe1b29).

### The mixed price without seven-marker assumptions

Apply the proof to any actual fiber in rank 38 without genuine 026 after deleting one endpoint from each exceptional unordered pair of radii 7,8,9,12. If there are e such pairs, deleting k≤e vertices destroys at least e short edges. The remaining actual induced family is free of all four radii and of 13 (absence of genuine 026); it satisfies the distance assumptions of every preceding step, including the at-most-one-seven condition vacuously. Its edges number at most N_m−e. Thus `3(N_m−e)≥4(m−k)−73≥4(m−e)−73`. On the whole fourth entry 9 is absent. On its no-genuine-121 subface, B≥89,493 gives 3N+e≥54,438, using e=e7+e8+e12 conservatively. These are actual exchanges, not counts of axes (radius eight forces a genuine 230 and twelve a genuine 024).

Reproduce in Python standard library:

    python -I cube.py /path/to/short-circle/verify.py /path/to/full-fiber-price/verify.py
    python -I components.py /path/to/short-circle/verify.py /path/to/full-fiber-price/verify.py
