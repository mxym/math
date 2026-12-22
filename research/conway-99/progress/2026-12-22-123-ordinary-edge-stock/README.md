# The ordinary charge-one shell of norm 23

Zhang, Yongxian.

Let A be the adjacency matrix of an srg(99,14,1,2), w an integral ordinary field with charge q, Aw=−4w−2q·1 and sum(w)=−11q. Ordinary fields are closed under the station and constant translations and sign. Put d_z=3e_z−Ae_z. It has charge one, norm 23, and <d_z,w>=7w_z+2q. For different stations <d_x,d_y>=2−7A_xy. The integer floor is norm(w)≥11|q|.

Take q=1, norm(w)=23. If w_z≤−2 then w+d_z has charge two and norm 50+14w_z≤22. Below 22 is impossible. At equality w_z=−2, all coordinates must be 0 or −1 (sum=−22), yet the z-coordinate is +1. A positive triple implies w=d_z by norm(w−d_z)=42−14w_z; higher impossible. For a positive double let h=w−d_z. Its charge is zero and its norm 14, and h_z=−1. A neutral field h of norm 14 has no coordinate of size ≥2: subtracting sign(h_i)d_i would produce charge ±1 and norm ≤9. Thus h has seven +1s and seven −1s. For its positive shore P, D_P=sum(d_i:i∈P) satisfies norm(D_P−3h)=77−14e(P) and has charge 7. Its norm is at least 77, so P is independent, and likewise the negative shore. Conversely for every signed h and every choice of z in its negative shore, w=h+d_z has charge one, norm 23 and unique double at z (away from z, d_z≤0). Any +1 singles of w belong to that independent positive shore. Thus for ordinary directed shell counts the number of true ±1/0 unit 123 fields is exactly N=G123−99−7G014. No exclusion of nonzero Fano fields was assumed.

Write E for the number of pairs (w,{x,y}) of an ordinary 123 field and an **unordered positive edge between +1 singles**. The two nongenuine classes have no such edge. Each genuine field has at most one. Indeed if two share an endpoint choose their three vertices S. For internal edge count e, norm(D_S−w)=50−14e and charge 2; e=3 is below the norm floor and e=2 is equality but a leaf gives (D_S−w)_i=+1. If two edges are disjoint and no pair meets then their four endpoints induce just 2K2. Now u=D_S−w has charge 3 and norm 39 and takes value +1 on all four endpoints. But sum_i u_i(u_i+1)=39−33=6 instead of at least 8. Therefore E≤N.

For each such edge x,y replace w by d_x+d_y−w. The charges and norm are preserved (norm(d_x+d_y)=36 and <d_x+d_y,w>=18), and both edge endpoints still have value +1. There are no fixed fields because 4·23 ≠36. This involution also preserves the unordered edge and commutes with either order of its endpoints. Therefore E is even and 0≤E/2≤floor((G123−99−7G014)/2).

In the public rank38 station atlas only, the exact row is E=693(344 a769−343 a770). Atlas entries are per *ordered* edge: 99·14=1386, divide by two for endpoint order. Isotropic shell (9·23−11)/7=28, hence original ordinary count is 344W−343C (not simply 344W). Both atoms use exactly e=1, charge 1, norm 23, observed values (1,1). The bound is a physical fact, not a scalar nonnegativity guess. No H, Q, E_native, Fano, or terminal-family assumption is needed in the proof.

At B=99381,Q=1,T_native=0, the illustrative negative controls in this package are *only* vectors in the earlier scalar relaxation, not graphs. Check that both have G123=102 and G014=0 but E=27/5, which violates E≤3 and E even. This does not show that every vector with B=99381 is excluded.


Independent replay: download the [pinned station atlas](../2026-12-21-rank38-five-support-54/station-atlas.tar.gz) and run `python3 verify.py station-atlas.tar.gz` to check the exact marked-atom identity and the two negative controls.
