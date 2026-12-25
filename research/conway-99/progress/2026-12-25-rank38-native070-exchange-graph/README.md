# The native 070 exchange graph for true same-bin signed-35 pairs

Zhang, Yongxian

Assume rank 38 and use the neutral lattice and reduced mod-7 residue from the [physical parity ledger](https://github.com/mxym/math/commit/a4608c5d8dc2fd8e4d8e76914bfc75825bcff5aa). All axes and inventories here are actual, projective, and neutral. E_r denotes the number of all true 026 projective pairs of half-distance r=26−|x·y|; S denotes only the true, same-bin, signed-35 count (contributing to projective half-distance 17). Do not interpret bounds on S as upper bounds for all radius-17 edges or for the whole-graph slot redundancy.

For each native 070 axis a let d(a) be the number of cost-34 ordinary axes c producing true pairs (a±c)/2. They have the same physical parity and a·c=0. Then S=Σd(a), and the number n₊ of contributing native axes is at most N=D70−A7(28,28). The [unrestricted parity theorem](https://github.com/mxym/math/commit/fa0b8bdb1649df5594c9e1550d6df6d9cef7cb3e) gives d(a)≤3, with either |c_i·c_j|=6 throughout its pairs (call that F), or 2 throughout (call that C). Let M_F,M_C be the sums of binom(d(a),2) of the corresponding colors. Let Q count a with d(a)=3. Exact double counting gives

    S=n₊+M_F+M_C−Q.

## From a paid pair to its two observable 026 edges

For each pair of c directions at a, orient c,d to have negative mutual product, uniquely up to simultaneous reversal. Then h=(c+d)/2, f=(c−d)/2 have squares (14,20) for F, (16,18) for C. They are unit fields by the short station bound. The two 026 edges have mid-sums w=a+h and w'=−a+h, each with half-difference expressed by endpoints (w±f)/2 and (w'±f)/2, respectively. They have radius 10 for F or 9 for C. Both edges are actual since their endpoints are just the four true 026s already produced. They have the same unoriented difference f; each edge fixes its sum w up to sign (the two 026 endpoints have positive product after orientation). The edges are different since a,h are nonzero and orthogonal. Each has the residue of h after this choice of orientation. For F this residue is nonzero because zero-residue native minimum is 28, even though its norm class is zero.

Fix one sign for the physical f and one sign for its mid-sum's antipodal residue. Group edges of the corresponding radius by (f, ±res(w)). This uniquely fixes an actual w for each vertex, independently of f's orientation. Two vertices are joined for a paid pair. Conversely a joined pair recovers the unordered lines a=(w−w')/2, h=(w+w')/2 and both c=h+f, d=h−f. Thus this is a simple graph without multiplicities, with one link per paid pair; each physical edge represents one vertex, not two vertices for its two orientations. In the C case the link has w·w'=−54, w²=w'²=86. In the F case each neighbor is determined by a Fano h≡w (mod native). Distinct actual Fanos have absolute products only 1,2,4, whereas two such h must have product ≡h²=0 mod7. The F degree is at most one. Hence

    2 M_F ≤ E10;     6 #{a of F color with d=3} ≤ E10.
    If there is no true 018, S ≤ N + floor(E10/2) − Q.

## Maximum degree and exact terminal cost in the C graph

At (x,y) orient x·y=17, x+y=w, x−y=f. Each neighboring h=(w+w')/2 is a distinct true 016 with h·w=16, h·f=0, h·x=h·y=8. Distinct h_i lie in one residue and h_i·h_j is 2 or −5: their native difference has square ≥28 divisible by 14 and their absolute angle ≤8. If m such h exist and j pairs have product −5, the sum H has H²=2m²+14m−14j and H·w=16m. Cauchy gives 84m²≤1204(m−j). Thus m≤14. At m=14, j=0 and H−3w+x has square 10, impossible. At m=13, j≤1 and j=1 would give H−2w−x of square 8. Hence m=13 forces j=0. The fields x+2w−H and y+2w−H both have square 22 (and are signed-unit by the station bound), mutual product 13, and are perpendicular to all thirteen 016s. They are distinct and not opposite; their difference is f. In particular degree≤13 in general, and degree≤12 unless that very f is the difference of a true 022 angle-13 pair. No uniqueness of that 022 pair across different vertices is assumed.

## No triangles or four-cycles; the size charged is physical

A C triangle would give square 3·86−6·54<0. Suppose v₁,v₂ (here v are oriented mid-sums w) have a common neighbor u. Put h_i=(v_i+u)/2. Their difference is (v₁−v₂)/2, and h₁,h₂ are different, nonopposite 016 fields. By [unique decomposition of every nonzero signed sum of two 016s](https://github.com/mxym/math/commit/73b58e5ef7e10895b0492b20d59533f30718226e), a second common neighbor u' would have its two 016s equal to −h₂,−h₁ in that order, so u'=−v₁−v₂−u. But v₁·v₂=22+4h₁·h₂ is 30 or 2, giving (u')²=42+2v₁·v₂=102 or 46 instead of 86. Thus there is at most one common neighbor for each pair. This is an aggregate constraint independent of any missing shell.

Let n=n(f,v) be the **actual number of r9 vertices** for the physical f and the chosen orientation of the mid-sum residue v. Each vertex contains one true 026 from each antipodal bin (v±res(f))/2. These two bins are distinct because res(f),v have nonzero squares 4,2 and are orthogonal, hence independent over F7. Moreover an actual 026 axis used with a fixed f can be only in one such vertex: orient x·f=9 and then its partner is x−f. Therefore n is at most the **smaller** of the two actual bin populations, not their product, and Σn=E9. The same physical stock must not be allocated independently to other f. Where exact n is unavailable this supplies a valid, possibly weak, upper bound.

For a bucket of n>0 with e links and degrees d_i, triangle- and square-freeness imply Σd_i²≤n(n−1): oriented distance-one paths and nonbacktracking length-two paths are disjoint and have distinct ordered endpoints. For t=2e/n, k=floor(t), s=2e−nk, use the exact integer inequality (n−s)k²+s(k+1)²≤n(n−1). Thus e≤floor(n sqrt(n−1)/2), further restricted by this integer inequality and degree≤13 or ≤12 as above. Denote the best of these three bounds by F(n,f), setting F(0,f)=0. In the full rank-38 domain:

    S ≤ N + floor(E10/2) + Σ_(f,v) F(n(f,v),f) − Q.

This aggregates exchange links, not vertices. It complements the independent depth-three 018 packet prices. None of these bounds alone establishes the required global upper bound R−B≤2985 or empties any large rank-38 branch.

Reproduction: python3 -I verify.py (standard library); the program checks the integer inverse bounds, short-vector costs, signs and exchange graph calculations. The proofs of the geometric angle and signed uniqueness theorems are in the cited work.
