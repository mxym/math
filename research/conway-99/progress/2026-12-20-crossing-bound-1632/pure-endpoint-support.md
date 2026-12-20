# Pure-line endpoints strengthen the support budget

Research progress, 2026-12-20. Zhang, Yongxian. With the notation of the [1632 bound](README.md), let N_2 be the number of covered roots of motif cost two. Then
    y+3 N_2 ≤ δ+floor(4V/3).
In the same endpoint relaxation as that bound, the new inequality cuts the n=1632 arithmetic pairs (g,V) from 103 to 71. It does not exclude the endpoint, nor does it show any of the 71 pairs is realizable.

At each N_2 root the previous transfer lemma marks three distinct, V-free lines, each with at least six U sides all on its opposite edge. No line is claimed twice. Let b_z count these marked heavy edges ending at z. Then ∑_z b_z=6 N_2. Two marked heavy axes at z cannot meet in a U corner. In their two-axis cell only the pair of their heavy signs could have a U, because each other sign has zero U. Also the cell contains no V (both axes are V-free), so it has 0, 2 or 4 unmatched U corners, not exactly one. Therefore the unmatched degree D_z=u_z−v_z satisfies D_z≥6 b_z.

For z counted by y and with v_z=0, the [no-low-root bound](../2026-12-20-crossing-bound-1629/README.md) gives D_z≥4. If b_z≥1, D_z/4−1≥3b_z/2−1≥b_z/2; this also holds for b_z=0. At a positive-V site the direct pointwise support proof gives D_z/4+v_z/3−1≥0. When b_z≥1 this expression is at least 3b_z/2+1/3−1≥b_z/2. Sum over the U support, using ∑D_z=4δ and ∑v_z=4V. The bound follows.

For exact replay run `python3 endpoint_support.py` beside this file. Relative to the earlier necessary equations the new test is y+3N_2≤δ+floor(4V/3). We lower-bound N_2 by max(0,I−(H_cap−H_base)): each of the I isolated-component roots not of cost two costs at least one above the covered-root floor. The old test 18N_2≤4U is retained. The remaining pairs are:

| g | V |
|---:|:---|
| 51 | 45–46 |
| 52 | 36–40 |
| 53 | 27–34 |
| 54 | 18–28 |
| 55 | 6–7, 9–21 |
| 56 | 0–15 |
| 57 | 0–9 |
| 58 | 0–3 |
