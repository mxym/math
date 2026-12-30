# Two Fano axes limit the entire original-native Hoffman population to 24

Zhang, Yongxian

In every putative rank-38 Conway graph, **J≥25 implies at most one genuine Fano axis**, with no marker absence assumed. For J≥18 any pair of Fano axes has absolute product four and its two 15-point blind sets meet in exactly five. These statements concern the full population of original-native Hoffman 22-sets J; they do not exclude any whole rank or palette. This extends the [absolute-product-two theorem](../2026-12-30-fano-pair-native-fifteen/README.md), which already proves J≤15 in that case. Write A for the graph adjacency and U for the all-ones matrix.

**All endpoint matrices.** Orient the two axes f,g to positive product j. By the [angle list](../2026-12-24-no-orthogonal-fano/README.md), j is 1,2 or 4. Every pair of endpoints is distinct, and each row and column of their two-by-two cross-intersection matrix must be one of the [six third-set patterns](../2026-12-29-hoffman-fano-pair/README.md). The alternating sum is j. The resulting matrices and physical parameters, up to reversing both orientations and transposing, are listed below. Here u is the intersection size of the two blind sets, b is the number of sites in one blind set that are bright for the other, m is the total number of roots of one Fano in the opposite blind set, and cmax bounds the number of cubic components.

| j | endpoint matrix | u | b | m | cmax | rank bound for the label differences | J bound |
|--:|---|--:|--:|--:|--:|--:|--:|
| 1 | (3,6;6,10) | 3 | 9 | 3 | 1 | 15 | 17 |
| 2 | (5,4;4,5) | 2 | 11 | 2 | 1 | 14 | 15 |
| 4 | (2,0;0,2) | 0 | 15 | 0 | 3 | 14 | 17 |
| 4 | (9,7;7,9) | 5 | 8 | 2 | 2 | 18 | 24 |

For each row i and column j' let r_i,s_j' be its number of opposite blind sites, equal to (3 times its two-entry sum minus 6)/7. The corresponding intersection of the individual seven-shores has size X_ij'−r_i−s_j'+u. The two opposite-sign shore intersections are empty: for angle one this is the [all-rank one-common-support theorem](../2026-12-21-fano-angle-one-026-price/README.md); for products two and four the difference is respectively norm 24 or 20 and is necessarily unit by translation at a double. This determines u and then m=r₁+r₂−2u and b=15−u−m. In particular, no endpoint is native (some intersection in the other pair is not 1 modulo seven), and every native C avoids the blind union B and selects exactly one on each of the four signed shores.

**General cubic reduction.** The mutually bright parts of the two blind sets induce a cubic bipartite graph D on 2b sites, anticomplete to the other |B|−2b sites (which are isolated inside B). Set h=(A−3I)χ_D. It is zero on D, elsewhere a nonnegative integer ≤6. The graph equation gives
```
    Σh=22b,      h·h=8b²,      χ_C·h=8b.
```
Thus v_C=χ_C−h/b has zero sum, lies in the real −4 space, vanishes on B and is orthogonal to f,g. The Gram of the J such rows is 7(2I−A_single), where adjacency means that two native sets meet in one station. Each connected cubic component has k sites per side and k≥4: for k=3 its graph would be K₃,₃, contrary to codegree two. In a proper component the zero-sum vector bχ_component−kχ_D has Rayleigh quotient three, hence is an eigenvector of the full graph. Every exterior height satisfies b | k h. With Σh>0 and h≤6, b=9 cannot split into 4+5 and b=11 cannot split either. For b=15 or 8, k≥4 gives the listed cmax directly.

For c actual components, the kernel of 3I−A_B is spanned by their indicators. Its dimension drops by one after the positive all-ones summand is added in 63P_B=9(3I−A_B)+U, where P is projection onto the real −4 space. Consequently the subspace L of real −4 fields vanishing on B has dimension 43−|B|+c. On B each of f,g is supported on m isolated sites, disjoint between fields. Their removed Gram on passage to L is (63/27) times their restricted ordinary Gram: to solve (63P_B)y=x for x supported on isolates, take y=x/27 there and y constant on the cubic components with total sum zero over B. Different solutions give the same removed Gram (their differences are in the kernel). Hence the remaining Gram has diagonal 14−7m/3 and off-diagonal j. In every row it is positive definite. This leaves at most 41−|B|+c dimensions for the v_C, giving the displayed rank bounds R.

**Integral size of a singular component of the singleton graph.** As in the [two-angle proof](../2026-12-30-fano-pair-native-fifteen/README.md), such a component has positive primitive integer weights a with b | (Σa)h(x) at every station. All other components have nonsingular Gram. A critical cycle has primitive sum equal to its length, and the only primitive sums for critical trees through seven sites are 6,8,10,12 (and no critical trees before five), checked exhaustively in the cited package.

* In the angle-one row, three sites on the second seven-shore of f are blind for g. Every site of f's opposite seven-shore is bright for g: that shore meets neither the blind set nor either root shore of g, by the displayed matrix. For such a site let t count its neighbors among the three. Summing over the seven sites gives Σt=12 and Σ binom(t,2)=6, by the four-regular Fano incidence and two common opposite neighbors. The two possible histograms each have t=2 at some site. There h=3−t=1: among its three g-blind neighbors exactly t are on the omitted f-shore, none are in the common blind set, and it sees no f-blind station. Hence 9 divides Σa. No critical component on ≤7 sites has such a primitive sum. Its size is at least eight.
* For angle two, every critical component needs at least eleven sites by the cited theorem.
* In the first angle-four row the disjoint blind sets have no roots of one axis in the other's blind set. Each f-root not also a g-root is therefore bright for g, has h=3, and 5 divides Σa. No cycle or tree of size at most four meets this condition.
* In the second angle-four row some positive height is at most two, as Σh²/Σh=32/11<3. Thus 4 divides Σa. The only critical graph on at most three sites is the triangle with primitive sum three, so each critical component needs at least four sites.

Writing s=8,11,5,4 respectively, there is one independent kernel vector per critical component and no others. Therefore J−⌊J/s⌋≤R, giving the four bounds in the table. In particular when J≥25 none of the two-axis possibilities survives. Missing marker hypotheses were not used.

**Replay:** `python3 -IB verify.py`. The verifier reconstructs the four ordered-matrix orbits, all blind/root counts, possible partitions into components, the projected Gram inequalities, both seven-site height histograms, and the four J cutoffs. The tree primitive-sum proof can independently be rerun with the checker linked above.
