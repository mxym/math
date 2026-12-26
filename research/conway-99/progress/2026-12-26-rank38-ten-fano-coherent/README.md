# Every ten-Fano configuration is coherent without a genuine 026 at rank 38

Author: Zhang, Yongxian

Assume Seidel rank 38 over F7 and no genuine signed-unit 026. If there are ten distinct unoriented ordinary Fano lines, they can be oriented so **all 45 cross products are positive**. This is not an exclusion of ten lines. Combining e4d5c668 and 703ff6e0, the only remaining ten-line Gram words are the three coherent twelve-heavy classes. This result needs neither a native 123 nor absence of 018, 022 or 228.

The complete ordinary catalogue e4d5c668 has one noncoherent switching class, with word `aaaaaaaaaaaaaabaaacccaacaccaacaaccaacaaaccaaa` (a/b/c/d=+1/−1/+2/−2, half-products). Write S_i=|F_i|, W_i for its blind indicator and h_ij=F_i·F_j/2. At each actual site fix support and blind subsets. Pairwise overlap is sign-coherent in the sense F_i(x)F_j(x)=sign(h_ij) on any shared support site (not all h_ij have the same sign). A site cannot simultaneously be blind for one of a heavy pair and supported/blind for the other. The exact Bessel bound
```
u' (2h)⁻¹ u + t'B⁻¹t /126 ≤ 4/9,
t_i=−4+9|u_i|+18 W_i(x),  u_i=F_i(x),
B_ii=35, B_ij=−1 (light) or −10 (heavy),
```
comes directly from the orthogonal spans of the ten F_i and the scaled support projections in the published ten-line catalogue. Retain both overall signs of the nonempty support at each site.

Charge the 99 physical sites by exact signed and unsigned totals. For light pairs, SS/WS/SW/WW=2/2/2/2; for heavy pairs, 4/0/0/0. In addition to |S_i|=14, |W_i|=15 count the seven positive sites per oriented F_i. Each pair has |h_ij| positive F_i sites in the other support: the shared signed support is balanced between the two shores. Each blind set contains one positive point of the other line when light and none when heavy. This positivity census applies regardless of the sign of h_ij. The published physical Fano pair table justifies all counts (2026-12-20-norm14-all-intersect-orthogonal-ten, 2026-12-21-fano-endpoint-injections/no026-fano-small).

`python verify.py` generates all 2912 remaining signed and blind site columns with rational inverses and exact integer comparisons. Its integer price has minimum zero on the entire column family but would have graph total −4. Hence the noncoherent class cannot be realized. No neighborhood assumption and no LP solve is necessary in the verifier.
Independent cold replay regenerated all 2,912 signed and blind physical station columns and checked minimum price zero against total −4. Together with the previous full ten-line catalogue and 13-heavy exclusion, only the three coherent 12-heavy classes remain; ten lines themselves are not excluded.
