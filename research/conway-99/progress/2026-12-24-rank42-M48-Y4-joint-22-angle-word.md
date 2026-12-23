# Native 22 contact between the two Y4 quartets

Zhang, Yongxian

Scope is the selected no-Fano M48/Y4 phase only, not all rank 42. The four actual `h` fields have charge 3 and norm 35, one in each of `u,-u,v,-v`; `g` fields have charge 4 and norm 44. The phase residue table and its `h.py` illegal set are in [the two quartets at b954ce8](https://github.com/mxym/math/tree/b954ce8/research/conway-99/progress/2026-12-23-rank42-M48-total4-two-quartets). This face excludes neutral 24; nonzero neutral costs <14 are also forbidden. The cost-35 opposite residue contains exactly one actual `h′`, not a phase-average count.

On the selected no-Fano M48/Y4 phase, use the actual h- and g-quartets from [two quartets](https://github.com/mxym/math/commit/b954ce8). Write G=g0+g1=g2+g3 and H=h0+h1=h2+h3; each has native residue. Take any one h of the four. Its two contacts with the opposite g marks give S=h·G=13+7k; this also follows directly from the phase residue contact table. Let c=-1_C be any native Hoffman. The four g contacts are 9 or 16, with 2L highs because the two opposite pair sums agree. Put e=1 when h·c=12, else 0 (the low score is 5). Let d be the pure opposite g angle, 6 or 13, and write δ=(13−d)/7.

Put f=−1−G and w=f+c. We have f of charge one, ||f||²=11+2d=37−14δ, f·c=4−7L, ||w||²=67−14(L+δ), and w·h=38+7e−S. Thus
[
 |w-h|²=52+14(k-L-δ-e),qquad
 |w+h+1|²=119-14(L+δ-e+k).
]
The first is neutral. Nonzero neutral costs at most 10 and cost 24 are absent on the chosen face, so L+δ+e≤k+1. The folded second has charge −3, hence L+δ−e+k≤6. At equality, −(w+h+1) has cost35 and the residue of the unique opposite h', so it equals that actual h'. The same label c therefore equals the uniquely specified C*=G−H, irrespective of the chosen h. All other physical labels satisfy L+δ−e+k≤5. An arbitrary H-derived charge-two norm22 vector is an actual native coclique; it cannot be treated as an independent numerical score.

If C*=G−H has norm22, then with r=h0·h1∈{1,8}, Q=H·G we have Q=68+d+r. Because c=C* must have native h contacts ≥5, H·C*=Q−(70+2r)≥10, giving d−r≥12. Therefore only d=13,r=1 is possible. At these values Q=82 gives H·C*=10, so both members of each antipodal h pair (indeed all four h marks) have contact5. Likewise G·C*=2·(44+d)−Q=32 forces every g contact16. In this case row and column sums against the opposite pairs of the other quartet all equal 41. Conversely d=13,r=1,Q=82 forces the norm22 and hence the actual host, not merely a candidate contact profile.

For example if d=13 and S=13, the first inequality implies L≤1, so no four-high host can exist. This is an implication for any actual cross table, not a solution of the remaining Y4 inventory.