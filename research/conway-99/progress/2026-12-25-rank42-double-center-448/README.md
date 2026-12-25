# Two 448 fields identify the four positive labels at the common center

Zhang, Yongxian

Use the setting and six surviving geometries of the [double-center 238 theorem](https://github.com/mxym/math/commit/da35e1a32e5b0b8e06697900c46e8a29bcf2d36d). In particular the two e=2 true 022 axes q,w of inner product nine share a blank center x, three positives A and six negatives B. Their other negative five-sets Y,V each consist of two edges and a lone vertex; denote these isolated vertices by y and v. The positive-exclusive sets are X,U. The true 238 fields H,H′ have value −2 at x and additionally at v and y, respectively; H_y=H′_v=−1. The 63 exterior sites O exclude x and both supports.

## Independent doubled stations

For any true charge-two square-38 field g taking −2 at nonadjacent p,r, put F=g+d_p+d_r. This is a genuine charge-four square-48 field: (d_p+d_r)²=50 and g·(d_p+d_r)=−20. Both p,r take value +1 in F. Its coordinate sum is −44, so Σ F_i(F_i+1)=4 is already exhausted by these two sites. All other values are zero or −1. Therefore g has no other negative double. Here all 238s are at most +1: a +2 gives absent 125 on station subtraction and larger positives fall below the charge-one floor. Its total of six positives follows from Σg_i(g_i+1)=16.

At each double the neighbor sum is four, and the other double is nonadjacent. Thus each has at least four positive neighbors. There are only six positives in total and there are only two common neighbors of p,r in the graph. Equality is forced everywhere: **each double has four positive and zero negative neighbors, both common neighbors are positive, and every positive neighbors at least one of the doubles**. The four exclusive positive incidences split 2+2. Besides being a counting argument, F makes the exact restriction g_u−[u∼p]−[u∼r]∈{−1,0} explicit at every other site.

## Consequences for the geometric interface

Apply this at (p,r)=(x,v) for H and at (x,y) for H′. These pairs are nonedges because x is blank for both original axes. Thus N(x) contains exactly four positives and ten zeros of H and H′ **in all six geometries**, including the exceptional geometry where the previous argument allowed one negative neighbor. Both fields agree throughout O. The two labels of the remote vertex v (its neighbors in N(x)) belong to these four common positives, and the same holds for y. Since H_y=−1, y cannot neighbor v; in the actual perfect matching between Y and V, each isolated fifth vertex is matched to an endpoint on the other shore, not to the other isolated vertex.

Every q-positive matching endpoint in X is positive in H′. It cannot touch x, so **all these endpoints adjoin y**. If X contains an entire positive q-edge, its unique triangle cap is y. Moreover any optional X–v landing is positive in H′, so it also adjoins y; the optional landing is not itself a q-matching endpoint. The symmetric conclusions hold for every w-positive matching endpoint in U and any optional U–y landing, with v in place of y.

On A the number C_A from the previous theorem now counts *only* positives, not negative doubles; a positive there has to neighbor both y and v. Every exterior positive off N(x), if present, likewise neighbors both. If l is the number of common labels of y,v, P_far the number of exterior positives off N(x), and c the number of A-sites adjacent to both isolated points (possibly a zero rather than a positive), their two available common-neighbor slots give

    l + ε_Y + ε_V + c + P_far ≤ 2.

The summands are disjoint: near vertices, the two possible optional landings in U,X, common A-sites, and far exterior positives. The center is not adjacent to either. For the remaining ε_Y=ε_V=1 geometry, the two common neighbors are exactly the two optional landings. In particular the label pairs of y and v are disjoint and partition the four positive labels at x. This is not a full exclusion of that geometry or of the entire common-center class.

Run `python3 -I -B verify.py` for the shell and counting identities. The graph argument itself uses no enumeration.
