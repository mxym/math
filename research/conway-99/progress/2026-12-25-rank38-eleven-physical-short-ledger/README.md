# True short 337 pairs after removing the terminal-five native 028s and the high-site classes

Zhang, Yongxian

On the rank-38 palette with **precisely 016,020,121,125,127,226,337**, let S=0 or 1 distinguish the absent/present exceptional nonstation native 123. Let N count actual unordered 337 pairs sharing both positive sites and exchanging at most 18 negatives. These are graph-wide distinct pairs, not source or axis counts. The [new all-four-entry component theorem](https://github.com/mxym/math/commit/a50b041aa7a2253bdd49ec5bc718e6e24c953869) gives 8N at least J=11B−835758, B the graph-wide naturally oriented true337 count. At B at least 96443/97054 this demands N at least 28140/28980. The even stronger actual-bad-hat version has zero extra term on this palette because genuine 026 is absent.

The previously established classes A (adjacent H3–H2), C (the particular nonadjacent double-H3 class with both highs seeing both positive roots), r7 (all radius seven) and double-blind r10 are the same as in the [previous component-aware exact ledger](https://github.com/mxym/math/commit/fb8101235058b8c5a7065a775de924c42d05846a). F is the [terminal native 028 class](https://github.com/mxym/math/commit/1c13ad3f17d643a538fe7e2dc7b122cc7f23083f): an actual radius-14 difference that is native signed-unit and has five edges per shore, regardless of how many roots use it. The following rows are separate complements. Entries with F count objects outside the entire physical F class, not an independently optimized new budget at each root.

| Removed actual classes | True pairs remaining, S=0 | True pairs remaining, S=1 |
|---|---:|---:|
| A and r7 | 20,639 | 23,995 |
| A, r7 and F | 19,709 | 23,092 |
| A, r7 and double-blind r10 | 14,310 | 17,679 |
| A, r7, double-blind r10 and F | 13,381 | 16,776 |
| A and C | 6,174 | 7,894 |
| A, C and F | 5,242 | 6,990 |

**Pricing.** Write d=G014/2 for the real Fano count and U=C028/2−6S+E for the actual **unit native** 028 axis count (E the station adjacency indicator, zero here). The physical bounds are A≤30L22, r7≤126d, double-blind r10≤L20, and F≤2U. Independently F≤fmax=932/904 on S=0/1. A may not be replaced by the whole population at radius 11. Deduct the named costs from J before pricing: in each S model minimize J−240L22−1008d, and in the double-blind row subtract 8L20 as well. Repeat both objectives without/with the additional 16U. These eight original-coordinate certificates give the first four lines after division by eight and integer ceiling. For example the two different budgets in the first row do not come from subtracting an independent maximum A or F from a separately minimized B.

**Root packing for C.** For n outside A and C, the previously proved physical packing recurrence D gives 2n+D(n)≥2(N−33L22). Two more objectives in each S model price (J−264L22)/8 and (J−264L22−16U)/8. The ceilings are 19635 and 18706 for S=0 and 23324 and 22421 for S=1. Thus the first inequality requires D(n)+2n≥39270 or 46648. For x outside A,C,F, put f=|F|, so n=x+f: the radius-14 class F is disjoint from these radius-11 classes. Monotonicity and f≤fmax give D(x+fmax)+2x≥2 ceil(min (J/8−33L22−2U)); use also the unrefined n ceiling at x+fmax. The integer lower cutoffs for x+fmax are therefore determined by thresholds max(19635,18706+932)=19638 or max(23324,22421+904)=23325. Full root DP with L22≤334/223 gives the last two rows. This use of fmax is only in the argument of the monotone root packing (and to recover x); the actual joint objective still uses the same graph's U. The quantities are necessary lower bounds, not evidence of saturation or a contradiction.

**Other palettes.** The full fourth branch (neither true 018 nor true 026) without true 121 gives B≥89493 by the [whole-fourth price](https://github.com/mxym/math/commit/65a7e60992e8da1d7d4c689b0b386575aa04c637), hence N≥18584. Without the no121 restriction, B≥75649 makes J negative; there is no new positive bound from J alone at that end. Nothing transfers these seven-marker six-class complement numbers to the other three entries, and this package closes no whole branch.

Replay with the **same nine public inputs** as in the preceding component-aware exact ledger:

    python -I verify.py ATLAS_DIR BASE_PY GEOMETRY_TAR_GZ STOCK_VERIFY_PY PHYSICAL_DOMAIN FLINT_PY TWO_SPHERES FAR_TRIANGLE ONE_FANO_NET
    python -I rootbudget.py

All twelve original 221-coordinate witnesses are rational; each involves only physical equality/inequality rows reconstituted by the checker. The pricing solver is not needed for replay.
