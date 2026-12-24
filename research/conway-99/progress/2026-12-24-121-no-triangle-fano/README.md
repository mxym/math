# No signed sum of three different-edge 121 rays on one physical triangle is a Fano

Zhang, Yongxian. Arbitrary rank and no missing fields. Let A,B,C be centered 121 directions on the three *different* edges of one graph triangle. Each signed sum is an integral neutral field. None has squared cost 14.

The three square costs total 36. To obtain 14 their three signed pair products have to sum to −11. The previously proved individual bound is 5 in absolute value, so all three products must be strictly negative; their absolute values must be 155, 245, 335 or 344. The last two are ruled out by the complete 264-kernel negative-cycle proof. For any signed sum giving a genuine Fano, d_i≤1 at every common root (height of that zero); if a pair products is −a_i, orient the other way to apply the matching table. Opposite-signed common darks in that orientation require two disagreeing mate axes, thus are impossible. Its positive product is at least 3−d_i≥2. This rules out 155 immediately.

For 245 the very same Fano neighbor construction applies; there are no new physical premises or inequalities. In particular d at the smallest angle has to be 1 and its darks are disjoint. There are 0 preliminary boards at 011 or 101, 48 signed dark incidences admitting 3648 Fano matrices at 110, and 32 admitting 8192 at 111. None permits even a full 21/22-site-style *named* kernel after assigning Fano partners and applying the 121 two-step counts. No exterior columns or LP are needed for this subcase. The supplied helper reruns all stages up to the named diagrams using the preceding package's actual fanos.py and named.cjs, checks ALL 80/11,840 intermediate assignments, and asserts empty final output. This upgrades the previous two angle-pattern exclusions to the whole signed cost-14 shelf. It neither rules out cost 16 nor asserts a root-independent upper bound on the total 121 population.

Reproduce from this directory:
```
python3 -I 245.py ../2026-12-24-121-negative-335-344/fanos.py ../2026-12-24-121-negative-335-344/named.cjs
```
Cold replay: PASS all 80 signed-dark assignments, 11,840 Fano matrices, zero named diagrams.
