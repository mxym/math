# Excluding the entire single-native-Hoffman face by counting marked genuine 236s

Zhang, Yongxian

**Theorem.** At rank 38 suppose a genuine 018 exists, while no ordinary 016 or genuine 020,024,026,226 exists. Then the number J of original-native Hoffman 22-cocliques is **zero**. The [published dichotomy](../2026-12-30-first-native-hoffman-dichotomy/) left only J=0,1. We exclude J=1 without any restriction on the numbers of 121s, 123s, 228s, 230s, prisms, or full triangles. J=0 remains open here; this is not an exclusion of the entire first entrance.

Write C_qn for the number of all original-native integral fields of charge q and squared norm n (fixed positive charge, not counted up to sign). Unit here means all entries in {0,+1,-1}. Let S0=C123−99 and L=C339−231−22J. With d_p=(3I−A)e_p, we have d_p²=23, X·d_p=7X(p)+2q, d_p·d_r=−5 for adjacent distinct sites and 2 for nonadjacent distinct sites. Each d_p has charge one and preserves original nativity on adding or subtracting it (its centered pairing with any centered field is a multiple of seven).

**Physical count.** Under the standard field conventions, without any scarcity assumption on the indicated shelves,
~~~
7(C236−693−17S0−3L) ≤ C137.                              (1)
~~~
First account for the following distinct literal fields:
* the 99 station fields d_p in C123;
* in C339, the 231 triangle sums D_T=Σ_{x∈T}d_x (with positive support T) and the 22J fields d_x−1_C for original-native Hoffman cocliques C and x∈C. The latter have one positive double, no positive single point, and the double uniquely recovers x and then C. Hence the two C339 lists are disjoint.
* the 693 fields d_p+d_r for undirected physical edges pr in C236. Their positive support consists exactly of the two endpoints, each of value +2.

Let X be any nonunit native236. Its extreme coordinates have absolute value at most two: a value at least three corrects by −d_p to charge one at cost at most 9<11; at most −3 corrects by +d_p to charge three at cost at most 25<33. At +2, Y=X−d_p is native123 and Y(p)=−1. If Y=d_r then p is a neighbor of r and X is one of the 693 edge sums. Every other Y has at most 17 choices of p, because Σ_i Y(i)(Y(i)−1)/2=(23+11)/2=17. At −2, Z=X+d_p is native339 and Z(p)=+1. If Z=D_T then p∈T and X is the edge sum on the other two vertices; none of the 22J double fields has a +1. Each remaining Z has at most three choices of p since Σ_i Z(i)(Z(i)+1)/2=(39−33)/2=3. The marked corrected field recovers X in either case. This is a union bound: no field with doubles of both signs needs to be charged twice, and the 693 literal edge sums were set aside **once**. Thus there are at least C236−693−17S0−3L unit native236 fields.

Each such unit X has seven positive and 29 negative sites (sum −22, squared norm 36). For each positive p the field Y=X−d_p is native of charge one and cost 36+23−2(7+4)=37. It is −2 at p. Everywhere else subtracting d_p can only increase the coordinate, so p is the **only** site at value −2 or less. This recovers p, then X, with no multiplicity across the graph. Counting all raw native137s on the right gives (1).

**Exact contradiction.** The signed normalized two-site atoms of the original 221-coordinate chart sum over all values on an ordered nonedge to the complete corresponding native shell. No factor 344 applies to a C atom. For C236 values are in [−2,2] and all 25 signatures are present. For C137 they are in [−3,3]. A value at least +4 corrects by −d_p to neutral cost at most 0; equality would give X=d_p, of cost 23, not 37. A value at most −4 corrects to charge two at cost at most 8<22. At +3, X−d_p is a neutral 014 and is unit (any double would correct below charge-one minimum 21); at −3, X+d_p has charge two and cost 22, hence only zeros and negative units. At a nonneighbor of p the station column is zero. Consequently each of the 12 omitted signatures (absolute values 3 and ≥2, in either order) is impossible. This accounts for all 37 present signatures without treating truncation of the atlas as absence.

Setting J=1, the checker uses the same published J=1 input rows as the [full-triangle price](../2026-12-30-j1-full-C-triangle/), together with the actual 022 count identity that sums binom(m,2)−7m+28≥0 on every such root. The stored 66 nonzero multipliers show coordinate by coordinate that
~~~
7(C236−693−17S0−3L)−C137 ≥ 15071181465829731/1671445530978880 > 9.
~~~
All inequality multipliers have positive sign. No g-level, endpoint, approximating LP solution or auxiliary set of integer candidates is used. This contradicts (1).

Run `python3 -IB verify.py` in the repository checkout, or give the same six paths as the preceding full-triangle verifier: dichotomy verify.py, atlas.zip, base price verify.py, three-stock check.py, station.tar.gz, complete337flags/flags.py. Only the Python standard library is needed.
