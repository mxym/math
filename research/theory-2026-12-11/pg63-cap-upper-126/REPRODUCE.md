# #090 upper126 fixed author manifest

This is the exclusion of every 127-cap in PG(6,3), hence a new **upper bound 126**, not an existence claim or an exact value. The fixed main proof and audit appendix are `README.md` and `2026-12-11-pg63-N127-upper126-audit-details.md`. The previously frozen upper127 proof (including its later v2 replay addendum) and the older upper128 snapshot are untouched. Complete author stage logs and selected independent review are distinct from a full second replay.

## Reproduction

Run the commands below in this directory, preserving all UTF-8 bytes and dated filenames. The included `2026-12-11-pg63-N128-delta-negative-r5-verify.py` (SHA256 `cc1fa69532a692d1bc5b4b6d78373118ae49d4b100c2bca355d6777cb9c63696`, fixed in the upper127 addendum) is used for the pure-negative tests. Python 3.10+ stdlib only; no solver/network or O-optimized Python. The embedded native helpers use GNU C++17 and Linux memfd, requiring GNU g++/ld, /proc, and popcount (tested x86-64). The optional shell-cwd test of the original legacy driver is not needed.
```sh
python3 2026-12-11-pg63-N127-verify-all.py --list
python3 2026-12-11-pg63-N127-verify-all.py --group foundation
python3 2026-12-11-pg63-N127-verify-all.py --group low
python3 2026-12-11-pg63-N127-verify-all.py --group high
```
No `--group` checks all new groups. Groups can be run separately; to run the most resource-intensive foundation stage in parallel, use the listed exact shard arguments 0–11,12–22,23–33 for `N127-J9-H46-pair-K19-verify.py --memfd`. The largest absolute-tail paired stage memoizes native bitsets with 25,201,664 distinct hole/size queries, so allocate a few GB per heavy job (avoid launching all memory-heavy jobs on a low-memory machine). At the author's rate the staged new checks took on the order of 20–45 minutes in parallel; differing single-core/memory throttling can change this. Whole driver not claimed to have run monolithically. All mathematical predicates have completed stage by stage. The final sources add asserted exact outcomes around the completed numerical search cores.

## Scope and actual author evidence

- No bad20 is exact on all seven older literal types at the new thresholds. Do not infer no10 from arithmetic: 127−10=117=13·9. The separately completed J10 test enumerates 5220 normalized affine 9-banks in ten genuine pointed charts; H46 actual tail counts 10800,120,60,0,60,60,0,0,0,0; 15,480 raw-reaching pairs, 13,391 distinct exact graph/size questions; zero. Only then reuse H48-through-J9’s complete-K19/J* lemma, with its own J* rather than original J.
- True K19/J9 pencil total184: two H47 require52 left with each≤28; after ruling those out, a genuine H46/H47 pair requires exactly (26,27) or inverse, while two genuine H46 need (27,27). Local H46 three residual widths 10/10/7, 10/9/8, 9/9/9 exhaust all cases. All34 pointed types and 56,936 real H46 tails (with conservative harmless extra local options) were considered; left orbits preserve the **same actual K**, all right tails are retained. Across 41 nonempty H46/H46 and H46/H47 pair portfolios, 73,267,459 raw-reaching pairs and 56,394,795 distinct graph/size queries summed across classes, zero. Biggest real library 17664 with 3072 left orbits. All three shards ended exit0. No quotient-cell or H47-only shortcut is used in this proof.
- Good K20 lower-size: true38 disjoint triples in both signed shift families (Δ 513×4, Γ 7839×4). Actual Γ19/H45 low theorem uses 98,876 actual B reps and 137,412,998 D leaves, zero aliens. Actual H48/H48 can be considered only when both other H sizes44; same pinned 12-tail Δ19 geometry gives both exact hole sizes (25,25) impossible.
- High growth: with h,c≥45 sharing true Δ20, actual required total (35+r+s). Padding only S enlarges the holes and does not raise the true requirement. (3,8) exact 66 orbits and 44,351 actual score ties, summed necessary clique covers≤41 versus actual threshold≥43. For r4 the true s4 case has seven ties, greedy max37<43, hence s≥5 and actual threshold≥44. Padded (4,7) 444 left orbits, 26,595,426 enumerated candidate leaves, 66,101 actual score ties, cover sum max42<44; native exit0. C++ `(1,10)` reproduced the older Python 115,205 ties and complete histogram as an exact regression. Both corrected pure-negative `r5` cases were freshly run: (5,5,22) 420,797 calls, (5,6,23) 1,154,757 calls, exit0. Scope and exact lower-r cases are in the proof and audit appendix. No speculative historical padding result is used.

