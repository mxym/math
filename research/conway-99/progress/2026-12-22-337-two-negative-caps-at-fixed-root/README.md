# Fixed square: both negative caps at the fixed positive root

Zhang, Yongxian

Scope and physical lemmas are those in the [previous two-hat / dirty-positive proof](../2026-12-22-337-two-hat-one-negative-cap/README.md) and its [clean-positive counterpart](../2026-12-22-337-clean-positive-dirty-q/README.md). Fix two negative-hat closed stars and the positive closed star at p. Let both exterior caps at p be negative and both exterior caps at the free positive q be zero. Then at most two true 337s fit, on the terminal six without 018, 024, 026, 121, 228, or 230.

This is the missing (e_p,e_q)=(2,0) instance of the same triple-profile calculation. In each hypothetical field, the dark negative set has 11 points and the unpinned q private wing has two zeros. Code a field by their 13-point union. Differences have r=10 or 11, with independent shores. The coarse three-field feasibility loop uses (2,0), giving 16 labelled profiles, 12 under row permutation. Use caps (1,1,0,0), in the built-in length-four incidence order. In the model dark choices are 11 per original field; q-wing choices are two per field. The fixed p wing has six negatives and each fixed hat private wing has three. The source normalizations, exact old/new codegrees, column rules, independent-shore inequalities and the r10 height-four exclusion are unchanged from the (1,0) and (0,1) proofs.

The independent standard-library verifier below verifies 10 base certificates plus 2 certificates with all 30 fine classes, 34,825 physical columns total. Certificate RHS values are strictly negative and all original column scores nonnegative. No LP solver is needed. Use
    gzip -dk certificates.json.gz
    python3 verify.py certificates.json
Archive SHA-256 e70f1c46a290d56cd5efb71c65381c6d3d498c5222ccc328993bcb4710e4f765 is the decompressed compact JSON. Source SHA-256 4ece9e6d481abc8da4c15c8aea3fb7d7a19ca1492d5455098e9ab560a9f8038b is the exact source.

Together with the earlier two cases this gives width two whenever both free-root caps are zero and the two negative hat stars plus the other positive star are fixed. For fixed full signed hat stars and exactly two negative caps on the same positive root, the immediate coarse bound is 160. The two positive roots are the two common neighbors of the hats, and both fixed hat stars give the signed values at all four exterior caps; the dirty root is therefore determined. It has 80 possible sets of four private zeros, each with width two. No graph-wide bound is asserted.

