# 018 fields with the same positive root and all four negative neighbors

Zhang, Yongxian

At rank 38 with no genuine 016, at most **six** genuine 018 axes can have one prescribed support station x and the same full four-element set D of support neighbors of x. Orient them positive at x (hence negative on D). If genuine 020 is absent as well, the cap is **three at every rank**. Neither result assumes any other marker, including 026, absent. In particular the mixed four-family kl and kw supports have the respective caps six and three; these are local necessary conditions, not support exclusions.

**The six pair sites.** Every real 018 has two independent 9-shores, four-regular across them. The 14 neighbors of x form seven mate pairs; D chooses four different pairs. Every nonneighbor of x is uniquely named by the unordered pair of its two common neighbors with x. The pair is not mates, and all 84 admissible two-tip labels occur exactly once by codegree two. In particular six sites have both labels in D. Each of the eight other positives of a mother sees 0,1 or 2 of D; if it sees 2 it is the corresponding named pair site. Writing y for the number seeing zero, the twelve edges from D to the eight give counts (y,4−2y,4+y). All five private negatives, being independent of D, have no label in D. Thus a mother omits a subset I of exactly 2−y of the six pair sites from its positive shore.

For two mothers b,c, positive private sites seeing D can never be negative for another mother. Hence the number of oppositions is at most y_b+y_c. At least (4+y_b)+(4+y_c)−6 of the pair sites agree positively, besides x and the four agreed negatives. So b·c≥7. The [all-rank 018 angle bound and support](../2026-12-25-all-rank-018-slot-and-support/README.md), the [all-rank exclusion of 9](../2026-12-24-018-A2-twelve-edge-excluded/README.md), and the neutral norm-16 difference for product 10 leave only 7 and 8; 8 needs true 020. Both differences of norms 22,20 are unit: a positive double translated by −d_v has charge −1 and norm below 21, and signs reverse. Therefore no opposition actually occurs. If n_bc counts the further shared support sites outside x,D and the six pair sites, then exactly
~~~
b·c = 7 + y_b+y_c + |I_b ∩ I_c| + n_bc .
~~~
When 8 is absent, in a family with at least two mothers all y vanish and its two-element omissions are disjoint. This proves the three bound. In the general no-016 case each pair spends at most one unit above 7; in particular Y=Σy_b≤1 in a family of size ≥2. Let r be the number of pairs at product 8 and R=Σ n_bc. If d_l counts how many mothers omit the pair site l,
~~~
r=(m−1)Y+Σ_l binom(d_l,2)+R.
~~~

**Counting the two ends of the five private negatives.** Let M be the four mate tips of D and U the six tips of the other three mate pairs. A private positive seeing one of D is a named pair site between D and M∪U. There are exactly twelve D–M sites (a tip cannot be paired with its mate). If R_P counts pairs of mothers sharing a positive of this one-hit kind, at most 12+R_P total positive marks end on M at these sites, because k≤1+binom(k,2). The total number of one-hit positive marks is 4m−2Y. At least 4m−2Y−12−R_P therefore end on U. Other private positives with no label in D may contribute further U-ends and need not be counted.

At each u in U, a mother is zero, x is positive and the mate of u is zero. Its other neighbors are precisely the pair sites whose label contains u. From Ab=−4b the number of their negative entries is one greater than their positive entries. Counting over the six u, the five private negatives of all mothers have at least 10m−2Y−12−R_P ends on U. Each negative mark can pay at most one such end unless both labels lie in U. There are only binom(6,2)−3=12 such double-end sites. With R_N counting pairs sharing a private negative, all negative marks can therefore pay at most 5m+12+R_N ends. We have proved
~~~
R ≥ R_P+R_N ≥ 5m−24−2Y.
~~~
The first inequality uses absence of opposition and counts disjoint physical kinds of shared sites. It does not assume distinct mothers have distinct private sites.

If a seven-mother family exists, take precisely seven. For Y=1 the singleton omission has no overlap with any other omission: each of its pairs already spends its extra unit on y. Among the five other positions there are twelve omissions, thus at least nine shared pairs. Including the six compulsory pairs at the exceptional mother and R≥9 gives r≥24>21. For Y=0 fourteen omissions in six positions cost at least ten pair overlaps. R≥11 then gives r≥21, hence all 21 pairs have product 8. In the [rank-38 six-dimensional physical residue space](../2026-12-24-rank38-thirteen-physical-boxes/README.md), the Gram matrix of the seven oriented norm-18 fields is 3I+J over F7. It is invertible (J²=0, 3≠0), which is impossible in dimension six. Taking a seven-subset covered every larger family.

For six mothers the same integer argument gives at least 12 product-eight pairs if Y=0, and at least 14 if Y=1. In the latter case the other ten omissions lie on five sites. These are only necessary conditions. The scalar bounds and seven-vector rank are independently reconstructed by `python3 -IB verify.py` (standard library).
