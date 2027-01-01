# Retaining the common ordinary star cell: joint price 674 and 62 lines in the no-026 entrance

Zhang, Yongxian

In a hypothetical SRG(99,14,1,2) of station 7-rank 38, let N,T count the actual unoriented genuine neutral 018,026 lines. With arbitrary marker populations:

* **T+13N ≥ 674**, and **T+13N ≥ 677** if the Fano count F is at most 24.
* **If T=0, then N ≥ 62.** This removes the entire previous N=61 endpoint, not the whole entrance.

No assertion that ordinary near light pairs are absent is needed. The combinatorial improvement is a lower bound on the ordinary-star price itself, independent of F,N,T. Two lower bounds evaluated at the *same* partially marked star can be combined before minimizing. Taking the separate global minima loses the result.

## The actual star sum

Use the [matching-price calculation](../2027-01-01-ordinary-matching-price-663/) and its notation. For each site, m is the number of ordinary lines on it, k counts active tips, and P is the number of pairs of lines counted on their full pairs at the site. With empty sites contributing zero,

    K = 2354099 + Σ(19012k + 292P − 13133m)/4.

Let e be the number of empty sites and let a single be a site on exactly one ordinary line. We prove, without a shell-absence hypothesis, **K ≥ 1978228**. In the computations below the unnormalized per-site prices have scale 10000 relative to the numerator in this formula, hence their denominator for K is 40000. The matching-price code includes an auxiliary term 360000(23−m) at each nonempty site in every row we rerun. We subtract it *at the same site* before bounding K. No matching-size deduction is made here.

**No empty site and no single.** Use rate 0 of the matching price at its published weights, and again with all 88 row entries set to zero. At a fixed physical site compare their charges on the same key (m,k,j,s,z,O). Here j counts active mate pairs, s the number of distinct full pairs, and z the number of exterior ordinary lines of height two at the site. In this branch O=max(0,s+2m−binom(k,2)+j) is the generator's lower bound on outward transfers, determined by the other parameters; it is not asserted to be the actual amount. Every actual site has a key in both computations. The all-zero row is just the local ordinary cost with the collision lower bound obtained by the same physical enumerator and its choices; no edge transfers are charged. The original nonzero row has the same transfer and triangle accounting as the published proof. Replacing an unrestricted per-site minimum by the minimum *at its actual key* remains a valid lower bound. The two minimizers need not agree on hidden variables.

After removing the auxiliary term denote the two integer prices by C, C₀, respectively. Their key domains, independently regenerated, agree in all 63,719 keys. Since there are no empty sites, Σ(2z−m)=0: each ordinary line has eight exterior height-two sites and sixteen support sites. Combine the prices in proportions 9847:153 and add this zero-sum correction. The least value across the entire key domain of

    9847 C + 153 C₀ − 35598·40000·(2z−m)

is −1518673833696. In this rate the boundary, even-site and single charges are zero; there is no omitted constant. Both total scores are lower bounds on the same 40000(K−2354099). Thus K≥2354099+ceil(99·(−1518673833696)/400000000)=1978228. We do not assume that independent physical sites realize their minimizing cells simultaneously.

**No empty site and exactly one or two singles.** Keep just m as the common key. Combine the two corresponding rate-1 rows of the [661 proof](../2027-01-01-ordinary-star-restrictions-661/) and the matching price. In each row first restore the site's even allowance t[m even]; the 661 code does not add the matching auxiliary term. With n singles the boundary guarantee is A=4,6 at n=1,2, respectively, and the global correction is Aλ−nχ, as in the upstream proof. Let u_m,v_m denote the two corrected site minima before those global constants. Put c_m=αu_m+(1000−α)v_m. Use n c₁+(99−n) min(m≥2) c_m and add the global corrections with the same weights. Dividing by 40000000 and rounding upward gives:

| singles | α | lower bound on K |
|---:|---:|---:|
| 1 | 93 | 1979005 |
| 2 | 80 | 1978341 |

**One empty site and exactly one single.** In matching rate 4 use the corrected per-m values v_m. There is one singleton and 97 other nonempty sites. Instead of 98 unconstrained minima use v₁+97 min(m≥2) v_m. Restore the published allowance 14(p+2700000)+4λ−21χ. The bound is K≥1978910. The single automatically satisfies the hypothesis of rate 4 that no line carries eight singles.

**Remaining populations.** With e=0 and at least three singles the inherited bound is 1995272. With e=1 and no single use the matching price's unshifted rate 3 (μ=0), giving 1978331. With e=1 and at least two singles but no line carrying eight singles, use **1979700** from rate 4 of the [two-way 657 proof](../2027-01-01-ordinary-two-way-657/): its selected-single budget is 14 rather than 21. If eight are on one line, the independently inherited bound is 1981261. For e=2,3,4,≥5 the bounds collected in the matching-price proof are respectively 1978432,1982154,1989412,1984092. All are greater than 1978228.

## Global consequences

The [no-far-light inventory](../2027-01-01-ordinary-no-far-light-pair/) preserves the unshifted K in the following inequality (its further displayed terms are nonnegative):

    2399T+30223N ≥ K + 292(binom(F,2)+3F−h) − 18600F,

where h counts absolute-four Fano pairs. Use the [exclusion of F=26](../2027-01-02-f26-bb-atlas/conclusion.md), the [h≤28 at F=25](../2027-01-01-f25-strong-pairs-28/) and h≤floor(3F/2) for F≤24. The minimum right side is 1614552, **25 more than 673·2399**. If F≤24 it is 1622932>676·2399. Since 13·2399=30223+964 we obtain the first two claims. Finally, with T=0 the known eight-axis bound gives F≤8 and h=0. The right side is then at least 1844612>61·30223=1843603. No assumption about 018 pair angles, the signed Gram type of an eight-frame, or copresence of particular costly markers is used.

Run the standard-library checker with Python 3.10+ and a C++17 compiler:

    python3 -IBu verify.py

Or provide its three source directories in order: the 661 ordinary-star proof, the 663 ordinary matching-price proof and the 546 two-way tip generator. It pins all five source files, rebuilds the complete 2,523-row tip domain, and changes only the running minimum and output in the two published enumerators. The original loops, bounds, integer arithmetic and conditioning are unchanged. No LP solver, cached tables or floating-point tests are used for verification.
