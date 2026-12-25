# The far-edge ledger for all genuine 337s with no true 026, including present 121s

Zhang, Yongxian

Work in the graph-wide field population or in one fixed closed extension with no genuine signed-unit 026. **Actual 121s and nonunit raw 026s are allowed.** This includes both rank-38 no-026 entries, not just their no-121 faces. Let B count the true 337s and F_b the seventeen far negatives at b's positive pair. Across all integral 135 fields let E count edges with both values +1, W induced three-site paths all +1 (reversal identified), Tcap such edges with a −2 triangle cap. Let E0 denote edges in fields having **no negative double**, even if such a field has a positive double. Let X count triples (raw 135 f, positive-single edge xy, its unique negative double p) where p is adjacent to neither endpoint. Then

    Σ_b e(F_b)= 2W−E+Tcap+B+E0+X,
    2W−E+Tcap+E0+X ≤ 7B,
    2W−E+E0+X ≤ 5B.

In particular the inequalities 2W−E+Tcap≤7B and 2W−E≤5B need neither E0 nor X coordinates. In the existing 221-coordinate rank-38 normalization the singly marked counts are E=693·344·a782, W=8316·344·a2656 and Tcap=693·344·a3656, as in the [previous no-121 identity](../2026-12-22-135-reflection-census-337-far-edge-total.md). The price is a necessary constraint, not evidence the relaxed mother polytope is empty.

## Actual plus-single components and the two correction terms

Let D=3I−A; charge-a field f satisfies Af=−2a·1−4f. All assertions about a positive vertex in an edge or path below mean *exactly* +1. Any raw 135 has no negative triple: adding its station column there would yield charge two of norm ≤20. Two negative doubles cannot be adjacent: adding their stations gives charge three of norm 23 instead of at least 33. If nonadjacent, the translation f+D_P on that pair gives a true 337 (norm 37). Its only two positive sites are P; an additional negative double elsewhere could not become unit. Conversely for each true 337 its two positive roots P are nonadjacent, the opposite hats H are both negative by absence of true 026, and f=b−D_P has exactly those two negative doubles. Thus the old m=2 correspondence works verbatim. A positive double in a different raw 135 is not being discarded.

The graph of +1 sites of *any* raw 135 has only path components of orders one through four, even with +2 elsewhere. The [positive-subset proof](../2026-12-22-337-crossed-edge-raw135-bijection/) uses only f|S=+1: for s specified sites with e edges, D_S−f has charge s−1 and norm 2s²+3s+35−14e. A triangle or four-cycle violates the charge norm floor. Five connected sites give strict failure or, for four edges, charge four of norm 44 with a forbidden positive at a leaf. A four-site claw would give a 337 with three positives, impossible.

A physical +1 four-path component in any raw 135 therefore corresponds bijectively, **as a marked component**, to a 337 with an edge between the private zero neighbors Z_p,Z_q of its two positive roots: reflect via b=D_S−f. In the other direction f=D_S−b places +1 on the indicated four-path, and an exterior point of +1 must be a b-negative missing S entirely, so this is a complete component. This does not require that a raw field have at most one four-path. If Γ counts the flagged cross-private edges then the number of four-path components equals Γ. Writing k2 for the two-point component count, path counting gives Γ=2W−E+k2.

Reflect each marked +1 edge xy by f↔D_{xy}−f. This bijective field involution preserves its marked endpoints as +1. Its marked edge is an isolated two-point component in the image exactly if no negative double in f sees precisely one endpoint: an external one-neighbor has value −1−f, its unique cap has value −2−f and there is no negative triple. Thus all m=0 edges count. At m=1 the qualifying cases are the negative-double cap or a miss of both endpoints; the latter contributes X, which is nonnegative. At m=2 use b=f+D_P. Its +1 sites are H plus Z_p plus Z_q, and its edges are exclusively H-to-private or cross-private by the [physical tetrad structure](../2026-12-21-135-grouped-337-positive-edge-budget.md). Each such edge sees a negative double at exactly one end, so none qualifies. Let c(b) count the four square cap vertices that are private zeros of b. Exactly c(b) H-to-private edges have an m=2 negative-double cap. It follows that

    k2=E0+Tcap−Σ_b c(b)+X,
    Σ_b e(F_b)=Σ_b [1+c(b)+e(Z_p,Z_q)]=B+Σ_b c(b)+Γ.

The two equations prove the identity. The [rank-free physical far-edge budget](https://github.com/mxym/math/commit/9815e9e8465759fcb6841e068151d8db38a867cc) gives e(F_b)≤min(8,6+c(b)) for every b. In particular Σ_b e(F_b)≤8B and also ≤6B+Σ c(b)≤6B+Tcap. These give the two separate prices above.

## What an extra miss X physically needs

If p is the negative double missing both endpoints of f's +1 edge xy, then h=f+d_p has charge two and norm 34 with +1 at x,y,p. The field q=D_{xy}−h is neutral of norm 26, +1 at the adjacent x,y and −1 at p. It cannot be true 026. In fact q has **one negative double and no positive double**, and q=s−d_u for a true 121 s at a positive site u isolated among the five s-positives.

Indeed any absolute triple on neutral norm 26 would shift to abs-charge-one norm at most 7. For a positive double at u the field s=d_u−q has charge one and norm 21, hence signed-unit with five positive and sixteen negative sites and s(u)=1. The positive-single sites of q are then exclusively the s-negatives not adjacent to u: at u q=2, at its neighbors q=−1−s, and away from it q=−s. If adjacent x,y were two such negative sites, each would need at least three s-positive neighbors, since the 121 equation at a negative site has positive degree minus negative degree two. Both sets would be drawn from just four positives other than u, giving at least two common neighbors for adjacent x,y, impossible. Hence q cannot have a positive double. Some negative double u must remain. Now s=q+d_u is 121 with s(u)=1, and any positive neighbor of u in s would give a positive double in q. Its other entries and the formula q=s−d_u preclude any second negative double. This explains why the old exclusion of all 121 made X zero, and why in their presence it corrects the full ledger with a plus sign. It does not set X to zero merely because unit 026 is absent.

Run `python3 -B verify.py` for the charged reflection arithmetic, positive-component/path identities, endpoint truth table and per-source upper slopes; the remaining observations are exact graph counts.
