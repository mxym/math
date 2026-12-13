# Three exclusions on a punctured Hill pencil at size 118

Author: Zhang, Yongxian.

## Local claim

In either fixed Hill chart Δ or Γ, remove one of its twenty reference directions. On transverse vectors e, f, e+f, e−f use the banks A ∖ R, A ∖ S, C, D respectively, where A is the same 36-parent in the chosen coordinates. No cap has any of the following parameters, including either order of the deletion quotas:

| Deletion quotas | C size | D size |
|:---|---:|---:|
| 9+9 | 24 | 21 |
| 9+10 | 24 | 22 |
| 10+10 | 24 | 23 |

No classification of C or D as subsets of signed parents is required. This is a four-bank obstruction: it does not deny the existence of a difference bank alone, or of individual smaller sections in PG(5,3). In particular the first inconclusive prefix of the initial search has a real local 40-cap witness.

## Conditional consequence

Apply the six-spectrum statement at mxym/math c1cca1edf560da89e161c2891263e87070e6de32 under its assumptions: a 118-cap, no four-space with at least nineteen points through a solid with nine or more points, maximum hyperplane width at most 46, and every member of width at least 45 internally free of nine-point solids. Its stated prerequisites exclude twenty-point or larger four-spaces. In a pencil on a nineteen-point four-space the four widths sum to 175. The earlier reduction supplies a simultaneous signed chart for the two members of widths at least 45 when such a pair exists. In the three remaining such cases the twenty-four labels must be on **the sum ray**, not merely on one of the two remaining rays. The local table now excludes the three sorted patterns 46,46,43,40; 46,45,43,41; and 45,45,43,42. The only patterns left under these hypotheses are

    46,44,43,42;     45,44,43,43;     46,43,43,43.

Thus no such pencil has two members of width at least 45. No absence of the width-44 marked case or of any of the three displayed patterns is asserted. There is **no new unconditional overall upper bound** in this packet.

## How the finite proof is organized

1. Use the projection and small-loss count at mxym/math 4be4e45cd7e90229f7bb8186711aa6223157997c. Its size-21 conclusion concerns exactly the 9+9 aligned configuration, not all shifts. Its d≤3 raw capacity count excludes these losses for sizes 22 and 23 even without the more restrictive hypotheses used for the sharper sign-lift bounds there. Here d=21−|D∩Ω|, where Ω consists of the two signs of the twenty reference directions. Then read mixed-45/README.md: it excludes d=4,5 in the three configurations. This leaves at most fifteen labels on Ω. The included mixed-45 directory retains the original separate logs and manifests.
2. GEOMETRY.md gives the fixed canonical search, old-label bounds, true matching checks, and saturated-board logic. In particular the saturation test is never used at m=19 merely because one split totals nineteen: it requires m=20 since a budget of twenty could still be available. The unknown missing direction may pardon one entire direction class in any proposed matching among C labels.
3. TAIL.md adds the full-cover fallback precisely at the former inconclusive return. The earlier failed range d-3-18.log is retained as an audit record, **not** part of the successful coverage. Here letters d and g in filenames stand for Δ and Γ, and dt means Δ with the additional cover fallback. The loss variable d is different from a native recursion depth, which counts extras (i.e. the nonzero difference labels of A−A). In Γ the two center labels are outside Ω yet are counted among the old labels in the native traversal; their separate allowance is justified in GEOMETRY.md.

## Terminal inventory

| Chart | Disjoint successful intervals, inclusive | Visited prefixes | Candidate tests | Mixed-board calls | Full-cover tails |
|:---|:---|---:|---:|---:|---:|
| Δ | d: 1, 2; dt: 3–18, 19–45, 46–80, 81–145 | 111,330,607 | 513,829,222 | 37 | 8 |
| Γ | g: 1–8, 9–10, 11–29 | 27,385,510 | 193,990,337 | 0 | 0 |

All nine processes ended with status zero. Of the 37 possible prefixes tested by the mixed C board, 29 failed it and the eight others were eliminated by the direct 10+10 cover fallback. All eight prefix lists are recorded verbatim in the TAIL rows. There are 1,981,761 completed covers summed over these prefixes, and even the **largest raw C list** after the direct forbidden-label unions has size 14, before using additional C-internal restrictions. Thus none of these eight would require a maximum-independent-set claim. For the first prefix 4,10,38,65,86,167, the independent Python procedure generates 265,906 lists including repetitions on the original interpreter, giving 180,856 distinct full covers and the same maximum of 14. The number with repetitions is an implementation detail of row tie order. Its positive local witness has missing direction label 13, plus the fifteen old signed labels specified in first.py. It passes the cap test and the local four-space and solid restrictions, but the C obstruction prevents the required four-bank realization.

Each successful receipt contains the literal command, both file hashes, the digest of the generated chart data (including group actions, rank table, directions, edge lists and pinning data), seed indices and ordered first-pair labels, and a verified process exit. SOURCES fixes the original source and proof, TAIL-SOURCES the additional version, and LOGS all original logs including the failed attempt. No generated charts, binaries or private data are needed.

Each END row gives the seed's prefix and next-candidate counts, with zero unresolved. BIN reports prefix counts by depth for matching sizes 17 through 20 only. SAT counts the bitset tests, those leaving at least 24 raw positions, and those reaching the end of the conflict scan unpruned (it does not count the early favorable shortcut above 46 in that last field). The bitset test is also called on the direct tail covers. GATES counts entries to the mixed test, survivors of that test and individual cover-board matching calls. In the dt source a survivor of the mixed test must next pass the TAIL test before it is recorded as an unresolved configuration.

## Replay

Use CPython 3.10+ with assertions, GNU C++17, Linux x86-64 with POPCNT. From the extracted directory:

    sha256sum -c SHA256SUMS
    python3 -B -S -u verify.py
    python3 -B -S -u verify.py --geometry
    python3 -B -S -u verify.py --first
    python3 -B -S -u verify.py --full

Short mode reconciles receipts, exact domain coverage and the mixed-45 short checks. Geometry mode additionally reconstructs and covers all 20,301 and 19,900 unordered extra pairs with independently generated affine maps; it does not repeat the large traversal. First mode adds the separate Python full-cover check for the failed prefix and its true 40-point local witness. Full mode runs all nine successful processes from source serially and checks their complete output byte for byte, performs the geometry and independent first-prefix checks, and also reruns both mixed-45 jobs. It does not rerun the failed attempt. An individual seed interval can be replayed with the exact ARGV at the head of its receipt. For example:

    python3 -B -S -u dt.py 3 3

This reruns only Δ seed 3 and prints the corresponding TAIL result. The small-loss prerequisite from the independent directional-overlap publication, and the cited upstream global reductions, are external mathematical inputs, not counted as replays in this packet.
