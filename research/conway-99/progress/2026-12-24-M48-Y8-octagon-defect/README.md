# A pointwise octagon obstruction and a priced bound for the opposite high angle

Zhang, Yongxian

The hypotheses here are the selected rank-42 no-Fano M48/Y8,t=0 face, with its eight actual 335 roots and their pointwise alternating sum zero. This is not a general assertion about rank 42 or rank 38. The no-016 and no-337 raw-shell exclusions used below are part of this specific palette (see the `illegal` set and `good` in the published singleton 335 chart, and the consecutive signed-word inequality at commit `0605944c`).

Use the same cyclic order h_0,...,h_7 as in the initial no-mixing lemma. There is in fact **only one** physical Gram array on the stated support face: distance angles 17,18,19,1 universally, up to the fixed orientation. To see this, let A count the eight distance-one edges of angle 24 and B count the eight distance-two edges of angle 18. The proposed all-22 alternative first forces A−B=4: sum the eight vertex equations in the no-mixing lemma. On the other hand, the mean angle at distance s being μ_s, the four-term words h_i−h_{i+1}+h_{i+2}−h_{i+3} give 3μ_1−2μ_2+μ_3≤55. Indeed, each is a neutral integral word with norm congruent 2 modulo 14; cost 2 is too short and raw 016 is absent on this face, so every norm is at least 30. Substituting μ_1=17+7A/8, μ_2=11+7B/8, μ_3=19 gives 3A−2B≤8, contradicting A−B=4. This rules the entire all-22 alternative out, not only one fractional control.

The stronger **unconditional integer price in this face** is D≤Z, with D the number of the four opposite pairs at angle 22. The defect Z counts (i) distance-one edges of angle 3 or 10, (ii) distance-two edges of angle 4, (iii) distance-three edges of angle 5 or 12, and (iv) opposite pairs of angle 8 or 15. Edges at distances one to three are counted on the eight directed offsets +s, each once as an unordered edge; opposite edges are counted only four times. Thus, in the normalized angular chart,
H_{4,22} ≤ 2(H_{1,3}+H_{1,10}+H_{2,4}+H_{3,5}+H_{3,12}) + H_{4,8}+H_{4,15}.
This inequality remains valid under actual-frame averaging. The hypothetical W=522,E=286,T=902 control with the indicated zero defect support and 6/7 at H_{4,22} is strictly separated. This does not settle the entire parameter ticket.

**Exhaustive small-defect check.** D≤4 automatically, so only Z≤3 needs examination. Set a_i=(g_{i,i+1}−17)/7, b_i=(g_{i,i+2}−11)/7, c_i=(g_{i,i+3}−19)/7, d_i=(g_{i,i+4}−15)/7. Their ordered alphabets are (−2,−1,0,1), (−1,0,1), (−2,−1,0), (−2,−1,0,1). The vertex identity from dotting with h_i is d_i=a_i+a_{i−1}−b_i−b_{i−2}+c_i+c_{i−3}; impose d_i=d_{i+4}. A defect is a negative a,b,c or d∈{−1,0} (four d positions only). For each i the consecutive four-word floor 30 is now a_i+a_{i+1}+a_{i+2}+c_i−b_i−b_{i+1}≤1.

Joining the four opposite symmetry differences (not an isomorphism quotient) leaves 308,744 candidate assignments to the three edge arrays. Their d alphabet and total defect bound leave 7,217; the four-word floor leaves 4,311. Finally evaluate all signed sums of three distinct roots, normalize their charge by adding an integer constant at every station, and enforce the known neutral and charge-three floors. The 527 labeled survivors are distributed (Z,D;count):
(0,0;1), (2,0;46), (2,1;8), (2,2;24), (3,0;312), (3,1;128), (3,2;8).
In particular Z=1 is impossible altogether. These are necessary Gram arrays, not constructed graphs. The standard-library `.py` reproduces every table without data files or numerical solvers.


Palette source: `70c0343d99b6a8e58b1194e9c23911ccdc17c4bc`; the zero mean of 333 at M=48, Y=1, t=0 is given by `d1fa26ccc3780fd1c4e90df561ed396d1b41eae1` (n333=M−(95+Y+t)/2). An independent JavaScript reimplementation reproduced all four totals and the seven (Z,D) counts exactly.
