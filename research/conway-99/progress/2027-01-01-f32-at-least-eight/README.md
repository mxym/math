# A 32-Fano family requires at least eight absolute-four contacts

Zhang, Yongxian. In station rank 38 and any palette suppose the Fano family has size 32. Write h for its number of strong (absolute-four) pairs, blue for absolute two, red for absolute one. The earlier [six-contact lower bound](../2027-01-01-fano-32-at-least-six-four-contacts/) eliminates h≤5; we exclude h=6,7. This does not exclude all 32 Fanos.

Let S_f be the 14 support vertices of f, U_f the union of its support and 15 blind vertices. With n selected axes, vertex occupancy k, δ=5−k, D=Σδ², S=Σδ=495−14n, and d_f the selected strong degree, the physical intersection table gives
```
δ(U_f)=135−4n−2d_f,     b_f=57−n−3d_f−δ(S_f),
B=Σ b_f=n(127−n)−2475+D−6h.
```
Here h counts strong pairs within the selection; b_f is its blue degree. For the first equality, each other axis has four support sites in U_f unless strong, when it has six. For the second, intersections of other supports with S_f have sizes one, two, four. Likewise w=n−30−δ+(Aδ)/2 for blind occupancy w. Summing δ(U_f) over f gives
```
δᵀAδ = 2n(135−4n)−2(n−25)S+4D−8h.
```
As A+4I is PSD with trivial eigenvalue 18, this yields D≥h+(S²/11−n(135−4n)+(n−25)S)/4, with D≡S mod 2. In particular the blue-degree sum is at least 368 on n=26 with one strong pair, and 336 on n=25 with none. On all 32 axes every red degree is at most 13 since δ(S_f)≤7−2d_f. The same spectral calculation gives total blue-degree sum ≥612,608 for h=6,7 (stronger earlier integral bounds are unnecessary).

**Finite obstructions.** In the square-discriminant F7 six-space the following configurations are impossible:
1. Twenty-six vectors, a single strong pair, ten common blue neighbours of that pair, minimum blue degree eleven and blue-degree sum at least 368.
2. Twenty-five vectors, all weak, a red or blue pair with ten common blue neighbours, minimum blue degree eleven and blue-degree sum at least 336.

The model and canonical complete search are as in [the 32-axis bound](../2027-01-01-fano-at-most-thirtytwo/) and the [two-anchor 27-axis proof](../2027-01-01-fano-four-contact-independent-26/). For completeness, take the anchor pair to e and a e' (a=4,1,2) in a hyperbolic plane; orient each nonanchor with u=e·x in {1,2}, so x=te+ue'+v with at=±1,±2 and v·v=−2ut in the four-space diag(1,1,1,3). Exactly 700 of 2800 candidates are blue at both anchors. Among ten common blue neighbours, five must lie in a single t-layer. Fix the first by transitivity and retain all possibilities for the second's inner product and proportionality with the first; Witt extension works even for a degenerate span. Extend to five in that layer, then to ten across the two layers; the three noninitial choices of that layer may be the first three eligible solution indices. Other candidates must be weak to every already selected point. Iteratively delete those unable to reach the minimum blue degree; use the largest possible remaining degree ceilings to test the total-degree requirement and independent-class coloring to bound any possible completion. Only actual selected vectors count in each final degree check. The verifier runs from scratch on all three anchor products, without importing a counted table.

**Deletion and charging.** For each strong pair e write c_e for its original common-blue count. If c_e≥h+9, remove at most h−1 endpoints from among its common neighbours, one per internal strong edge, and retain ten pairwise weak common neighbours. Protect these ten and both ends of e. Every remaining strong edge except e has an unprotected endpoint: delete one for each, charging at most h−1 deletions *in total, including the initial internal ones*. Trim arbitrary further unprotected vertices to reach 26, possible since h≤7. The strong endpoints retain at least 25−13−1=11 blue neighbours each, and the others at least twelve. This violates obstruction 1. Hence c_e≤h+8, namely 14 or 15.

Count common blue neighbours over weak anchor pairs, then delete one endpoint of each internal strong edge in every such common-neighbour set. The first loss from omitting the strong anchor pairs is Σ c_e; an internal strong edge e can be seen by at most binom(c_e,2) anchor pairs. Thus across all 496−h weak anchor pairs the number of retained, mutually weak common neighbours sums to at least β(B,32)−h·binom(h+9,2), where β is the minimum sum of binomial pairs at the stated integral degree sum. The lower totals at h=6 and 7 are 4918 and 4632, exceeding 9(496−h) in each case. Protect a weak pair and ten of its retained weak common neighbours; remove an unprotected endpoint from each strong edge and trim to 25. Every remaining vertex has blue degree at least 24−13=11. The selected set violates obstruction 2. Thus both layers are empty.

Run `python3 -IBu verify.py` with Python's standard library and a C++17 compiler. The printed counters refer to labelled search records, not inequivalent arrangements.
