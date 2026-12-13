# A directional overlap bound for unclassified companions of a 19-cut

Author: Zhang, Yongxian.

## Result and scope

Work over F₃. Use either of the two literal Hill charts below, in the indicated order Δ and Γ. Write K for the twenty **reference directions**, and remove one projective direction q to make the actual 19-cut. Put

    Ω = {±k : [k] in K},     |Ω| = 40.

Let H be a cap in PG(5,3) with these nineteen points at infinity and affine labels D in V=F₃⁵. Assume no four-space of H has more than nineteen points, no solid more than nine, and no nineteen-point four-space of H contains a nine-point solid. The whole of H need **not** be free of nine-point solids. For every z in V, the bounds are

| Bank size | Δ: maximum hits | Γ: maximum hits |
|---:|---:|---:|
| 22 | 17 (attained) | 16 (attained) |
| 23 | 16 (attained) | 14 (attained) |
| 24 | ≤12 | ≤12 |

The first two rows are exact maxima over the stated local caps and shifts. The last row is an upper bound, not a claim of sharpness. All hold independently of whether H has a nine-point solid. For a larger bank the last row follows by selecting 24 labels retaining any proposed thirteen hits; the hypotheses are hereditary with the nineteen infinity points retained. Negating D does not change the maximum over all shifts.

A different statement for a **21-label** bank uses the other banks and only one aligned origin. In the configuration specified in Section 3 below it gives at most seventeen hits. This is **not** a statement about arbitrary shifts for size 21.

In a hypothetical 118-cap in PG(6,3), write P for the property that no four-space with at least nineteen points contains a solid with nine or more. Under P all solids have at most nine points: the thirteen four-spaces through a solid of width t have widths summing to 118+12t, which exceeds 13·18 for t≥10. If there is also no twenty-point or larger four-space, every member of a true 19-cut pencil meets the local hypotheses. To use the two charts for this pencil, use the commoncut nineteen-point completion result at mxym/math add49445486c2b428dcb3683525174fd72d747e7 as in 5066cf2628e2afea27e4f4df004278ee8605b3c6. In particular the missing direction is never inserted as a cap point. In the first three residual spectra of c1cca1edf560da89e161c2891263e87070e6de32, the two large members are already normalized to two subsets of the **same** 36-parent, the sum bank has size 24 and the difference bank has size 21, 22 or 23. This note gives necessary conditions, not an exclusion of those spectra or an improved global upper bound.

## 1. Projective fibers, one count for both charts

All vectors use most-significant-coordinate first in base three. The reference 56-cap in six coordinates consists of projectively normalized vectors (first nonzero coordinate 1) of supports

    123 124 245 345 135 146 156 236 256 346

and full-support normalized vectors with an even number of ones. Slice by the normal 000001 (Δ) or 000111 (Γ). On the zero slice omit the first nonzero normal index and normalize to get K. Off it, scale to normal value one and omit this index to get the affine parent A. The scripts check the cap and the sizes 20 and 36. K and A are lexicographically sorted. A subscript on a direction means its zero-based position in K.

Translate D by −z, a shear fixing the points at infinity; call the translated set D again. If 0 is in D, it can have at most one hit on Ω: every actual infinity direction forbids its two signed labels, and both signs of q together with zero would be a triple. Otherwise the affine origin is an exterior point. Projecting from it gives fibers on projective directions; each has at most two cap points, counting both infinity and affine points. Put

    δ_i = 2 − [i≠q] − |D ∩ {k_i,−k_i}|,    d = Σ δ_i,   |D ∩ Ω| = 21−d.

Here and below i≠q identifies q with its index. Every δ_i is 0 or 1 except that q may also have loss 2. For an exterior direction x not in K put w_x=|D∩{x,−x}|. If x lies on the projective line through k_i,k_j then

    (2−δ_i) + (2−δ_j) + w_x ≤ 4.

Indeed the preimage of the whole line is a projective plane through the exterior center. A cap of five points in PG(2,3) would use all four lines at every cap point as secants. Counting from any external point then gives an even total, not five. This proves the bound of four. The inequality uses actual fiber sizes only. In particular the reference secant is legitimate even when one endpoint is q; it is **not** an assertion of a forbidden difference in direction q.

All 101 exterior directions lie on reference secants (verified directly). So

    c_x = min(2, min_{ij on a secant through x} (δ_i+δ_j)),
    |D|−21+d = Σ w_x ≤ Σ c_x.

This is the common test for every row. For each d, all loss patterns are the d-subsets and, for d≥2, one doubled index with d−2 other indices. The counts per chart for d=0 through 8 are

    1, 20, 210, 1520, 8265, 34884, 116280, 310080, 668610.

For d≤3 the capacities sum to at most d in each chart, by cells.py. This excludes those losses for every |D|≥22. For larger d one needs the extra sign tests below.

## 2. Exact physical sign lifting for |D|≥22

For each d the stage first covers all loss patterns by explicit transformations. The Python front ends construct affine maps a↦Ma+t preserving A and with M preserving K projectively. Additivity of M is checked on every basis step from every vector, along with bijectivity. Only its induced permutation on K is used; −M has the same projective permutation. No claim that the group is complete is needed: each omitted pattern is an actual image, and coverage is checked against the count above. The sign search on the representative allows every q, subject only to forcing q at a doubled loss. Applying M to D and the old directions proves this reduction. If d is too small to furnish a hit count of interest the earlier exclusion applies; otherwise only patterns passing the capacity threshold enter the native search.

