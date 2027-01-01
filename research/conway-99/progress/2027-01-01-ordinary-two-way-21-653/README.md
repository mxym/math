# A two-way threshold of 21 gives 61, 653 and 655

Zhang, Yongxian

For a putative SRG(99,14,1,2) of station rank 38 let N,T count unoriented genuine 018,026 lines. Let F count Fano axes, h their strong pairs and M₃,A₄ their absolute-three contacts with ordinary 016 and absolute-four contacts with 018, respectively. Without a palette assumption we obtain

    2399 T + 30223 N ≥ 1957313 + 292 (binom(F,2)−h+M₃+A₄) − 18600 F.

In particular

    T=0  ⇒  N≥61,
    T+13N≥653  (so N=0 ⇒ T≥653),
    F≤25 ⇒ T+13N≥655.

This excludes two further joint levels after [651](../2027-01-01-ordinary-all-651/). It does not assert attainability or close an entire entrance.

## A charge on both directions together

We use the local notation of the [ordinary occupation proof](../2027-01-01-ordinary-650-forces-141/) and its cited [one-sided rates](../2027-01-01-ordinary-one-sided-arrows-649/). At a vertex x let m be its number of ordinary lines, k the number of active tips, j the number of active mate pairs, s the number of full pairs, P their collision count and z the number of exterior high lines. A vertex with m=0 is empty, one with m=1 single. There are e empty vertices, b of them adjacent to x. An unused edge joins vertices not on a common ordinary line. Of the 14−k unused edges at x, d=14−k−b go to nonempty vertices. Write

    G=binom(k,2)−j−m−s,   U=84−2m−s,   R=U−binom(14−k,2)+(7−k+j).

At a nonempty vertex, take the same bounds O (below, all unused outgoing transfers), I (above, nonempty unused incoming transfers), cap and L (above, individually outgoing and incoming) as in those proofs. Recall that a transfer from x to y is a line through x of exterior height two at y. The sum of incoming transfers is at least I₀=max(0,2z−G): each of 2z shores uses an unused nonempty tip or a distinct active gap. The outgoing sum is at most m+R. Call the sum of the two directed transfers on one edge its traffic.

At a nonempty site define X as follows, zero in all unlisted cases.

* m=23, k=13, d=1, O+I₀≥21: put X=1 and mark its one unused edge.
* m=23, k=12, d=2, I₀≥22: put X=2 and mark both unused edges. They each send eleven by the [exact 37 theorem](../2027-01-01-ordinary-23-star-exact-37/) and each receives at least ten since the other receives at most twelve.

Thus every mark starts at a site of multiplicity 23, has traffic at least 21, and ends at a nonempty site. Let Y be zero if m=23 or cap+L<21. Also set Y=0 when m=22, d=1, b=0 and O+I₀≥22. Otherwise set

    Y=min(d, floor(I/(21−cap)), floor((m+R)/(21−L)), floor((I+m+R)/21)).

In this last case the formula bounds the number of arriving marks by their incoming, outgoing and combined demands at the receiving site. All denominators are positive.

For an uncharged destination (one of the Y=0 exceptions that can receive a mark), let w be the unique third vertex on the physical edge xy. By the [triangle transfer inequality](../2027-01-01-ordinary-triangle-price-59-630/), the loads of the mate pair x,y in the ordinary star at w sum to at least

    m_x + m_y + traffic − 48 ≥ 19.

Indeed 23+23 needs traffic 21 and 23+22 needs 22. Both loads are positive since neither direction carries more than twelve. By the [load-nineteen theorem](../2027-01-01-ordinary-mate-nineteen/) and [uniqueness on ≤13 active tips](../2027-01-01-ordinary-mate-nineteen-unique/), the number of these mate pairs at a vertex is bounded by H:

    H=0 unless 19≤m≤22 and s≥38+[k≥13 or m≥22];
    in this range H=1 for k≤13, H=4 for k=14.

Distinct physical edges give different mate pairs at the third vertex; there are at most two marks on each. Thus Σ(X−Y−2H)≤0. This is a joint traffic test, not a demand that both transfers reach eleven.

## Prices and the treatment of singles

Rebuild the [two-way domain](../2027-01-01-ordinary-two-way-price-546/) with the same local improvements as in the occupation proof, including both twelve-tip P bounds 123 and 127. Rate zero also uses the [mate-loss inequality](../2027-01-01-ordinary-mate-loss-650/). No exclusion of the entire 23-line twelve-tip case is used. In the one-sided weights convention each row is

    rate, γ, β, t, p, θ, λ, χ, ν, η, 78 entries of W.

Use the inherited lower bound on C=19012k+292P−13133m. In units scaled by 10000 the charge at a nonempty vertex is

    10000 C + Σ W(o,i) + γ(O_empty−2π) + β(2z−m+π)
       − t[m even] − p[b=1] + θ V₀ + ν V + η(X−Y−2H)
       − λ[boundary] + χ·single_test.

