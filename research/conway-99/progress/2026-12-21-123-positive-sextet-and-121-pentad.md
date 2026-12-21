# A unit 123 positive sextet determines its field and contains no 121 positive pentad

Zhang, Yongxian

These are graph-wide statements in any SRG(99,14,1,2), independent of rank, absent shells, or extension compatibility. The assertions about 123 concern **signed-unit** fields, not all raw cost-23 fields.

A unit charge-one field has positive set P of size k and negative set N of size k+11; its equation is Af=−4f−2·1. Thus each negative site sees 2+d_N positives, and each positive sees 6+d_P negatives, where d_S denotes degree within S. In particular e(N)=e(P)+2k−11. There are k(k−1)−e(P) common-neighbor witnesses for unordered pairs of positives in total. For k=6, the 17 negatives alone consume 17+4(e(P)+1)+Σ_N binom(d_N,2) of these witnesses, so e(P)≤1. This degree bound already appears in [the cost-23 short-field note](2026-12-20-rank38-vsquare-shortfield/README.md); its proof uses no modular-rank input. For k=5 the same witness bound gives e(P)=1 and e(N)=0: e(P)≥1 from e(N)=e(P)−1, while 20−e(P)≥16+4(e(P)−1) gives e(P)≤1.

**Small neutral differences.** A nonzero neutral signed-unit difference with two shores of size s has s≥7: each negative sees at least four positives, so its contribution to their pair witnesses is at least six, whereas the total pair witnesses are at most s(s−1). At an exterior site, write h for the common number of neighbors on either shore. Its 14−2h exterior neighbors have total height at most 2s−5h. Indeed A²1_P=12·1_P−A1_P+2s·1, each neighboring negative contributes 4+d_N, and the neighboring positives contribute nonnegative degrees. In particular, h≤floor(2s/5). For s=7 the negatives exhaust the entire pair-witness budget, so h≤1. For s=8 or 9, there is at most **one** exterior site with h=3. To verify this let m be the common internal edge count of the two shores, W the sum over both shores of binom(d,2), and H_j the number of exterior sites of height j. There are 99−2s exterior sites; their height sum is 10s−4m and their binomial second moment is s(s−7)−9m−W by the pair-witness budget. Since h≤3,
```
H_0 = 99−19s+s²−5m−W−H_3.
```
Two height-three points would give H_0≤9,7 respectively. Each has eight exterior neighbors of height sum at most 1,3 respectively, therefore at least 7,5 blank neighbors. These two blank sets overlap in at least 5,3 vertices respectively, impossible for two distinct vertices. In particular the total height on any k exterior sites is ≤2k+1 at s=8,9.

**Uniqueness of the 123.** Suppose two distinct unit 123s have the same positive sextet C, with m=e(C), and exchange r negative sites on each side. Every point of U=N₁∪N₂ sees 2+d points of C, where d is its internal negative degree in any field containing it (well-defined in the overlap). The cost binom(2+d,2) is at least 1+2d. Since the two negative sets together count each d at most twice and contain 4(m+1) total internal degree,
```
30−m ≥ |U|+4(m+1) = 21+r+4m.
```
Thus r≤9. The difference is neutral unit and C is exterior to it. One of its moving shores consists of r negatives of the first field, each touching C at least twice, so Σ_C h≥2r. For r=7 its cap is 6, and for r=8,9 it is at most 13. All are impossible.

**Noncontainment of 121 in 123.** Suppose C=P₁₂₁⊂P₁₂₃=C∪{q}. Its unique positive edge exhausts the 123 positive edge budget, so q misses C. It is not 121-negative, because each such site sees two C. Thus 123−121 has positive shore {q}∪X, with X=N₁₂₁\\N₁₂₃, and negative shore Y=N₁₂₃\\N₁₂₁. Write t=|Y|=|X|+1. The 16 independent 121-negatives expend 16 of the 19 common-neighbor slots of C. Every y in Y missing q sees ≥2 members of C and expends an additional slot. At most three such y exist. The isolated 123-positive q has six 123-negative neighbors, so t≤9. Yet the exterior C now has height sum 2(t−1), from X's two contacts each and q's zero contacts. This exceeds 5 when t=7 and exceeds 11 when t=8,9. This contradiction proves |P₁₂₁∩P₁₂₃|≤4, with no marking-existence inference.