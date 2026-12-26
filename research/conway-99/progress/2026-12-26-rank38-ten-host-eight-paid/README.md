# Ten physical Fano lines: a native 123 pays at most eight of them

Author: Zhang, Yongxian

Assume Seidel rank 38 over F7, no genuine signed-unit 026 and exactly ten unoriented Fano (014) lines. For every native genuine signed-unit 123 field Y, at most eight of the ten products are nonzero. Neither E=0 nor absence of 018 is required. This does not exclude a ninth paying line when the total number is nine, or an unmarked system of ten.

Use `e4d5c668` (complete ten-line signed catalogue), `703ff6e0` (13-heavy host impossible), and `a013e4b2` (ten payments impossible, native positive orientation and the marked-projection formulas). It suffices to rule out exactly nine payments on catalogue indices 0,1,2,4 (zero-based verifier numbering). Choose the omitted coordinate k. Orient the other nine fields so all their products with Y are +7; then every mutual product is positive by the marked-pair theorem. All remaining sign choices are fixed without loss of generality by giving the kth field positive product with the first paying field. The verifier also tests this on the unbalanced catalogue, rather than discarding unbalanced hosts.

Write S_i and W_i for support and blind set and h_ij=F_i·F_j/2. The signed marking is v_i=[i!=k]. On a paying coordinate the sum s_i of Y on S_i is −3 or −1, since a_i=2 or 3 positive sites are covered (prior paper). On its omitted coordinate s_k is even: Y·F_k=0. The blind sum is 3+3s_k by the blind-set equitable equation. If s_k≥2 the blind set alone needs nine positive sites, more than six. If s_k≤−6 the disjoint blind and support sets need at least 21 negative sites, more than 17. Thus s_k belongs to {−4,−2,0}. Set T=14+9s coordinatewise.

Use the two ordinary real Gram matrices H=(2h_ij) and B=(35 diagonal, −1 for light pairs, −10 for heavy pairs). For a site, choose its support set and blind set, disjoint, with impossible heavy incidences deleted; the nonzero signed support vector u is determined up to simultaneous reversal by the signed h_ij, since every shared site has the sign of the actual field product. This is tested pairwise, including when there are no paying fields on the site. Put t_i=−4+9|u_i|+18[site in W_i]. The three exact residuals are
```
r_x = 4/9 − u' H⁻¹ u − t' B⁻¹ t / 126 ,
r_Y = 196/9 − 49 v' H⁻¹ v − 7 T' B⁻¹ T / 18 ,
delta = y+1/9 − 7 v' H⁻¹ u − T' B⁻¹ t / 18 .
```
Keep r_x,r_Y≥0, delta²≤r_x r_Y. For a payer, a shared nonzero sign agrees with y=Y(x); if a_i=2 no Y-positive site is blind, as proved in the preceding marked-projection paper. No extra restrictions of this kind are imposed on the nonpayer.

The first integer price uses just the six positive sites, their paid-mask multiplicities and each pair's upper bound |h_ij| on common positive sites. All inequality coefficients are verified nonnegative. Failing those prices, charge the whole 99-site inventory: singles |S|=14, |W|=15; light-pair SS/WS/SW/WW=2/2/2/2, heavy=4/0/0/0; 6 positive and 17 negative Y sites; sums YF_i=7v_i, |F_i|Y=s_i and W_i Y=3+3s_i; seven positive sites per oriented F_i; exactly |h_ij| common support sites where F_i is positive; W_i intersects F_j-positive once for light and none for heavy, and conversely. The total for every one of these rows is therefore fixed; a signed price on equality rows is allowed. Every retained site column has nonnegative price, against a strictly negative required total.

Run `python verify.py` (standard library). Exact inverses use Fraction; residuals and the data prices use unbounded integers. All omission and spectral orbit reductions are recomputed by complete matrix automorphism enumeration; the omitted coordinate itself is marked during the spectrum reduction. The four mothers respectively have 1/3/4/2 coherent omission orbits, with 1/35/44/16 inequivalent admissible spectra. Of these 96, 67 are excluded by the positive-six price and 29 by the full-site price. No floating-point status is used.
Independent cold replay regenerated all four allowed ten-line hosts, ten omission orbits and all 96 marked spectra (1/35/44/16). The 67 six-positive and 29 full-site integer certificates passed on their complete necessary station domains. This gives at most eight payments *when L=10*, not an upper bound of eight in smaller hosts.
