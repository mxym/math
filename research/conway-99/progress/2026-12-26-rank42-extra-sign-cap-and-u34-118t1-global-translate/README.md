# The actual extra sign graph removes both exterior-six exceptions

Zhang, Yongxian.

Use the [station frame](https://github.com/mxym/math/commit/bb000d298c7b027eb0dce2bca97149687f79956a) on the selected rank-42 no-Fano determinant-49 N333=412, (M,S)=(0,1) face. Write O for the sites where the native columns are paired by the involution f; S for the complement, q_i=|N(i)∩S|. Suppose an exceptional site p has Δ_p=s, the unique extra charge-one station of square 23. The [true sign graph of s](../2026-12-25-rank42-unique123-high-footprints/) has an independent positive set P of size six, and a negative set Q of size seventeen inducing exactly one edge. This theorem only uses that sign graph and the actual pairing; below we specialize to the final E=C=212, u=34, m=1, seven-mode sector.

**Degree of any site carrying s.** By symmetry s_{f(y)}=−A_{py} for y∈O, so Q∩O=f(N(p)∩O). The ordinary involution preserves the entire induced graph on O. The neighborhood of p consists of seven disjoint edges. If τ_p of these have both ends inside S, then q_p−2τ_p edges are split and precisely 7−q_p+τ_p edges have both ends in O. Therefore
```
7−q_p+τ_p = |E(Q∩O)| ∈ {0,1};
q_p ∈ {6+τ_p, 7+τ_p}.
```
In the first alternative the only negative edge lies wholly in O; both its endpoints have at least three neighbors in P⊂S and hence outer degree at least three. This identity needs neither e(S)=118 nor q=6 nor any dimension restriction. It applies whenever that actual sign graph and ordinary pairing hold, even if more than one column equals s (apply it separately at every such site).

**All of the 118-edge one-triangle outer-six cases.** Now assume |S|=35 as in E=C=212, u=34, m=1, rank(K)=7; e(S)=118 and there is exactly one triangle in S. Let x be any ordinary vertex with q_x=6. It is the unique such vertex by the [outer-tail theorem](https://github.com/mxym/math/commit/e857ca4a8fd09195b099cef4b08621b3a46e94d9). Since f preserves the induced graph on O and hence q, f(x)=x. In particular s_x=−A_{px}.

Apply the [true-translate degree-span theorem](https://github.com/mxym/math/commit/f33a875b2310332981cbd79daf7a9e7b7c9327b4) with v=−(3I−A)1_S−4j. The neutral w=v−d_x has square 28. If w is not signed-unit, the only two alternatives are:
1. q_p=5, q_i=8 and w=d_i−s. Impossible since q_p≥6+τ_p.
2. q_p=8, q_i=5, i not adjacent x and w=s−d_i. Here s_i=1 because ||s−d_i||²=42−14s_i=28. From s=v−d_x+d_i we get s_x=2−3+0=−1. The fixed-point identity now gives A_{px}=1. At p the same identity for s gives s_p=1+A_{xp}−A_{ip}=2−A_{ip}. Since the entries of s are signed-unit, A_{ip}=1 and s_p=1. But s_i=1, contradiction to the genuine independence of P.

Thus w is signed-unit at **all 99 sites**, unconditionally within this sector. For i∈S we have w_i=q_i−7+A_{ix}. Consequently every inner site of degree five neighbors x and no inner site of degree eight neighbors x. This closes the two translate exceptions, not the entire radial face or whole (118,1) graph case.

Run `python3 -I -B verify.py` for the small matching and station-entry arithmetic.