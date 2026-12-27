# Seven supported modes and a signed 123: a palette-free low-neighbor exclusion

Zhang, Yongxian.

Let X be a 36-site subset of any SRG(99,14,1,2), supporting at least seven real −4 eigenvectors; let p∈X. Let s be any signed-unit charge-one field of squared norm 23 (A s=−4s−2·1, six positive sites P, seventeen negative sites Q). Assume P is independent and contained in X and that the number of negative sites outside X equals t=|N(p)∖X|. There is no such data with t≤2, nor with t=3 and s_p=−1. No modular rank, palette, ordinary involution, or excluded small shell is required. The conditional E212 single-anchor seven-mode application is t≥3 and, if t=3, s_p∈{0,1}; it is not a closure of that sector. The [previous E212-only comparison](https://github.com/mxym/math/commit/2719bdab8805e6d7369a50ac80a589ea624e69c1) stopped at t≥3 and used a palette-specific norm floor.

Write H=X∖{p}, C=N(p)∖X, U=N(p)∩X, R=H∖U, a=s_p, δ=e(C), ν=e(U)=7−t+δ. Indeed N(p) consists of seven disjoint edges, so 0≤δ≤⌊t/2⌋ and exactly 2ν members of U are mated to U. The induced triangle counts satisfy T_X=T_H+ν.

Write q=(A−3I)1_X−4·1, d_p=(3I−A)e_p and d=7−t. Then Aq=−4q, q_p=d, ||q||²=14(126−e_X) and q·d_p=q·s=7d (for s use Σ_X s=t−11). The actual charge-two integer field g=s+d_p−q satisfies
```
 n=||g||²=14(126−e_X)+50+14a−28d,
 g_p=a+3−d,                    g·s=25+7a−7d.
```
Since Σg=−22, the entire positive mass is at most (n−22)/2 and g_p(g_p+1)≤n−22. These inequalities require only integrality. The seventeen negative sites span one edge because, counting the 36 edges from the independent positives to the negatives, the negative-side count is 34+2e_Q.

Put h=|U∩P|. All positives lie inside X, so h=0 for a=1, while h is 2 or 3 for a=−1 by counting the negative neighbors of p. For a=0 the verifier allows all h=0,…,6. There are b=6−[a=1]−h positive sites in R. At each of them g_x=8−d_H(x); at a positive x∈U, g_x=6−d_H(x). Write T_x for the number of H-triangles at x. The paired neighborhood of x gives d_H(x)≤7+T_x. At a U site mated to C, p is paired in N(x) with that C site, leaving only six pairs usable inside H, so d_H(x)≤6+T_x. Finally, the independent P meets each H triangle at most once. Consequently
```
 Σ_(P∩H)g ≥ b−min(h,2ν)−T_H = L;
 positive mass on P∩H ≥ max(0,b−T_H).
```
As Σ_Q g=Σ_P g−g·s, the positive mass on Q∖{p} is at least max(0,L+[a=1]g_p−g·s−[a=−1]g_p). Add the positive part of g_p, counting it exactly once. Whenever twice this disjoint mass exceeds n−22 there can be no such data.

To cover the full scope, regenerate the outward-rational unmarked seven-mode bound e_X−T_X≥107 and T_X≤15, then the exact [two-sided denominator-32 spectral and walk inequalities](https://github.com/mxym/math/commit/c0fe6fcebbdf39e748ff21b2f5270a08248b6055) for every e=107+T,…,min(126,113+T). All e≥114+T are retained without further tests; 125 is **not** discarded. Compare the mass inequalities above on every surviving (t,a,δ,e,T,h) in the theorem. Every case is strictly contradicted. For example with t=3,a=−1,e=117,T=4 one gets T_H=0, g_p=−2, g·s=−10 and positive mass≤14, whereas h=2 forces ≥18 and h=3 forces ≥15.

Reproduce with `python3 -I -B verify.py /path/to/2026-12-26-all-minus4-six-at-least33`. The standard-library checker uses exact arithmetic, not an LP solver.
