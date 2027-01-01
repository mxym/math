# The mixed rank-38 entrance cannot attain 650

Zhang, Yongxian

Let N and T count the genuine unoriented 018 and 026 lines of a hypothetical station-rank-38 SRG(99,14,1,2). **If N>0, then T+13N≥651.** In particular the pair (N,T)=(1,637) is impossible. This does not eliminate every mixed palette.

More precisely, with F Fano axes, h strong pairs among them, and M₃,A₄ the absolute-three Fano/ordinary and absolute-four Fano/018 pair counts, respectively, we prove

    2399 T + 30223 N ≥ 1950883 + 292 (binom(F,2)−h+M₃+A₄) − 18600 F.

Thus **if T+13N=650**, then N=0, T=650, F=26, h=13 and M₃≤3. That remaining case is not excluded. When T=0 the [previous conclusion](../2027-01-01-ordinary-mate-loss-650/) N≥60 still holds; at N=60 we still need F=8 and now M₃+A₄≤10.

## Inputs and separation of cases

Use the definitions and charge identity of the [one-sided arrow proof](../2027-01-01-ordinary-one-sided-arrows-649/). As there, m is the number of through ordinary 016 lines, k the number of active tips, j the number of complete active mate pairs, s the number of distinct full pairs, P the total of binomial(load,2) on those pairs, and z the number of exterior lines of height two. Write

    C = 19012k + 292P − 13133m,      U = 84−2m−s.

We need a lower bound K on 2354099 plus one quarter of the sum of C over nonempty vertices (round the lower bound up to an integer). The Fano correction in the statement is unchanged. We call m=0 empty and m=1 single, and let e denote the number of empty vertices.

Alongside all cited local restrictions we use the following improvements.

* [Eleven tips with five mates](../2027-01-01-ordinary-eleven-five-cap-seventeen/) imply m≤17. [With four mates](../2027-01-01-ordinary-eleven-four-cap-eighteen/), m≤18 and m=17,18 require s≥29,31 respectively.
* [Twelve tips with five mates](../2027-01-01-ordinary-twelve-tip-full-balance/) require s≥m+12, and [the collision tests](../2027-01-01-ordinary-twelve-tip-two-collision-endpoints/) give P≥122 at (m,s)=(22,35) and P≥126 at (23,37).
* [Thirteen tips with (m,s)=(23,38)](../2027-01-01-ordinary-saturated-thirteen-121/) require P≥121.

The hard case below has e=0 and no singles. First clear the other cases.

## Empty vertices or single vertices

The [one-sided rates](../2027-01-01-ordinary-one-sided-arrows-649/) 1,2,5,6,7,8 already give K≥1951005 throughout their respective domains. This handles e=0 with singles when no ordinary line contains eight singles, and e=2 through 5. For e≥8 the [active-gap rates](../2027-01-01-ordinary-active-gaps-58-619/) give K≥2047247. When e=1 and a line has at least eight singles use K≥1969355 from the [selected-single proof](../2027-01-01-ordinary-heavy-partners-60-641/).

There is a small improvement to the large-single-support argument at e=0. Select eight singles on the same ordinary line. At most eight of the sixteen sites on that line have U<5, since singles have U=77. Outside the line a vertex with U<5 must see at least four of the eight singles: every nonneighbor among them is an uncovered nonedge since its own line is unique. Each selected single is incident to exactly two height-two exterior vertices by the [weak-pair cycle](../2027-01-01-ordinary-height-flow/). An exterior vertex sees at most four sites of the line. Thus at most 16/4=4 exterior vertices qualify. Replace 16 by 12 in case 2 of the active-gap proof, keeping the very same local price:

    K ≥ 2354099 + ceil((−149354533·99 − 84214017·12)/40000) = 1959183.

For e=1,6,7 we give four integral rate rows in `weights.txt` in the one-sided convention. They use exactly the one-sided recurrence with the local improvements above. In row 3 there are no singles. In row 4 there is at least one single and no line with eight singles. Choose one for the selected-single test: subtract the boundary rate λ on at least four nonsingles, and use the χ-correction at total at most 22. Rows 9,10 have no restriction on singles. In the following table q is the pointwise minimum at scale 10000:

    rate  e    q             K
      3   1    −178162316    1951316
      4   1    −170355004    1951622
      9   6    −153230860    1997838
     10   7    −140383508    2031217

With t the even-m price and p the price for exactly one empty neighbor, the K calculation is

    2354099 + ceil(((99−e)q + (9−e)t + max(0,17e−3e²)p + 4λ − 22χ)/40000).

Here λ and χ vanish off row 4. No term for the e=0 mate loss is needed on these four rows.

## No empties and no singles: first price