Here π and O_empty are the earlier empty-vertex counts, V₀ and V are the unchanged one-sided and two-sided heavy charges (with their own original capacities). The **last triangle term** is replaced, not added under the same coefficient. The 78 entries define the antisymmetric edge price on o>i; its verified monotonicity lets us minimize using O and I, relaxing individual edges as before. The calculation uses integers only.

Use the [single boundary rule](../2027-01-01-ordinary-active-gaps-58-619/) including its stronger local collision bound. A boundary is a nonsingle adjacent on an ordinary line to a single. The single test in rates 1 and 10 is [m=1]. In rates 2,4,12 use max(0,n−U′) with U′=U−e+b, and n=3,1,1 respectively. In the other rates λ=χ=0. Here U′ counts the uncovered nonedges from this nonempty vertex to other nonempty vertices.

For clarity, each selected single a defines a set of size 22, its fourteen neighbours together with its unique eight-site shore. Every nonempty point outside it pays one uncovered nonedge to a. Hence for n selected singles the single test is at most the number of these sets containing the point. The selected points themselves have U′≥75 when e≤2 and therefore contribute zero. This permits 21n instead of 22n as a budget. Two refinements are useful.

1. With at least two singles, the n=1 test can be nonzero only on the intersection of their two sets. For different lines its size is at most 2+2+2+8=14: the common-neighbour bound, two external heights at most two, and the trivial shore intersection bound. For the same line and same shore it is at most 8+2; for opposite shores at most 2+4+4 by the ordinary bipartite core.
2. With eight singles on one line, any exterior point misses at least four of them, since exterior height is at most two per shore. The n=1 test can then be nonzero only on at most eight other sites of that line. Otherwise, on any line with between one and seven singles, at least four nonsingle boundary sites occur. Indeed, for singles in just one shore use its four neighbours. When both shores are used, two singles on one side have at least six neighbours between them by codegree two. If each side has at least two singles, subtract at most seven from twelve. With one single on one side, the bound follows from 4+6 unless the split is 1+6; there the six touch all eight on the other shore. The stronger seven-boundary count in rate 2 is exactly the earlier single boundary rule.

## Reproducible arithmetic

If q is the minimum local charge, a is a lower bound on the number of boundaries, and r an upper bound on the total single test, the original inventory constant is bounded below by

    K = 2354099 + ceil(((99−e)q + (9−e)t + (17e−3e²)p + aλ − rχ)/40000).

The ceiling is legitimate since Σm is a multiple of sixteen. The table gives the minima and bounds. For e=0,1 with eight singles on one line, use the earlier [large single support](../2027-01-01-ordinary-mixed-651/) bounds 1959183 and 1969355 instead. For e≥3 the earlier bounds are at least 1961180, as in the occupation proof. Rate 12 is used with the indicated budget twice.

| rate | e | singles | a | r | q | K |
|---|---:|---|---:|---:|---:|---:|
| 0 | 0 | none | 0 | 0 | −160317778 | 1957313 |
| 1 | 0 | one | 4 | 1 | −160317778 | 1959911 |
| 1 | 0 | two | 6 | 2 | −160616672 | 1958816 |
| 2 | 0 | at least three | 7 | 63 | −144941670 | 1959248 |
| 3 | 1 | none | 0 | 0 | −169445561 | 1957804 |
| 10 | 1 | one | 4 | 1 | −168761440 | 1959849 |
| 4 | 1 | at least two | 4 | 14 | −177058754 | 1959525 |
| 11 | 2 | none | 0 | 0 | −152370967 | 1986697 |
| 12 | 2 | nonzero, at most seven per line | 4 | 21 | −164463780 | 1958031 |
| 12 | 2 | eight on some line | 0 | 8 | −164463780 | 1962614 |

The [Fano correction](../2027-01-01-fano-four-at-a-point-26-total/) is at least −392496, and at least −388204 if F≤25. For T=0 we have F≤8 and h=0 by the [two-clique theorem](../2026-12-31-fano-two-clique-cap-eight/), so the correction is at least −140624. Substitution proves the claims. If T+13N=653, then F=26 and

    964N + 292(13−h+M₃+A₄) ≤ 1730.

Consequently N=0 requires h≥8; in the mixed case N=1, T=640 and h=13 by the strong-pair gap. If T=0 and N=61, then F is seven or eight.

Run `python3 -IBu verify.py` with the two-way directory as a sibling, or give `--tips PATH` to that directory. Python 3.10+ and GNU C++17 suffice. The pinned source regenerates the 2,523-row front. An independent check using descending incoming totals and the reverse load-allocation recurrence gave the same nine minima.
