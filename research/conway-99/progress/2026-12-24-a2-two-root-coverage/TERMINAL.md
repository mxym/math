# Universal one-ticket theorem for a real norm-18 A2 plane

In a hypothetical SRG(99,14,1,2), at any rank and without shell absences, an actual two-dimensional real plane containing an equilateral triple of unoriented true norm-18 marking lines supplies at most **one** unordered common-positive-root/four-negative-neighbor ticket. This is a structural conclusion for every host. It does not alone exclude rank 38.

## Complete scope

Use the 27-site two-root mother verifier (490c11ae, coverage a948782e), itself downstream of the six rooted nines in the unrestricted panel-heights theorem and the three-root exclusion. A paid plane with two distinct tickets must have exactly two different rooted panels: one line pair fixes its common panel, and no panel has two roots, including after reversal. The entire two-root list contains 7,076 labeled candidates in 650 orbits; 627 were excluded by integer separators. The 23 remaining necessary 27-site boards are kept in the same order as the independent mother verifier, not entered as external source data.

## Inductively adjoining actual exterior sites

At an n-site induced core G, retain a list V of possible contact masks of *other* sites. Initially n=27 and the list is exactly the earlier mother word generator. For each exterior vertex a its row w in V must satisfy
1. For all core i, |N_G(i)∩w|≤2−1_{i∈w}. For all i,j∈w, their residual common-neighbor quota t_ij=2−A_ij−|N_G(i)∩N_G(j)| is at least 1.
2. With nonnegative multiplicities x_w, the total over V is 99−n. The i-contact totals are 14−deg_G(i); the joint i,j contact totals are t_ij. Any negative quota refutes a core. For each of the three true018 fields, at most one site *outside its support* has height three; subtract such already-known sites before imposing the remaining cap on words. Original three panels contain the whole support of each field; every newly added site is outside all three supports. Heights use the original fixed signed support. This accounts for core and remote height-three sites without assuming there are any.
3. If t_ij>0, a new actual exterior vertex with i,j in its contact word is necessary. Branch over **all** surviving words with those two bits, and adjoin a new distinct core vertex with the specified word. Each old remaining candidate word has either 0 or 1 in its new coordinate: both options are retained before the necessary tests above. Previously chosen word patterns are not globally forbidden; another vertex may have the same original contacts where the host permits it. The excluded single-vertex branches may overlap and need not specify an order in a true graph.

For each leaf separator y the script checks M^t y≥0 on every eligible word, b^t y<0, and nonnegative multipliers on upper-bound rows. The exact identity of logic is sum_w x_w y^t M_w≤y^t b, an impossibility since all x_w≥0. It checks integer indices, an overflow guard on all arithmetic and exact arithmetic throughout. On 21 boards: 194 induction nodes, 121 integer-price leaves, largest core 33 sites; all 21 excluded.

For residual mother indices **1,4** an even simpler one-level disjunction suffices. An integer row price has strictly negative demand total. Consequently at least one negative-price word must occur (retaining *all* positive and zero price words creates no restriction). List exactly the 14 or 88 such initial words respectively. In each corresponding 28-site extension, all original candidate words with either possible new adjacency bit are considered before the physical filters; another explicit integer separator is then tested. The two unanchored prices have 1 and 29 nonzero entries respectively. Every one of the 102 28-site interiors is excluded. No LP or MILP timeout, or unverified floating status, enters the proof.

Run `node terminal-final.js` alongside the preceding `verify.js`, its seven `a2-two-root-prices-i.json`, and the new `terminal-prices-i.json` and `terminal-negative-i.b64` (i=0,1,2 in both new families). It first regenerates and rechecks the full 650-board mother list and its 627 certificates, then all terminal cases, for a single standard-library replay.

## Consequences for actual intersections

Let N be the whole-graph count of **oriented** true 018s and let T be the actual j9 same-slot unordered pair tickets. There are T different rooted A2 planes, each containing three unoriented real lines and rooted on exactly two of the three. Put n=N/2. Distinct planes cannot share two lines. With β(a,n)=n·binom(k,2)+(a−kn)k and k=floor(a/n), convexity gives at least β(3T,n) distinct unordered plane pairs sharing a line, of which at least β(2T,n) pairs share a line actually bearing a ticket in each plane. If N16=N20=0, the independent triangle-free dot-7/9 graph in a fixed slot ensures the two paid roots on the shared line are different: if equal, their marks uniquely orient that same line and agree on its quartet, giving three distinct sources in the same slot. This requires neither N22=0 nor a bound on 121.

Using the previously proved rank38 pure-neutral window N16=N26=0 (and N22=0 for these examples):
- B=0,N=6492, at most one true020 line: T≥2655 gives β(7965,3246)=6192, β(5310,3246)=2064. With no true020, T≥2988 gives 8190 and 2730.
- B=1000,N=6388, at most two true020 lines: T≥1386 gives 964 arbitrary intersections (the rooted-only lower is zero). With no true020, T≥2052 gives 2962 arbitrary and 910 actual shared-root-bearing intersections.
No example asserts that the chosen inventory exists or is universal at that B.

Independent full fresh Node replay completed with exit zero: all 650 mother orbits, 627 first separators, 21 final trees (194 nodes,121 integer leaves,max33 sites), both last mother prices with 14 and 88 negative words, all 102 anchored spectra strictly certified.