For each exterior direction with c_x>0 the search branches on none, either sign, and both when c_x=2, to collect exactly |D|−21+d labels. It restores exactly 1+[i=q]−δ_i old labels in each reference direction, branching on both possible signs when necessary. A repeated actual label, an affine triple with sum zero, or a difference in **K minus q** is forbidden. These tests and the given cap at infinity are sufficient for the cap property. Stages sevenopt and eight additionally accumulate unavailable old signs: the difference from a selected exterior label in a true infinity direction blocks an old sign, as does being the negative sum of two selected exterior labels. Prune if a direction needing both signs loses either one or a direction needing one loses both. The same direct cap tests still run at restoration.

At a complete assignment evaluate the infinity section and all 121 nonzero projective affine normals with all three offsets. Reject any width above nineteen. Intersect each width nineteen with every other four-space to test the no-nine condition there; intersect widths eighteen with every other to reject solids above nine. These cover all possible violations: a solid with at least ten in a cap of size at least 41 has four incident four-spaces summing to at least 41+30=71, and some such four-space has width at least eighteen. The independent witness checker tests all pairs without this shortcut.

| Stage | d | sizes Δ / Γ | eligible representative inputs Δ / Γ | native nodes |
|:---|---:|:---|:---|---:|
| sign | 4 | 22–24 / 22–24 | 1 / 2 | combined below |
| sign | 5 | 22–24 / 22–24 | 29 / 27 | 435,425 for d=4,5 |
| six | 6 | 24 / 23–24 | 117 / 105 | 8,023,967 |
| sevenopt | 7 | 24 / 23–24 | 757 / 428 | 14,454,916 |
| eight | 8 | 24 / 24 | 3,956 / 973 | 161,459,396 |

An input is eligible for the smallest requested size of its chart and loss. Larger sizes repeat the capacity check. A RESULT row gives chart, loss, requested size, eligible representatives tried and a Boolean for existence; zero tried with false means no eligible inputs. A true row stops at the first example, so its count is not an exhaustive count. In particular, false rows cover every d from 4 up to but excluding the first realized d, or through d=8 for size 24. ACTUAL rows give chart, d, missing direction index, size and the actual affine labels. Direct verification recovers the real cap in six homogeneous coordinates, all 364 four-spaces, every intersection pair, and the overlaps for all 243 shifts. The four sharp witnesses and one additional local witness are not asserted to extend to 118 points.

## 3. A separate aligned-origin inequality for |D|=21

Assume actual K minus q at infinity and the following **same-coordinate** off-cut banks on the four transverse rays:

    e : A ∖ R,       f : A ∖ S,       e+f : C,      e−f : D,
    |R|=|S|=9,       |C|=24,          |D|=21.

If Q=(0,e−f) belonged to the cap, each diagonal pair of surviving equal labels at e and f would be collinear with Q. The 36 disjoint diagonal pairs cannot all be hit by eighteen deletions. Thus Q is exterior. Use the full projection (v,se+tf)↦(v,s+t) with center Q. The losses δ and capacities c of Section 1 apply on the infinity part. For d≤3 the required total number of exterior-direction labels is now d, so equality must hold everywhere: w_x=c_x. The equality counts before symmetry are 1,0,0,0 for Δ and 1,20,210,1500 for Γ. They give 1+1+1+3+6=12 actual frames. For Γ an affine symmetry a↦Ma+t used above maps both large banks by this formula, C by y↦My−t and D by x↦Mx. This follows from the linear map (v,se+uf)↦(Mv+(s+u)t,se+uf). It preserves Q. Thus the loss reduction is also valid here; the Δ frame needs no symmetry.

A label y on C projects to (−y,1). For each a_i in A the loss from a full two-point fiber is

    λ_i = [a_i∈R]+[a_i∈S]−[−a_i∈C] ≥ 0,     λ=Σ λ_i ≤ 18.

Write Y=C ∖ (−A). Then |Y|=6+λ. Each of the 207 possible y in Y gives a projected exterior affine point on ten reference Hill secants, checked directly as

    y+a_i parallel to k_j,  or  a_i+a_j=y (i≠j).

These secants have disjoint pairs of endpoints since the reference set is a cap. The plane argument in Section 1 forces at least one loss per pair, hence λ+d≥10 and |Y|≥16−d. More precisely, for a partial selection of Y, require a positive λ_i at each mixed endpoint whose δ_j=0. Call this forced set F. Require at least one positive λ endpoint of each affine pair of the second kind, and of every pair with projective difference x for which c_x>0 (since then w_x>0). Greedily choose disjoint pairs outside F. If L is |F| plus the number chosen, then λ≥L. This only needs a matching, not a maximum matching.

The native search low.cpp enumerates subsets of Y in a fixed order. It imposes no affine triple and permits differences along at most one of the twenty directions, a relaxation since that direction would have to be q. At each prefix it requires L≤18 and sufficiently many positions to reach max(16−d,6+L). This last test is sound even if the greedy matching would change at a later prefix: a completion must meet the current lower bound. Reaching the target at any node would immediately report POSSIBLE and exit nonzero, not count as an exclusion. The twelve frames all finish with no such prefix. Consequently d≥4, or at most seventeen hits on Ω at this particular origin. The additional hypotheses here are essential to this argument; no arbitrary translation is invoked at size 21.

## Replay

Use CPython 3.10+ with assertions, Linux x86-64 with POPCNT and GNU C++17. From the extracted directory:

    sha256sum -c SHA256SUMS
    python3 -B -S -u verify.py
    python3 -B -S -u verify.py --full

The short run checks the fixed logs, source hashes, stage coverage and actual positive examples. It does not repeat any negative enumeration. Full mode separately rebuilds and reruns the five stages in sequence, comparing the entire stdout of each against its receipt. Node guards in low, sevenopt and eight abort inconclusively, never as successful exclusions. Every listed original native and wrapper process exited zero. The frame normalizations are regenerated from the literal Hill cap and no external file is needed. Inputs to the conditional global application, as distinct from this local replay, are identified above.
