# A two-shell signed-flag obstruction: closing the entire sparse 018 palette

Zhang, Yongxian

**Theorem.** In a rank-38 Conway 99-graph, if genuine 018 is present and ordinary 016 and genuine 020, 024, 026 are absent, then genuine 226 is present. Equivalently, the joint absence of those five families in this 018 entrance is impossible. There is **no restriction** on genuine 121, 125, 127, 228, 230, 337, on the number of Fanos, or on the number J of original-native Hoffman sets beyond the consequences already proved from the displayed hypotheses. In particular this closes the last J=0 part following the [single-native exclusion](../2026-12-30-j1-native236-exclusion/). The direct certificate does not use J=0, J=1, or the single-native exclusion. This is not a proof that the whole 018/no026 entrance is empty.

Use the charge convention sum X=−11q, (A+4I)X=−2q 1, and d_p=(3I−A)e_p, of charge one, squared norm 23, X·d_p=7X(p)+2q, d_p·d_t=2−7A_pt for distinct sites. The station shifts preserve original nativity (as in the [native conventions](../2026-12-20-rank38-two-site/)). All counts below are of **oriented** fields; both orientations of a neutral line are included, and either sign of a nonzero charge has the same total by negation. A unit field has values in {−1,0,1}.

**1. The signed-double cap on an original-native 137.** Let Y have charge one and squared norm 37. Write r,s for its counts of entries equal to +2,−2, respectively; other coordinate values, including triples, are not counted in r,s.

* Two positive doubles cannot be adjacent: subtracting d_p gives a neutral 028 with at least +3 at its neighbor, whereas any such triple shifts to charge ±1 and cost at most 9<21. If p,q are two positive doubles, they are therefore nonneighbors, and Z=d_p+d_q−Y is an original-native 123: its squared norm is 23+23+4+37−2(16+16)=23 and Z(p)=Z(q)=+1. It is not a literal station (no +1), so is a true unit 123 by the [native 123 classification](../2026-12-20-rank38-vsquare-shortfield/). A third positive double would be nonadjacent to both p,q and give Z=−2 there. Thus r≤2.
* Two negative doubles cannot be adjacent either. Adding d_p gives a charge-two 236; a value at most −3 there, on adding its station, would give charge three at cost at most 25<33 (absolute mass). For two negative doubles p,q, the field Z=Y+d_p+d_q now has charge three and squared norm 37+46+4−48=39. At both p and q it equals +1; any other negative double remains −2, since all these sites are nonneighbors. The budget Σ Z(x)(Z(x)+1)/2=(39−33)/2=3 gives 2+(s−2)≤3. Hence s≤3.

For a fixed (q,n), let M_i count all unordered sets of i sites on which a native field has absolute value exactly two, summed over all native fields on that shell; M_0 is the full oriented shell size. Use P₂=Σ binom(r,2) and S₃=Σ binom(s,3) on 137. All twelve possibilities 0≤r≤2,0≤s≤3 satisfy
~~~
1−m+binom(m,2)−binom(m,3)+binom(r,2)+3binom(s,3) ≥0,   m=r+s.
~~~
Indeed for m≥1 the first four terms equal −binom(m−1,3). For m=4 only (2,2) and (1,3) can occur; m=5 requires (2,3). Consequently, with M on the 137 shell,
~~~
D := −M₀+M₁−M₂+M₃−P₂−3S₃ ≤ 0.                              (1)
~~~
This argument never identifies “no doubles” with “unit” on 137.

**2. The neutral-to-137 count needed by the price.** Let H_i be the same absolute-double factorial moments on original-native neutral 028 (again counting oriented fields). Triples are impossible by the same charge-one cost bound just used, so a form with m=0 is unit. Bonferroni, or the displayed binomial identity without the two refunds, gives at least H₀−H₁+H₂−H₃ oriented unit fields. Each has 14 positive sites p. For each p, Y=X−d_p has charge −1 and squared norm 28+23−14=37, and has −2 precisely at p and nowhere else (off p, subtracting d_p can only increase the entry). Thus Y recovers p and then X. No additional division by two or multiplication by the number of stations is made. Negation identifies the −1 target shell with the +1 shell. This proves the single auxiliary inequality
~~~
14(H₀−H₁+H₂−H₃) ≤ M₀.                                           (2)
~~~

**3. Original 221-coordinate certificate.** The verifier reconstructs H and M from the unmodified original signed pair and triple charts. For degree zero take all signed words on a random ordered nonedge; degree one marks its first endpoint and multiplies by 99. For degrees two and three the numbers of unordered site sets of each induced shape are respectively (4158,693) and (98406,49896,8316,231), in increasing number of edges. Sum all indicated signed words on an ordering of the shape; the orbit average thereby counts each marked set exactly once. No assumption of vertex-transitivity is used. The marginal companion for degree 0 or 1 runs from −3 to 3. This is complete: on 137, a coordinate ≥4 shifts to neutral cost ≤0, equality giving a station of cost 23 rather than 37; a coordinate ≤−4 shifts to charge two and cost ≤8<22. On 028 even triples have already been excluded.

For **every missing** atlas signature the verifier constructs an explicit shift using the two/three named station fields and optionally the all-ones field. The transformed absolute mass of the unnamed coordinates cannot exceed their squared norm; it also checks the universal charge-one and nonzero neutral minima 21 and 14. Missing atlas data are never treated as zero merely because they are missing.

The original model is the [rank-38 first-entry dichotomy](../2026-12-30-first-native-hoffman-dichotomy/) **before the J-stratified prices**. In addition to (2) it uses the published true-022 count 2(U₀+U₁)−7a₇+28L₂₂≥0, obtained by summing (m−7)(m−8)/2 on actual 022 splitting multiplicities m. The stored 98 nonzero rational multipliers, positive on every inequality row, give an exact identity in all 221 coordinates,
~~~
D ≥ 1027769855580494300768389 / 1023032180413040010610 > 1004.
~~~
This contradicts (1) on the entire stated palette. No numerical optimization or integer rounding enters the replay.

**Reproduce.** Run `python3 -IB verify.py` from the repository checkout. For a detached copy pass six paths in the same order as the single-native proof: first-native-hoffman-dichotomy/verify.py (beside its finite.py, overlap.py and forms.txt), atlas.zip, global-small-shelf-prices/verify.py, three-stock-whole-rank/check.py, station.tar.gz, and no026-complete337flags/flags.py. Only the Python standard library is required.
