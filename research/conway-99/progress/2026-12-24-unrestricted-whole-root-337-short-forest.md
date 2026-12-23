# Across every four-axis choice: a rooted short-337 forest and its direction tariff

Zhang, Yongxian

Let p be a fixed root. Take all actual 337s b with an eligible independent four-zero-neighbor set Q at p. Here every such b is counted once at p, not separately over different choices of its uniquely determined Q. Multiple choices of the *other* positive root are allowed across the family. Connect every pair with r=37−b·c≤18, allowing any of the 35 axis bases at p. In this note do not also charge an independently selected narrower forest of 6e6352fb6b3dae8399bdbeb30ff1ae1d0fd0f0da.

Set w=(3d_p−2·1)/7. This has charge three, value 1 at p and squared norm 15. The centered fields y=b−w are neutral, vanish at p, are orthogonal to w, and ||y||²=22. They lie in at most 43 dimensions: a single nontrivial evaluation inside the real 44-dimensional −4 adjacency space vanishes. A pair has x=y·z=22−r integral. An independent set of the short graph has x≤3; also x≥−10. Indeed the two negative ten-subsets in N(p) overlap at least six times, p adds +1, and the one far positive per field gives at worst two units of negative dot product, so b·c≥5.

Here is a rational Delsarte certificate valid for this interval of integers. On the radius-squared 22 sphere in R^43, with x the ordinary (not normalized) inner product, the harmonic Gram kernels with leading coefficient one are

    H0=1, H1=x, H2=x²−22²/43, H3=x³−3·22² x/45,
    H4=x⁴−6·22² x²/47+3·22⁴/(45·47).

Their positive semidefiniteness follows by the spherical harmonic addition formula, equivalently by projecting the symmetric tensor powers onto their traceless pieces and taking the resulting positive scalar multiple of the Gram kernel. One can embed the y into 43 dimensions even if their span is smaller. Direct expansion gives

    f(x)=(x+10)(x+4)(x+3)(x−3)
        =H4+14H3+(4361/47)H2+(4886/15)H1+(227116/645)H0.

All coefficients are nonnegative, f is nonpositive at every integer in [−10,3] (including the consecutive roots −4,−3), and f(22)=395200. For m independent fields, sum over all ordered pairs including diagonals: (227116/645)m²≤395200m. Thus α≤1122 (exact ratio 254904000/227116 between 1122 and 1123). If s slots are occupied at p, their individual packing cap four gives also α≤4s and therefore α−s≤841 for integer s.

Summing real Kruskal spanning forests over 99 roots, there are at least 2B−d−99·1122 edges, or at least 2B−d−O−99·841, where d is the number of unusable ends and O the occupied slot count. At B=100000 with no bad ends the first gives **88,922**; in the pure 337 control with d+O≤55,440 the second gives **61,301**, with no all-ends assumption. Edges here are actual rooted pairs, so the same unrooted pair is represented at most twice.

**Prices per single actual (unoriented δ,p), not per base.** Orient all occurrences consistently, δ=b−c, ||δ||²=2r. For two distinct occurrences t=r(b,b')=r(c,c'). If t<r both corresponding endpoints were already connected (those shorter edges do belong to this larger graph), so a nondecreasing Kruskal forest cannot take both. Therefore the k actual midpoint vectors (b+c)/2−w have equal norm squared 22−r/2 and distinct mutual inner products at most 22−3r/2. Summing their Gram entries gives

    k≤floor(r/(3r/2−22)),  i.e. 30,8,4,3 at r=15,16,17,18.

This permits cross-base edges: on N(p), δ can have h full opposed (+1,−1) axes and l positive, l negative additional singletons on distinct axes, with h+l≤4 and l≤3. It has no other nonzero near coordinates and δ(p)=0. If δ has a double, it is at a secondary far positive of one field and at most one of each sign occurs. The number of physical p passing these sign, matching, and zero tests is a stronger tariff than replacing it by 99−(2r−3k_double), or by an ordinary raw shell count. The Kruskal midpoint prices above apply regardless of whether δ is unit; the whole-root forest need not consist of the narrower all-fixed-R or one-axis-flip edges. No unconditional graph-wide upper inventory meeting this demand is claimed.