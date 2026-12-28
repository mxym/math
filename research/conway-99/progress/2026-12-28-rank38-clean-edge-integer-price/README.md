# A single local integer price bounds ordinary 016 by 226 (157 if no pure red)

Zhang, Yongxian

In the rank-38 fourth entry, **D ≤ 226** for either surviving support, where D is the unoriented ordinary 016 count. If the pure-red angle-two, zero-opposition, same-shore contact Q0 vanishes, then **D ≤ 157**. Neither statement excludes the fourth entry.

Put w=(0,36,59,74,69,64). On each physical edge e, with r through ordinary axes and n_i of its twelve square labels occupied by i full through axes, we have

    45 r ≤ Σ_i w_i n_i.                                  (1)

Here is a short, finite certificate. Begin with the [18,645 physical edge profiles, and their necessary three-graph wing degree test](https://github.com/mxym/math/commit/66699a58e4fd74cc7f86ba114d221430bdeb2b65). As in the [clean wing-label theorem](https://github.com/mxym/math/commit/70d7c1d8b2c287657b1810cac909173b4fc5b2ea), in both supports all u private labels at either wing are distinct and are not full, so u ≤ n0. Moreover u = n0 = 1 is impossible: the private labels of a given two-square axis at the two respective wings cannot agree, for otherwise it occupies that entire third square. With one empty label they must agree. The [physical blind-duplicate bound](https://github.com/mxym/math/commit/f0fc250be3cc8b68905e53d13e9a0a5a317ac965) requires at least max(0,8r−144,1_{r=18}) repeated same-orientation blind incidences. These repeats can only come from blue two-opposition or red missing-cross types; the two blue opposition classes, red C1, and both positive missing-cross red B1/B2 were all excluded in the clean theorem. Hence r ≤ 17. Of the 18,645 prior profiles, just 29 with these three restrictions would violate (1); every one of the 29 fails the independently established three-graph degree test. The verifier independently reconstructs the complete profiles and checks the 29, without a solver or input data.

At each of 4,158 physical nonedges x,y let s be the number of ordinary same-shore axes using both of its common neighbors, and c the number using exactly one. Each individual side admits at most one single. When s>0, c=0: otherwise the single and a full field agree on a three-station two-star, hence must agree on its entire square by the [clean contact list](https://github.com/mxym/math/commit/70d7c1d8b2c287657b1810cac909173b4fc5b2ea), a contradiction. If s=0, c≤2. When Q0 is absent, also c≤1: if both singles occur they use opposite caps and agree acutely on the same-sign station pair. The [same-shore contact catalogue](https://github.com/mxym/math/commit/f0fc250be3cc8b68905e53d13e9a0a5a317ac965) gives only Q0, a blue same-shore pair or a red double-opposition double-missing-cross pair. The blue classes and double-missing-cross class are already absent. Equivalently this is the two-single-cap identity Σab=Q0 after the [relevant eliminations](https://github.com/mxym/math/commit/d5494747f6b090bd3fb2ce85d5a062084cb84fe5).

For k=89 unconditionally, or k=178 with Q0 absent, every allowed (s,c) satisfies the six-value inequality

    10s + kc + 2w_s ≤ 178.

Across the graph, Σs=40D, Σc=16D and Σ_e r_e=32D by the ordinary nucleus. Each square has four edges and two diagonal nonedges, so Σ_{e,i} w_i n_i(e)=2Σ_{nonedges}w_s, including vacant squares. Adding (1) gives

    (45·32 + 10·40 + 16k) D ≤ 178·4158 = 740124.

The two rational ceilings on D are 61677/272 and 185031/1172 respectively. Taking floors gives the claimed integer bounds. These are common to both choices of 228. No LP optimum, global-coordinate relaxation or heuristic was needed.

Run `python -IB verify.py` with the Python standard library.