In the rest of the proof use the full [mate loss](../2027-01-01-ordinary-mate-loss-650/) and its domain. The quantities V₀,V are the one-sided and first triangle charges from that paper. Each has nonpositive sum. Put D=2z−m, with sum zero, and E equal to the number of vertices with even m. The [ordinary residue identities](../2027-01-01-ordinary-missing-labels-square-residues/) give E≥9 and 16 dividing Σm; hence E is odd.

For an unused edge use the actual outgoing and incoming loads o,i. The 78 integers in `verify.py` are W(o,i) for o>i in increasing o then increasing i. Extend by antisymmetry. The verifier checks monotonicity in o (hence antitonicity in i). The sum of W over directed edges is zero. Write w for the minimum incident total when outgoing amounts sum to their local lower bound O, incoming amounts to their local upper bound I, with the individual caps of the mate-loss proof. These bounds are local relaxations, not assertions that every such allocation exists. By monotonicity any actual incident total is at least w: decrease individual outgoing and increase incoming amounts to reach the two prescribed totals. The recursion tries each possible first edge and subtracts its two loads. In particular Σw≤0.

Use the local lower bound C₀ obtained from the lower bound on P. For each vertex form

    c = C₀ + w − 730D − 1599[m even] + 876V₀ + 1460V + 16505.

Replacing w by the actual incident total and C₀ by C gives c*. Every c is nonnegative by the finite local calculation. Suppose for contradiction that

    ΣC < −16505·99 + 1599·9 + 6740.

Since ΣW=ΣD=0 and ΣV₀,ΣV≤0 this implies

    Σc + 1599(E−9) ≤ Σc* + 1599(E−9) < 6740.

Consequently we can restrict the domain as follows. Among 2≤m≤21 the smallest c is 2588. Thus at most two vertices have m<22. For each odd E≥9 enumerate the possible multiset of these exceptional m values. The remaining vertices have m=22 or 23 with counts fixed by E. Test the divisibility of Σm and the price threshold using only the local minimum for each m. Exactly two lists remain:

    E    exceptional m    minimum paid   remaining allowance below 6740
    9        11               5986                       753
    9        17,17            5176                      1563

Both lists have exactly nine vertices with m=22. Keeping each local row within its individual allowance gives 14 rows for the first list and 23 for the second.

## The five neighbors and a second price

In the first list the m=11 center has k=9 and w=−5·3666. The five neighbors along unused edges must all have k=12. Indeed every regular (m=22 or 23) row here has k=12 or 13. For k=13 the only unused edge must bring in at least 2z−G≥9, where G=binom(k,2)−j−m−s: the two shores per height-two line must each spend an active gap or have an unused tip. This would cost at least zero on that edge at the m=11 end since W(o,i)≥0 for o≥9. The other four edges each cost at least −3666. The increase of at least 3666 over w exceeds 753. The five neighbors are different actual vertices; this is not a count of labels possibly identifying the same vertex.

Write B=c−w−876V₀−1460V. By definition, B=C₀−730D−1599[m even]+16505, so

    ΣC ≥ ΣB − 16505·99 + 1599E.

Thus on either list the contradiction assumption requires ΣB<6740. We use a second price for B on this restricted domain only.

For the first list the verifier checks every surviving row for

    B ≥ −2336[m=22] + 876D − 3212V − (5/12)w
        + 9374[k=12, m≥22] − (29715/2)[m=11].

Summing gives ΣB≥−2336·9+9374·5−29715/2=21977/2. For the second list every retained row satisfies

    B ≥ −146[m=22] + 146D − 730V₀ − 1752V − (2425/3666)w
        + (2490191/611)[m=17].

Thus ΣB≥−146·9+2·2490191/611=4177528/611. Both results are larger than 6740. With E=9 either contradicts ΣC < −16505·99+1599·9+6740. In all other cases the first price suffices. Consequently

    K ≥ 2354099 + (−16505·99 + 1599·9 + 6740)/4 = 1950883.

## Rounding and scope

Apply the [26-axis deficit bound](../2027-01-01-fano-four-at-a-point-26-total/). The Fano correction is at least −392496, at least −388204 for F≤25, and at F=26 we can charge 292(13−h) on top of the first bound. Since 13·2399−30223=964,

    2399(T+13N) ≥ 1558387 + 964N + 292(M₃+A₄).

Now 650·2399=1559350, leaving only 963. Thus N>0 rules out equality; equality requires F=26 and h≥10, hence h=13 by the strong-pair gap. In the T=0 case the previous proof already gives N≥60 and forces F=8, h=0 when N=60. Substitution yields the stated allowance 10.

Run `python3 -IBu verify.py` using Python 3.10+ and a GNU C++17 compiler, with the sibling [tip enumerator](../2027-01-01-ordinary-two-way-price-546/) present (or pass its directory as the first argument). Only integer and exact rational comparisons enter the verification. As a cross-check, a reverse-order allocation calculation recovered the same four minima and all 93 minimum-cost local rows with c<6740 before the two-list cut.
