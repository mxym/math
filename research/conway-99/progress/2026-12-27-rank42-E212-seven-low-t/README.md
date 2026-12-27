# Seven-mode E212 singleton: at least three ordinary neighbors at the anchor

Zhang, Yongxian.

On the selected rank-42 determinant-49 no-Fano N333=412, (M,S)=(0,1), E=C=212 face, take the real sector (u,m,n,r)=(35,1,36,7). Let H be the 35 nonzero-residue sites, p the sole extra 123-column and O the 63 ordinary sites. Then **t=|N(p)∩O|≥3**. This holds for every transfer w, without a signed-board assumption. It does not remove the other true sector r=6, nor does it exclude E212 or the Conway graph.

## Two scalar invariants and a four-moment check

Put X=H∪{p}, C=N(p)∩O, U=N(p)∩H, δ=e(C), and ν=e(U). Neighborhoods in a Conway graph are seven disjoint edges. Since the non-native charge-one field s=Δ_p has its ordinary negative positions precisely on f(C) under the true ordinary automorphism f, and its 17 negative positions Q span exactly one edge, δ≤1. See the [single-anchor transfer reduction](https://github.com/mxym/math/commit/8374cc6f6d180d64cfa20cb9f6e8b2649e549c5d). Counting the seven pairs gives ν=7−t+δ, and T_X=T_H+ν for the triangle counts.

For the native column d_p=3e_p−Ae_p, a=s_p∈{−1,0,1}, and q=(A−3I)1_X−4·1, the identity A²=12I−A+2J gives Aq=−4q, Σq=0, q_p=7−t=d, and ||q||²=14(126−e_X)=Q0. From Σ_X s=t−11, As=−4s−2·1, Σs=−11 we obtain q·s=7d. Likewise q·d_p=7d and s·d_p=7a+2. Consequently the true charge-two integer field g=s+d_p−q satisfies
```
 ||g||² = Q0+50+14a−28d,    g_p = a+3−d,    g·s = 25+7a−7d.
```
This selected palette has no genuine 222,224,226, so ||g||²≥28. Also e_X≤126, and e_X=125 would produce a forbidden nonzero neutral 014.

Independently the true seven-dimensional minus-four subspace is supported on X. The [six-mode spectral checker](https://github.com/mxym/math/commit/c0fe6fcebbdf39e748ff21b2f5270a08248b6055) applies to any specified mode count, here seven. Its necessary centered second/fourth-moment inequality gives e_X−T_X≥107 and T_X≤15. The function admissible uses the exact rational lower bound on the spectral radius of that checker (scaled floor square root) and tests its triangle debit. For T=0,…,15 we apply both upper and lower two-sided Hankel tests on the fixed denominator-32 grids and the length-four walk bound to **every** e=107+T,…,min(126,113+T), omitting 125 only for the known field reason. These are necessary, not sufficient, tests. Larger edges are all kept without further spectral testing; smaller ones already fail the coarse inequality. The lowest achievable e−T in this relaxation is 112. Intersecting T≥ν and the norm floor above leaves no t=0 or t=1 row; at t=2 it leaves exactly e_X=118, a=1 with (δ,T_X)=(0,5),(0,6),(1,6). Each has T_H≤1.

## No t=2: count positive units, not just support

At each of these three residuals ||g||²=36, g_p=−1 and g·s=−3. The six positive positions P of s are independent. They consist of p and five sites x in H outside U: no ordinary value of s is positive, and no positive neighbor of the positive p is possible. At each of these five sites g_x=8−d_H(x). The local neighborhood matching gives d_H(x)≤7+T_H(x), where T_H(x) is the number of triangles in H at x. Since T_H≤1 and P is independent, at most one of these five sites lies on a triangle. Hence all five g_x are nonnegative and their sum is at least 5−T_H≥4. We have Σ_P g≥3, and g·s=Σ_P g−Σ_Q g=−3 forces Σ_Q g≥6. The positive mass of g is therefore ≥4+6=10 on disjoint sites. But Σg=−22, so Σg(g+1)=36−22=14. At every integer v this summand is ≥2max(v,0), yielding positive mass ≤7. This excludes all remaining t=2 rows.

Run `python3 -I -B verify.py /path/to/2026-12-26-all-minus4-six-at-least33`. This reads the public verify.py from the linked upstream, restricts only the loop over e to the stated complete slices, and does exact integer/rational tests. No optimizer or numerical feasibility decision is used. The printed low-window rows are relaxed moment survivors, not actual graphs.