## External geometric inputs and inherited local exact checks

Use the primary paper Barát–Edel–Hill–Storme, [*On complete caps in the projective geometries over F3. II. New improvements*](https://combinatorialpress.com/article/jcmcc/Volume%20049/vol-049-paper%202.pdf) and cited Hill–Jones 47/no19 result, at the same individual scopes set out in the fixed upper127 proof. This paper is not asserted to prove any full upper126 result. Reuse only independent *local* previous checks:
1. Old seven bad20 H48 shape counts, fixed pointed complete-K19 local obstruction and 34 pointed K19/J9 classes.
2. Local H46 no9/no19 theorem; Δ/G H47 over a weak no9/no20 19; H46 over those Δ/G K19; H45 over Δ19; ordinary no20/no9 H48 only twelve Δ19 tails.
3. Fixed Δ20 H44–47 and Γ20 H46/47 same-chart qualifications; older 25/26 and actual37 matchings, and the exact deletion≥27 certificates in the upper127 package. They are used only at their proved cut sizes. 
Their sources and SHA values remain the unchanged ones in the [corrected upper-127 replay manifest](https://github.com/mxym/math/blob/95a4944ff8d0de14fae8265a93cb39992516f864/research/theory-2026-12-11/pg63-cap-upper-127/REPRODUCE.md). Reproducing them from scratch is separate; the prior ambient value ≤127 is not an axiom.

## SHA-256 of the new UTF-8 files

Prefixes omitted below: `2026-12-11-pg63-N127-`.
```text
J10-H46-pair-verify.py 142bd87dc2d4486cbb6978b23accb7bc599f024d3ac983fea0e72f10c6ec8cbe
J9-H47-pair-K19-verify.py 10ca6bb98980a48f4c3362529d35c909f0994d831115c8f9975a5403d38f1e04
bad20-verify.py be5ef9d609ae41c356fa3a8b6a0e5b5a201226432688733cf4dd1fd4eb62049d
Delta-four-match38-verify.py dec41f160778623bf4b11d12f17cbb75a4fe0997811636c271ca004cde95e311
Gamma-four-match38-verify.py b953d22004e13ba7b3b5679f3e8c07e7bdfbaf433b4a1cd941d7127a0f270ed8
J9-H46-pair-K19-verify.py 5e0cf2faad97dc12faa0b4f76a321a736da50481030a130ef4031b5f5a40f397
Gamma19-H45-verify.py 72c886565cbc926060850118d1dea9b85221f905e3ee703eede1d81b8cd77f8c
H48-pair-K19-2525-verify.py f9ae04b4c3f11bba7c6ae4ce2efbb2002e70cdfdda15071f9f26397644265d3d
high-small-verify.py dfe5616fe9831cf1e9a6f44ec4bf3bed400bf8f4d0cacd8a8b7501db3cc3b6a4
high-r4-native-verify.py 21f827ddc0e98a8173fc6325e80d6012ad8a5fa34760aee94dd62dae25083407
2026-12-11-pg63-N127-author-runlog.txt d65769b2b5a626ac64b12315bd327e4554245fa45b7e717fc47e0c3426388077
verify-all.py 069254c93e47491d8f3e5368d0e3ad20bbff40ca7dcbb6003b4d6a71963820c7
```
