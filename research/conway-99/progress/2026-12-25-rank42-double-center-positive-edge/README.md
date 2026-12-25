# A positive-edge reflection eliminates three of the six common-center geometries

Zhang, Yongxian

This is the selected rank-42, unique-extra-123 endpoint without charge-one norm-25 fields. The [238 theorem](https://github.com/mxym/math/commit/da35e1a32e5b0b8e06697900c46e8a29bcf2d36d) gives the six geometries, and the [448 shift](https://github.com/mxym/math/commit/8a1cf2a5d19e542d66fad6b08ee9d502b16d7576) identifies both doubles and four near positive labels. We show that three of these six geometries cannot occur. This does not exclude all inner-product-nine configurations, the endpoint or the whole rank.

## Reflection on an edge of the positive set

Let g be either of the genuine charge-two norm-38 fields H,H′. For adjacent positive sites i,j put u=g−d_i−d_j, with d_i=3e_i−1_{N(i)}. The station-edge sum has square 23+23+2(2−7)=36; g·d_i=g·d_j=7+2·2=11. Thus u is a genuine charge-zero square-30 field. Every coordinate of u belongs to {−1,0,1}. Indeed, if |u_h|≥2, then adding or subtracting d_h in the norm-decreasing direction gives an absolute-charge-one field of square 53−14|u_h|. At two this is the absent norm 25; at three or more it is below the norm-23 floor.

At any negative double of g the reflected coordinate is −2 plus the number of its neighbors in {i,j}, so it must see at least one endpoint. Any other positive of g cannot see i or j: the reflected coordinate would be at least two. Therefore the entire positive induced graph is a matching, and each internal positive edge must meet the neighborhood of each double. In particular there is **no positive edge entirely outside the neighborhood of either double**. For the four positive labels T in N(x), every internal partner pair in T intersects both remote label pairs of y and v, using H′ and H respectively. This last assertion is about physical station adjacency, not a moment inequality.

## Three complete exclusions

The positive-exclusive eight-sets X and U are disjoint from N(x), as x is a blank center for q and w. Every positive matching endpoint in X has value +1 in H′; every positive matching endpoint in U has value +1 in H. An edge internal to X would thus give an H′-positive edge missed by its double x, and an edge internal to U would give an H-positive edge missed by x. Consequently e_X=e_U=0. In the notation (t_q,t_w,ε_Y,ε_V,d), e_X=2−t_q+d and e_U=2−t_w+d. The following three tuples are therefore entirely excluded:

* (2,2,0,0,1), with (e_X,e_U)=(1,1);
* (2,3,1,0,1), with (e_X,e_U)=(1,0);
* (3,2,0,1,1), with (e_X,e_U)=(0,1).

The three tuples not excluded are **(2,2,0,0,0), (3,3,0,0,1), (3,3,1,1,1)**. Equivalently both axes have t_q=t_w=2+d and the optional cross-edges have ε_Y=ε_V. Three surviving parameter tuples do not assert the existence of three graphs.

Run `python3 -I -B verify.py` for the integer identities and complete six-row filter.
