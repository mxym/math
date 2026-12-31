# Pricing both endpoints of an opposite pencil: a joint lower bound of 573

Zhang, Yongxian

Suppose a Conway graph has station rank 38. Let N,T count genuine unoriented 018,026 lines, and let E₁₈ be the sum of the internal edge counts on one shore per 018. In every palette

    2399(T+13N) ≥ 1824629 + 482E₁₈ + 292(binom(F,2)−h+M₃+A₄) − 18600F.

Here F counts Fano axes, h their absolute-four pairs, M₃ Fano/ordinary absolute-three pairs and A₄ Fano/018 absolute-four pairs. In particular **T+13N≥573**. If equality holds, then F=31, all 018 shores are independent, 1≤N≤13, there are no empty ordinary vertices, and 33−h+M₃+A₄≤1. If F≤30 then **T+13N≥576**. These are necessary conditions, not an exclusion of a full entrance.

## Pay the exception only where it can occur

Use the [exact-37 calculation](../2027-01-01-ordinary-exact37-price-579/) and its [local exception rule](../2027-01-01-ordinary-exceptional-pair-bill-561/). A physical nonedge admitting three opposite ordinary sources is an exception. In the notation of that rule, at a nonempty vertex x count the exceptional pairs among nonempty neighbors on unused edges, truncating at v. Denote this truncated number by δₓ. Add it to the two local upper bounds on incoming load and on outgoing load plus exterior height-two count, exactly as in mode 5 of the exact-37 recurrence. This does not require N=0. Each exceptional nonedge has two common neighbors, so the [blind endpoint matching](../2027-01-01-ordinary-opposite-triple-blind-matching/) gives

    Σ δₓ ≤ 2P₃ ≤ 8N−4E₁₈.

The earlier toll per exception in that scaled recurrence was 2,140,000. Use 4,820,000 instead. In inventory units the increase in the sum being minimized due to this new toll (relative to no toll) is at most

    4820000(8N−4E₁₈)/40000 = 964N−482E₁₈.

Consequently the inventory with the toll can be used on the right of the displayed inequality: apply the untolled inventory first, then replace the local cost sum by the tolled sum minus this upper bound, using 13·2399−30223=964. The upper bound is integral, so moving it across a ceiling is exact.

## The three integer rates

The tip table, the exclusions and all transfer constraints are unchanged. Let e count empty ordinary vertices. Each line of weights.txt is mode 5, upper e, γ, β, the even and one-empty-neighbor bonuses t,p, then the 78 lower-triangular entries of the antisymmetric price. The verifier checks slope order and bonus signs. For a rate with minimum q after the bonuses (including the new toll), the resulting inventory constant is

    2354099 + ceil(((99−e)q+t max(9−e,0)+p max(17e−3e²,0))/40000).

The local constraint on b+π uses the upper endpoint, not the lower one. The rate with upper endpoint seven is used only for e=2,…,7 in the final bound.

    upper e      q            e used        minimum
       0      −213927519        0            1824629
       7      −217236780       2–7           1827383
      99      −221438220       8–99          1850328

For e=1 the old mode 4 has untolled constant at least 1824298. When N≥1 use 964N≥482+482E₁₈, since E₁₈≤N, yielding 1824780+482E₁₈. When N=0 the old mode 3 already gives at least 1845815 uniformly. Thus 1824629+482E₁₈ is valid in every case.

## Rounding and equality

The [31-axis theorem](../2027-01-01-fano-at-most-thirtyone/) bounds the Fano correction, omitting the nonnegative terms M₃,A₄, below by −450456 for F=31, −443828 for F=30, and −441872 for F≤29. Thus

    1824629−450456 = 573·2399−454,     1824629−443828 = 576·2399−1023.

At 573 the slack 454 is less than 482 and less than 2·292. Hence E₁₈=0 and 33−h+M₃+A₄≤1. Also N cannot be zero since that requires T≥582. For e=1 the original rate gives 1824298+964N≥1825262>1824629+454, and the other positive e are excluded by the table. The uniform untolled mode-4 bound finally gives 964N≤573·2399+450456−1812323=7962.

Run `python3 -IBu verify.py` with Python 3.10+, a C++17 compiler and the sibling directory `2027-01-01-ordinary-two-way-price-546` (or pass it as the first argument). The code checks its tip generator by hash. An independent recurrence over the actual incoming totals, charging the least permissible local exception count, returned exactly the same three integer minima. The linked geometric statements and previous inventory bounds are mathematical inputs.
