# At least 2,856 genuine triple flags on closed stars in the entire fourth entry without 230

Zhang, Yongxian

Work on rank 38 with genuine 018, 026 and 230 absent. Allow genuine 228 and all the other permitted families. Let D and H count unoriented 016 and 020 lines. Write V for the actual positive-charge 228 population, I for the **oriented** 020 population with both shores independent. The inventory guarantees I≥10,950 and V≤291. More strongly, among the closed-star seeds shared by the independent 020s and the 016s, there must be at least **2,856** marked triples, counting an unordered source triple together with its seed. The number of distinct seeds need not be this large. No whole support is excluded here.

A neutral cost-20 field is signed-unit (a double would translate to charge one below its minimum). Its two ten-point shores contain equally many internal edges: equality follows by totaling the across-shore degrees, four plus the same-shore degree at each selected vertex. Each oriented positive edge ij of h gives the charge-two cost-28 v=d_i+d_j−h, signed-unit by the [short-shell proof](https://github.com/mxym/math/commit/ba69a283963d8aea7207c3e5cfe822d77ca3f33e). Both i,j are positive in v. Its three positives span at most one edge: if their edge count e≥2, subtracting their three station vectors gives a charge-minus-one field of norm 28+(81−14e)−66≤15, impossible. Thus v recovers ij and then h. Each nonindependent oriented h supplies at least one such incidence. Consequently I≥2H−V; this subtracts edged inputs even when 228 is allowed.

There are 99 binom(7,4)·16 = 55,440 possible seeds (a positive root and four chosen neighbors on different matching pairs of its neighborhood). Every independent 020 has ten positive roots; both orientations of each 016 have eight positive roots each. At a root the field is +1, equals −1 on the four chosen neighbors and is zero on the rest of the closed star. The number of flags is 10I+16D. Three separate exact identities on the published original 221-coordinate chart yield
* 2H−V≥10949.40695…;
* 10(2H−V)+16D≥113733.44985…;
* −V≥−291.59436….

The middle bound is optimized as a **single physical target**, not by importing a support-specific lower bound for D. Opposite orientations pair, so I is even and 10I+16D is divisible by four. It follows that I≥10,950, V≤291 and 10I+16D≥113,736. If m_s is the true number of fields at a seed, then Σmax(m_s−2,0)≥113736−2·55440=2856; also binom(m,3)≥max(m−2,0) for every integer m≥0. There is at most one 016 at a seed since four equal-sign shared negative stations violate the all-rank three-same-shore bound for distinct 016s. Thus each such triple has either three 020s or one 016 and two 020s.

The checker uses the [whole no-230 cone](https://github.com/mxym/math/commit/af4b6e3e733e56ee2b263953250987a68c4f0e17); all ground physical rows and their scope are unchanged. V=344U228 in the chart. Replay independently with the same five pinned sources, no solver:

    python3 -IB verify.py source.zip base.py replay.tar.gz joint.b64 /path/to/exact-eight/verify.py


Independent cold replay confirmed the frozen SHA-256 and all three exact 221-coordinate prices, using 103,106,138 terms respectively. The 2,856 count is a multiplicity-weighted excess and not an unconditional count of distinct seeds.
