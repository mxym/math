# A third illuminated station raises the quasi-locked-edge deficit to 854

Zhang, Yongxian

Work on the rank-38 fourth-entry no-125 supports, with D≥375 actual unoriented 016s. Let d_v count those through v, s_v=70−d_v. For a graph edge ij let r_ij count 016s using that edge and ℓ_ij=20−r_ij. We use Σ_v s_v=S=6930−16D, Σ_{u∼v} ℓ_uv=4s_v, and 0≤ℓ_uv≤s_v. If a genuine native 123 Y with positive edge pq has one illuminated and one dark member of the involution Y↔d_p+d_q−Y, then **S≥854**, or D≤379. In particular on **N=4, D=383** the pending **E=2** case is impossible. This is not by itself a result for E=0.

Use the [unique illumination theorem](https://github.com/mxym/math/commit/beaeef356f99a4137536b75961f1d0dc33c16527) (commit beaeef356f99a4137536b75961f1d0dc33c16527) and the [arbitrary-edge/quasi-lock argument](https://github.com/mxym/math/commit/473d2150919a215e6980b12914cbe82b7b7351bf). There is one illuminated positive x of the bright field, with d_x=2 and x different from p,q. The positive shore has only the edge pq, so x does **not** neighbor either endpoint. Set r=r_pq. Apart from the two 016s at x, every 016 through an endpoint contains both endpoints; each of the two exceptions contains exactly one. Thus d_p+d_q=2r+2 and each d is at most r+2. Label them so that d_p≤r+1. In particular

    s_p+s_x≥137−r,    s_q−ℓ_pq≥(68−r)−(20−r)=48.

**General two-star bound.** Use the nonadjacent roots p,x, their two common neighbors (corners), the 24 private wings (12 per root), and the remaining 71 outside sites. For wing u let g_u be the edge deficit on its spoke to the root. Let G=Σ_wing g_u, W=Σ_wing s_u, O=Σ_outside s_v. For these heterogeneous roots the original two-star argument gives the identical inequality

    8O ≥ 4W + 3G − 788.

For completeness, a private wing u has inside-neighborhood tips consisting of its root, the mate of the root, and at most two tips from the opposite private wing. There are 3g_u missing triples through its root: these cannot contain the mate and contribute at most 20 incidences in the other two tips (each eligible root-and-tip pair has at most ten common triples). Among the remaining 4s_u−3g_u missing triples, at most one uses every one of the at most three remaining inside tips, so they contribute at most 2(4s_u−3g_u)+1 inside incidences. Subtracting from 12s_u shows that three times the total deficit from u to outside sites is at least 4s_u+3g_u−21. Each outside site sees at most four wings, and at most four of its 4s_v missing triples use three of these tips. Its wing incidences are at most 8s_v+4. Sum both bounds on the same physical edges: 21·24+4·71=788. No symmetry or orbit averaging of actual assignments was assumed.

**The exceptional private wing.** The four corner edges at the roots each have deficit at most 20, so G≥4(s_p+s_x)−80≥468−4r. Every wing deficit is at least its own spoke deficit. But q is a **private wing of p** (q∼p, q not adjacent to x), and s_q exceeds its own spoke deficit by at least 48. Hence W≥G+48≥516−4r, rather than just W≥G. Both corners neighbor the degree-two station x, so each has deficit at least ℓ_xc≥18. Substitution gives

    O ≥ [4(516−4r)+3(468−4r)−788]/8 = 335−(7/2)r;
    S ≥ (137−r)+36+(516−4r)+(335−(7/2)r)
      = 1024−(17/2)r ≥ 854

because r≤20. Thus a dark–bright quasi-lock is impossible already at D≥380. At D=383 (S=802), a dark–dark locked pair is also impossible by the previously proved S≥820, and a bright–bright pair is impossible by unique illumination. All true native 123s there therefore have independent positive shores. The same conclusion holds universally on these supports whenever D≥382; no assertion that D=382,383 themselves are generally excluded without further information on N.

Independent mathematical review checked the published illumination/reflection hypotheses, the heterogeneous two-star wing count, the disjoint partition and the exact lower bound (S\ge854). In particular, on the stated two supports, D≥382 forces E=0 for every native inventory N.
