# Terminal six-type face: global lower-tail envelope

Zhang, Yongxian

Combining the already certified Q≤4 and Q=4,T=E=0 slice with the 25 exact records and the [prior Q=4 slice](../2026-12-22-last-six-Q4-refinement/README.md) gives
\[
                         99{,}291\le G_{337}\le100{,}367 .
\]
This is a terminal six-type rank-38 **necessary** interval. No existence or nonexistence assertion outside this interval is made for other rank-38 supports. The only new marked resources are the strengthened Q5 partially paired D0 price and its special third-line extension below; all positive-T branches use the older Q5/Q4 price.

The lower-tail certificate checks H=0. For Q=0,1,2,3 it covers each of E=T=0 and E=0,T≥1; the E=0 affine package gives the harmless outer bounds on T used in the latter case. The older all-E ledger restricts positive even E to 2 or 4 and E≤T≤5. E=2 is globally impossible for Q=0 or Q=3; for Q=1,2 the supplied min/max certificates hold over the full real window 2≤T≤5, without fixing its integer value. E=4 is impossible for Q=0,1,2, while the prior positive-E ledger already precludes E=4 with Q≥3. The Q=4 existing interval is 99,557–99,966, strictly inside the displayed global interval. Previously published H≥1 and Q≥5 exclusions complete the other sides of the coverage.

## Exact two-flag price on a usable mark

The Q5 private-mask proof associates to each unordered companion pair a profile \((b,p_1,u)\) and guarantees at least \(\max(0,6-2b)\) marks of type rho: the source has its two same-side private pairs matched and at least one opposite group matched. For an ordinary nonusable rho mark, the Q5 proof provides a true nonsaturated good-edge reverse, paying one oriented marked flag, on the selected orientation or its unmarked opposite orientation. For a usable rho mark, both sides are matched; use the earlier direct usable payment giving two true nonsaturated good-edge flags: for e=4 both private reverses, and for e=5 the fifth edge and at least one private reverse. These two flags are at different marked edges in the same orientation. The only payments reversing on the unmarked opposite orientation were made for a nonusable rho mark, and that opposite orientation cannot carry another one-sided mark by the 15-site theorem. Thus all these charges are distinct as (236 field, marked edge); one application of the inverse \(f=D_e-g\) identifies the paying orientation. This does not assert that the resulting unmarked 236 fields are distinct.

Writing \(w_\rho=\sum_i\max(0,6-2b_i)m_i\) for the explicit per-mask lower bound, the shared bill pays at least \(w_\rho+u\) actual nonsaturated flags and gives the separate inequalities
\[
 n-S-3Z\ge w_\rho+u,
 \qquad R_{\rm good}\ge3s+w_\rho+u.
\]
The first charges a true matching field with k≤2 by no more than k≤2(3−k)=n_g−1 and removes the three unused isolate units of the genuine positive-P3 field. The second counts the same flags among the good edges disjoint from the 3s saturated flags, not as a second additional resource. No private/fifth weighted co-use (two units for a single inverse field) is invoked in this new debit.

## One extra flag from unequal missing indices

On the profile (2,2,0), one private pair is unmatched in each deck and their indices differ. Its third direction therefore has exactly one paired private edge on each sign and no one-sided mark. Both paired edges are isolated by the attached pointwise common-neighbor lemma (the lemma does not require their companion edges to be paired). Either private reversal is already nonsaturated, or a saturated private reversal leaves an opposite edge entirely inside the seven-set; the attached short-shell argument makes it isolated and yields a nonsaturated reverse there. The directed 028 field and its marked edge are recoverable. The opposite pair of oriented 028 fields admits at most one such third-line position: two different rooted paths would exhaust four of the available five edges, so the sole isolated private edge would need its unique cap in both of the disjoint opposite root paths. A previously paid one-sided or usable marking is excluded in either sign because it would require two isolated private edges besides the two distinct whole P3s. The same-path case is ruled out by the already unique reflected 339 sum. Thus add \(m_{(2,2,0)}\) to the right-hand demand of each displayed bill. This final price is used only in the upper certificate for Q=1,T=E=0. See [the third-line proof](m4-third-line.md) for all details.

## Reproduction and scope

Use the six pinned public input files in the same order as the Q4 verifier. The seven files are H0-low-tail-envelope-part1.json.gz through H0-low-tail-envelope-part7.json.gz. Keep them as seven separate gzip files. The verifier uses original 156, 162 and 165 coordinates and Python's standard library only. It forbids the old numerical G337 cutoff as a certificate row. Cases labeled T=-1 mean an interval with the stated T lower/upper rows, not a negative count. All output bounds round by the exact integer verification inequalities, never by a solver tolerance. This package does not count solutions to the necessary moment cone as realizations.

| Part | Gzip bytes | SHA-256 |
|---|---:|---|
| 1 | 24882 | `79f5ecb80ea957cde4a35cd6a3bed2107684225b67cf8452cf021d487ead94dd` |
| 2 | 28152 | `47efedef9ab76212e91525a0d4b207ffed0d18e8127e5025b4f0097f3df9c820` |
| 3 | 25971 | `ccc41bcfdfafc76b5344aed5ea48db3f91060ae0cd6e7eb0fc7454f7bea7ac4b` |
| 4 | 24928 | `1f6427379db1f89a02cd89dc067f1f93abfc9058b30f90660d9276a3afb3c029` |
| 5 | 20930 | `70b5c9f950e3e463a0609b52d1d33d2c6699ac3ea9d2e0e749a8337da9678f41` |
| 6 | 22065 | `e993935360807c44daca2f02add91b899310524ca3b73ca7a42844aecf5874e3` |
| 7 | 22062 | `17326e818f4419d1605f6e5aaa0375dff3b15b5d4a17147d9b066095dbbf74c1` |
