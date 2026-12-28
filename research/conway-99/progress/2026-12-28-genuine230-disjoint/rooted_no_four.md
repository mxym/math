# A rooted genuine 230 has no common neighbour of all four positive sites

Zhang, Yongxian

This holds in every rank, independently of the presence of 228. A root means a genuine physical positive pair as in the [root theorem](../2026-12-26-230-roots-global/): for its nonadjacent positive sites a,b there are signed true 016s f,g with f(a)=f(b)=g(a)=g(b)=1 and w=D_ab−f−g. Put P={a,b,c,d}, the four positives of w; no assumption that P is independent is needed.

If a site x sees all four positives, it is not itself positive because the graph is loopless. There are then precisely two cases. When w(x)=0, the equation at x gives f(x)+g(x)=−2. Both 016s are negative at x. Their negative shores are independent, so neither can be negative at c. But f(c)+g(c)=D_ab(c)−1≤−1. This is impossible.

When w(x)=−1, the same equation gives f(x)+g(x)=−1. Swap the names so f(x)=−1, g(x)=0. As c,d are adjacent to x, f cannot be negative at either. The equations f(t)+g(t)=D_ab(t)−1≤−1 for t=c,d force f(t)=0, g(t)=−1 and D_ab(t)=0. Thus neither c nor d is adjacent to either a or b. A true 016 has eight sites on each shore, with each site seeing exactly four on its other shore: the shores are independent and the eigen-equation supplies degree four. In the negative shore of g the four-neighbour sets of both a and b therefore lie in just six sites after omitting c,d. Their overlap is at least two. But x is outside g and is yet another common neighbour of a,b. This contradicts their graph codegree two. This proves the claim even for a single root.

**Joint stock, including unrooted fields.** Let I4 and Z4 count actual ordered (w,x) with a common neighbour as above, negative or zero respectively. Any one w supports at most one such x because two of them would have four common neighbours. Let V count all w, r all marked physical roots, and T literal disjoint double-root w on the two fourth supports: S=0 there and root multiplicity is at most two. By the [root-interface count](https://github.com/mxym/math/commit/bc20112c92bfb5fb76c617634719a64a01430dc5), r=b20+b21+2b22. The number of *distinct* rooted w is r−T. These fields and the common-neighbour fields are disjoint, so
```
I4 + Z4 + b20+b21+2b22 − T ≤ V.
```
By the [negative-star ledger](https://github.com/mxym/math/commit/964a4aa7f71d12caaf447cd05416b6f8904f1cee), I4=x_{3.676}/4. No assertion here excludes an unrooted common-neighbour w or either whole support.

There is also an exact negative-mask profile when the common neighbour is zero. For this one field let j=e(P), i_k be its negative degree histogram and z=Σ_{w(t)=0}binom(|N(t)∩P|,2). Then z≥6 from x alone. The physical identity i0+i3+3i4=6−3j−z forces j=0, z=6, i0=i3=i4=0. Since Σi_k=26 and Σk i_k=32+2j, i2=6 and i1=20. Every positive-pair nonedge has x as one common neighbour and a negative site seeing precisely these two positives as the other. Thus the six two-positive negative stations are distinct, one for each pair. For comparison, in the negative case a degree-four centre has four leaf negative neighbours; in its star S=P, each neighbour sees exactly one positive (an adjacent pair has at most one common neighbour), and the four positives found this way are distinct since x and that positive are adjacent. Their four triangles each use the unique cap of xp, so P is independent. This alternative description is not needed for the rooted exclusion.

To reproduce all finite cases and incidence minima: `python3 -IB rooted_no_four.py`.

