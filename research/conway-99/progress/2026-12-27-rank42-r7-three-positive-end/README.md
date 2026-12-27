# The entire three-positive inertia is impossible in the selected true seven-mode E212 stratum

Zhang, Yongxian

**Theorem.** On the selected determinant-49, rank-42, no-Fano, N333=412, (M,S)=(0,1), E=C212, u=35, one-extra-station, real defect rank seven face, the whole (k,m)=(3,2) class is impossible. Consequently the primitive defect coefficient form L has **exactly two positive and five negative directions and det L=−33614**, without any choice of anchor, intersection or signed spectrum. Here m=|det L|/33614, not the extra-station count. The remaining (2,1) class is not shown realizable or excluded. The result does not settle E212, rank 42 or the Conway question.

## 1. Actual primitive five-dimensional sections on at most 36 sites

Let W be the saturated real defect image on X (|X|=36). For **any** primitive five-dimensional integral section U of W, possibly with zero rows in X, we prove det Gram(U)≥2,253,510. There is no eigenvalue selection or requirement that the section be an actual defect image in this assertion.

Use the native field facts from the [35-site primitive-section proof](https://github.com/mxym/math/tree/main/research/conway-99/progress/2026-12-26-rank42-native35site-hyperplane), its [short-shell source](https://github.com/mxym/math/commit/e89e0e35704db85d6be83c09f91aa3cc5c16761b), and the [projected-basis proof](https://github.com/mxym/math/commit/8eefcdb7747ee48d4a49826f4d3b2c8deee5a5be). Gram matrices are positive, even, of minimum at least 22; 24 does not occur. At seven the pairing factors through an anisotropic binary dot plane (the section may have modular rank zero, one or two); hence binary principal minors are squares or zero. The shells of squared norm 22,26,30,32 are signed-unit: every nonzero coordinate is ±1. Any nonunit norm-28 vector has exactly one doubled coordinate and up to sign equals d_i−s at its doubled site, where s is the unique additional square-23 field. Different nonunit axes cannot have the same doubled site and have absolute mutual product seven. These facts depend on the selected face, not a 35-site container. The station bound |v_i|≤floor(||v||²/14) follows from the two charge-one minimum inequalities for d_i±v. The squared row leverage is at most 4/9, the diagonal of the full minus-four-space projector.

**Changes required at 36 sites.** We do *not* use the rule that an angle-eight pair of square-22 axes must have a nonunit difference; on 36 sites its difference can instead be signed-unit. We do not impose the old angle-eight matching graph, a stationwise union for angle-nine pairs, the single-032 cap, or the shorter-container parity cut. The following prefix filters do remain necessary:

* For distinct norm-22 axes with absolute scalar product a, orient their difference to have square 44−2a. At a=6,7 the difference is unit of square 32,30. No opposite overlap is then possible, so their union has size 44−a>36. At a=10 the square is 24; at 11 the binary Gram minor is nonsquare mod 7, and a>11 is excluded by minimum. At a=9 the difference is unit, forbidding opposite overlap in any row but not forbidding an all-zero row for that pair.
* For squares 22 and 26 with absolute product 8,9,11 the difference is signed-unit and 48−a>36. Product 10 gives binary minor 472≡3 mod 7, impossible. For a pair of distinct square-26 axes with product 10,11,13 the same signed-unit argument gives 52−a>36. At 12 the difference has square 28 with at most a single doubled coordinate, so the overlap is at most 12+2=14, giving union at least 38.
* No two norm-28 axes can have product of magnitude fourteen. Their aligned difference would also have square 28. Of the three axes, at most one can be nonunit (distinct nonunit axes have absolute product seven). Choose the other two and orient them to give the third by difference. Their signed-unit supports overlap in at least 20 sites; with product fourteen this needs at least three opposite overlaps, creating at least three double coordinates in the third vector, impossible.

**Enumeration.** Enumerate all successively projected-shortest, size-reduced five-vector Gram prefixes with positive full determinant ≤2,253,509. Completeness of the numeric outer box and the consecutive 3/4 projection bounds is proved in the linked projected-basis proof for the larger 3,200,000 box. The code implements the same integer ranges, permits modular rank 0–2 rather than requiring exact rank two, and retains every section satisfying the new 36-site necessary tests. The extension pairing with a prefix lies in its modular row space because that prefix maps to a nondegenerate subspace of the anisotropic binary plane; this includes a totally zero prefix. The rank bound gives 7³ | det G, and an odd-dimensional even Gram has even determinant. Checking only finitely many small coefficient vectors at prefix stages cannot remove a valid Gram. Signed permutations of the final basis identify equal problems.

**Station population certificate.** For each representative G let q denote an actual possibly zero station row, taken up to overall sign. Generate candidates from the bounded coordinate intervals above, retain qᵀadj(G)q ≤ 4 det(G)/9, and impose the true short-vector bounds and the angle-nine prohibition. For additional fields through norm 50 use the full inverse-Gram bound |z_i|²≤50 (G⁻¹)_(ii). At a station at most one distinct 028 axis can double. Include the zero row; a subspace may use fewer than 36 sites. For their nonnegative populations m_q require
```
sum m_q = 36,    sum m_q q qᵀ = G,
sum_{|q·z|=2} m_q ≤ 1     for each short 028 axis z,
sum_{q·c odd} m_q ≥ 8    for every nonzero c in F₂⁵.
```
For the parity condition, primitivity makes the mod-two field nonzero. Its neighborhood sums are even because it is a −4 field. For a point of its support of size w, its 14 neighbors each need at least one other support neighbor, while a second point has at most two common neighbors with the first, giving 14≤2(w−1).

The enumeration gives **262 ternary prefixes, 1,394 quaternary prefixes, 2,029 full labelled forms, 205 signed representatives. All 205 have strict integer prices.** In notation A m=b, U m≤v, the price (t_A,t_U) has t_U≥0, every entry of t_A A+t_U U≥0, and t_A b+t_U v<0. The replay evaluates with Python integers on every generated column. No LP solver is used and no LP status is assumed. An exploratory enlargement of the cap to 2,314,000 gave 451 representatives, including fractionally feasible candidates at 2,253,510; those larger candidates are not part of the exclusion and are not assumed to exist.

## 2. Dimension transfer

The integral kernel of a shortest primitive dual vector in dimension d is a primitive (d−1)-dimensional section of determinant D times the squared dual norm, at most γ_d D^((d−1)/d). Its support stays in X, and primitivity is transitive. The sharp Hermite constants γ₆⁶=64/3 and γ₇⁷=64 therefore propagate D₅≥2,253,510 to D₆≥22,783,459 and to **D=det G₇≥191,804,860**. Both ceilings are verified by adjacent integer powers. Unlike a bound for a defect of rank exactly five, this propagation needs and uses the theorem for arbitrary primitive sections.

## 3. Exclude the entire remaining (3,2) sector

Use the [previous integer spectrum reduction](https://github.com/mxym/math/commit/145161c3fbc2ec2180d053f87dad42553fbb465d): the only pending (k,m) are (2,1),(3,2). Let B be the integral native transfer, tr B²=555, real-rooted, h=tr B∈{−37,−23,−9,5,19,33,47}, and e₂=(h²−555)/2. For (3,2), three eigenvalues have magnitude >7 and the other four <7. With σ the sum of squares of the four small roots,
```
67228 D ≤ cap(3,σ) = (49−σ/4)^4 ((408−σ)/3)^3.
```
The new determinant gives cap(3,5)<67228 D, hence σ<5. If r=rank B, the previous absolute nonzero-root product bound gives
```
7^(r−2) det J ≤ b_r ≤ (555/3)^(3/2) (5/(r−3))^((r−3)/2)
```
for r>3. Here J is the even positive primitive zero-kernel Gram of rank 7−r and minimum ≥4. This rules out r=6,7 (det J≥4,1). In r=5, |e₅|/343 is a multiple of det J and <19. The even binary J has det ≥15 and the only possible determinants below 19 are 15,16: if its minimum is four, a reduced basis with second square at least six has determinant at least 20, and with two independent square-four vectors their product is 0 or ±1. Minimum six would give det≥27. Thus e₅=±5145 or ±5488.

For r=3,4,5, separate the three large absolute roots and ≤2 small ones. The product of the three large roots is at most 185^(3/2)<2517, the sum of their pair products ≤555, and the sum of their absolute values ≤√1665. The sum of the at most two small magnitudes is <√10 and their product ≤5/2. Therefore universally |e₃|≤2517+555√10+(5/2)√1665<4396, |e₄|≤2517√10+555·5/2<9408. For rank three |e₃|<2520; for rank four |e₄|≤185^(3/2)√5<5631. Each e_j for j≥3 is divisible by 7^(j−2); in r=4, 98 divides e₄ by the odd-dimensional even zero-kernel determinant. As in the [published characteristic parity argument](https://github.com/mxym/math/commit/95b4d03b1f70ba077e40be6f6c8742d025e1c4a4), char B mod two is (x+1) times a square, giving e₃≡e₂ and e₅≡e₄ mod two, with the absent coefficients zero. Since B+I has modular rank five at 7, 49 | (1+h+e₂+e₃).

Finally take Q to be the monic nonzero-root polynomial with these coefficients and P=(−49)^(7−r) Q(7)Q(−7). The sign is positive here (four negative directions); 33614²·2 | P, 67228 D_min≤P≤cap(3,0). Exact sign variations of Q(x+7), Q(−x−7) must sum to three. This leaves **2 cubic, 222 quartic and 2,151 quintic** formal candidates. For every one, the integer Newton moment Gram has a negative principal minor. A real-rooted Q necessarily gives a positive semidefinite Gram, including repeats. No numerical eigenvalue approximation occurs. This disposes of (3,2) completely.

Run `OPENBLAS_NUM_THREADS=1 python3 -IB gram36.py` (NumPy) and `python3 -IB spectrum.py` (Python standard library). The two tests are independent except for the displayed determinant floor.