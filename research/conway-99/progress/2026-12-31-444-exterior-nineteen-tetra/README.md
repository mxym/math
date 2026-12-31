# At nineteen exterior 024 lines, a line in two signed tetrahedra

Zhang, Yongxian

For one actual 444 complement B supporting **19** exterior 024 lines, at least 104 line pairs have absolute product eight. There are at least **four distinct negative tetrahedra** (four lines admitting representatives with all six products −8). No three of these tetrahedra can be vertex-disjoint. In particular some line participates in two different complete negative tetrahedra. This is a necessary physical configuration, not yet an exclusion of 19. There is no seven-rank or missing-field assumption.

Write N_j for the number of unordered pairs of lines at absolute product j=0,2,4,6,8. For their support intersections s, the [balanced real-field theorem](../2026-12-31-444-exterior-balanced/README.md) gives s≤S_j=12,14,12,6,8 respectively. On B the 19 supports have total size 456, so the total of their intersections is at least 55 binom(8,2)+16·8=1668. Also j²+6s≤88 except at product eight, where its value is 112. The real dimension is at most eight; the frame inequality gives Σ_pairs j²≥(72·19²−576·19)/2=7524. Thus 24N_8≥7524+6·1668−88·171=2484 and N_8≥104.

**Elementary three-point Gram inequalities.** For a triple, record its three absolute angles a,b,c in sorted order and the sign of the product of its three inner products (zero if any is zero). There are 55 such relaxed records. Each j-pair occurs in exactly 17 unordered triples. We bound the integer multiplicity of the negative (8,8,8) record; we do not assume only the enumerated triples of any partial geometric search are available.

Take any one of the lines as oriented anchor f. Orient all other g so f·g=a≥0; if a=0 choose signs independently and uniformly. For the unit-normalized projection z_g=(g−af/24)/√24 onto f-perpendicular, put D(a)=1−a²/576. Its squared norm is D(a). For distinct g,h with nonzero anchor products a,b the scalar product of the projections is L=(24·sign·c−ab)/576, where c is the third absolute angle. If c=0 the same formula sets its c term to zero; if a or b vanishes, the c term has a symmetric random sign. The projections lie in a Euclidean space of dimension at most seven, which we pad to seven. For any rational weights w(a), the matrices with entries
~~~
  z_g·z_h,          (7(z_g·z_h)^2−D(a)D(b))/6
~~~
are positive semidefinite: use the ordinary vector Gram and the Gram of traceless matrices z_g z_g^T−D(a)I/7, respectively. Weight both sides of each Gram by w, sum and average random orientations. The expected first-degree off-diagonal term at an anchor-zero angle is zero; all degree-one weights used also vanish at angle zero. For the second-degree term the random sign does not change the square when ab=0. The diagonal kernel values are D(a) and D(a)². Summing over all 19 anchor choices now gives a nonnegative linear form in the five pair counts and 55 signed-triple counts. The diagonal terms enter twice per pair; each triple gives the three choices of anchor and two orders of its other lines. All coefficients are rational.

**Exact certificate.** `price.json` contains nine little integer weight vectors (entries divided by 1000), eight of them used with nonzero multipliers. Together with Σ S_j N_j≥1668 and the pair/marginal equalities, these yield the lower bound
~~~
  # negative eight-triangles ≥ 17588334779169897419 / 1152000000000000000 > 15 .
~~~
The verifier constructs every coefficient from the formulas, subtracts the combined forms from the target, and accounts for the *least* remaining pair and triple coefficient using the fixed totals 171 and 969. No numerical solver, tolerance, stored tableau or optimality claim is needed.

By the [signed eight-triangle theorem](../2026-12-31-444-exterior-eight-triangles/README.md), each negative triangle completes uniquely to four fields summing to zero; its tetrahedron has four negative triangular faces. There are therefore at least four tetrahedra. For three disjoint tetrahedra there are at most 18 internal edges, 24 edges between distinct tetrahedra (each point outside one sees at most two points in it), and 42 to the seven remaining lines. The induced graph on those seven is five-clique-free, hence has at most 18 edges by Turán's theorem. This totals 102, strictly below 104. Since there are at least four tetrahedra, two must share a line; they cannot share an edge.

Run `python3 -IB verify.py`. Only the standard library is used.
