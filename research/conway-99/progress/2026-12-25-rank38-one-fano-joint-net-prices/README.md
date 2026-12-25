# Seven-marker rank 38: joint stock prices for real short exchanges using at most one Fano

Zhang, Yongxian

Assume the genuine palette of the [integer stock interval](https://github.com/mxym/math/commit/81d67953f1e7d8b261581640c1217725acfe1b29): ranks and markers here mean rank 38 and exactly {016,020,121,125,127,226,337}. Write S=C123−99∈{0,1}, d=G014/2 for physical unoriented Fano lines, B for the total actual 337 fields, and L_s for physical neutral lines (s=20,22). G121 counts the genuine charge-one fields, **not** their buddy pairs. All short sources below are distinct unordered pairs of actual 337s on the same positive pair, with exchange radius ≤18. They are not the weighted short score, not distinct physical difference lines, and not the whole collection of slots.

| Necessary stock / physical source demand | S=0 | S=1 |
|---|---:|---:|
| Genuine 121 fields, upper | 674 | 560 |
| Physical 022 lines, upper | 334 | 223 |
| Short pairs outside both the adjacent H3–H2 class A and radius seven | **9,250** | **12,597** |
| As above, further removing every double-blind radius-ten pair | **2,922** | **6,281** |
| Short pairs outside the two different high-site classes A and C | **2,595** | **4,034** |

In the last row C is the nonadjacent double-H3 class with both high sites seeing both positive roots. Its complement is **different** from the preceding two complements. Previously ≥1,472 were proved outside A∪C without splitting S. These are necessary lower counts, not exclusions. The established B intervals 96,443–98,701 and 97,054–98,355 are not changed by this note.

## Subtract supply and demand in the same physical model

In the seven-color face d≤1 by the [single-Fano theorem](https://github.com/mxym/math/commit/a00dc81a96d0fcedc78604fb3ce306c58bd49415). The [edge inventory](https://github.com/mxym/math/commit/20c0b307a14f5d1b0bba084a0d6941f35a50c14f) gives at most 210d actual radius-seven exchanges. Use the [no-three-cube theorem](https://github.com/mxym/math/commit/541307c5df7be12b09d22f91287972dc88efca0d), not the earlier 37 bound: the adjacent class A contributes at most 30L_22. For radius-ten pairs with both roots blind to their difference, the [020 inverse theorem](../2026-12-21-blind-337-per-020-single-use/) gives at most L_20 **over all roots** on the present no-genuine-026 face. We do not use or claim a corresponding single-use statement for physical 022s.

The [co-positive short-exchange theorem](https://github.com/mxym/math/commit/370028d0a0198c81d44cec4abd8ad7a69cfeb109) gives total weighted Q≥2B−158004. Each actual short pair costs at most two units, so the actual number is ≥B−79002. Subtracting the indicated physical upper bounds **inside the same** 221-coordinate model gives the following strict lower prices (the displayed open intervals identify each integer rounding; exact fractions are printed by the checker).

| Priced expression | S=0 | S=1 |
|---|---|---|
| B−79002−30L_22−210d | (9249,9250) | (12596,12597) |
| B−79002−30L_22−210d−L_20 | (2921,2922) | (6280,6281) |
| B−79002−33L_22 | (8245,8246) | (11925,11926) |

For the standalone upper prices the unrounded genuine G121 bounds are in (675,676) or (561,562); actual buddy pairing forces **even** counts. L_22 is an unsigned integer count, with upper prices in (334,335) or (223,224). The new exact price on B−79002−33L_22 is used only below; 33L_22 is **not** a bound on all sources in A∪C.

## Independent finite root packing

Follow the cited no-three-cube theorem's common-neighbor slots and per-root same-direction graph. Let N be the number outside A∪C, n_P its local population, and D(n) the integer partition relaxation on the possible local boards. For every graph
~~~
2N+D(N) ≥ 2(B−79002−33L_22).
~~~
Indeed, 2A+5·(sum of occupied C boards)≤66L_22. For a root P with d_P occupied boards and S_P actual C sources, 2S_P−5d_P is bounded by the root-group price F(n_P) from that theorem. Sum the bounds, allowing any partition of N across roots, and use the actual short count ≥B−79002. The root checker reimplements this recurrence, changing the old per-root d_P≤384 to the newly proved physical cap 334 or 223, as d_P≤L_22. Its group cutoff 31 (T(31)=384) remains conservative in both cases. It does not combine stocks from different S cases. For S=0 the last forbidden upper total is 16,482 at N=2,594 against 16,492 required. For S=1 it is 23,848 at N=4,033 against 23,852 required. These tests are exhaustive up to the displayed cutoffs, not feasibility of the next integer.

## Replay

Use the public inputs specified in the [far-triangle verifier](https://github.com/mxym/math/commit/007070a3c1a71fdf64f6f794f3124d97ff9958ac) and supply that package as the last argument to import its hashed graph builder. Actual signed whole-field and root certificates are replayed before the ten rational identities; no numerical solver is used.

~~~
python -I verify.py ATLAS_DIR BASE_PY GEOMETRY_TAR_GZ STOCK_VERIFY_PY PHYSICAL_DOMAIN FLINT_PY TWO_SPHERES FAR_TRIANGLE
python -I rootbudget.py
~~~
