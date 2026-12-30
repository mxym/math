# Twelve odd sites: the whole seven-positive square layer is empty in L+226

Zhang, Yongxian

Take a rank-38 L+226 palette and a physical square with one genuine one-negative-cap 226 field in each of its four directions. Let W be their sum minus the sum of the four corner station fields. **If W has twelve odd coordinates, it has at most six positive ones.** The [previous theorem](https://github.com/mxym/math/commit/16c9f08cac0b8f9383877cc114f8f75945c2aa3a) excludes eight or more; this supplement excludes all seven, including cases with two poles. It says nothing about whether a smaller positive count is realized.

Use the exact corner/wing/leaf/far charts from the previous proof. Each wing has 10 tips, masks omit the opposite mother, and the three eligible mother bits have fixed counts 4,5,5. With p positives and m odd coordinates there, its triple-mask count is 2+p−m/2. Its odd mask multiplicities determine the remaining one-bit multiplicities. The twelve-word theorem gives m=0,2,4,6 and rules out far four-bit sites. Each of the 51 far sites is empty, a one-bit singleton, a two-bit double or a three-bit pole. Every bit occurs five times in total on the far part.

For t=7 let f be the far odd count and r the far pole count. The two opposite-pair overlap budgets give 2t+f+2r≤20 and 0≤r≤f; f is even. Enumerate every unordered list of r missing colors for the three-bit poles, **with repetitions allowed initially**, and all six far double multiplicities. If z_b of those pole masks contain the bit pair b, the true far pair-overlap is its double multiplicity plus z_b, not just its double multiplicity. Every opposite pair has far overlap at most one and combined two-wing/far overlap in 3..6. For an adjacent pair with wing overlaps u,v and far overlap k, require k≤3, |u−v|≤1, u+v+k≤10 and, if k=3, min(u,v)≥3. These are the [previously proved individual two-mother restrictions](https://github.com/mxym/math/commit/3270ec264a2f896fa33d2efd56ef602a4d043086); they are independent of the size of the odd word. The number of far singleton bits of each color is what remains of that color's quota five. In particular twice the number of doubles is 20−f−2r. The enumeration quotients only the four simultaneous wing/bit labels by square dihedral symmetry, and can retain redundant far assignments.

The entire domain, indexed by (r,f), is:

| r | f | candidates | contradictions from an integral eight-field combination | further contradictions after one station | require the three-station check |
|---:|---:|---:|---:|---:|---:|
| 0 | 0 | 451 | 400 | 39 | 12 |
| 0 | 2 | 726 | 651 | 60 | 15 |
| 0 | 4 | 93 | 83 | 7 | 3 |
| 1 | 2 | 223 | 209 | 14 | 0 |
| 1 | 4 | 28 | 28 | 0 | 0 |
| 2 | 2 | 6 | 4 | 2 | 0 |

Here a field is an integer sum of the four actual corner station fields and four actual mothers. Direct witnesses and one-site shifts use exactly the preceding eight-positive paper's calculation, not its special one-pole neighbor count. Each role has nonzero population before its station is used. The [palette's raw short-shell exclusions](https://github.com/mxym/math/commit/b52e8baa97484570ccb93c3da1faa7c9deccb474), in particular the simultaneous absence of genuine 121 and 026 for raw neutral norm 26, apply. The witness directions are merely tried, not assumed to suffice.

For the last 30 candidates use the byte-identical [three-station integer checker](https://github.com/mxym/math/commit/fd9512cd454e4a7ce7000ad484126920544dc684). Its input is just the original eight-field Gram and the list of joint eight-coordinate types with multiplicities; it does not use the ten-site support size or the 34-site solver of that source. To make the transfer of its physical assumptions explicit: the eight first types are the four corners and four leaves; all leaves see only W-zero sites; a negative far site is isolated within its mother's negative shore, as is a negative in its mother's own zero-cap wing. The only conditional test about independence of all doubles is guarded by t=2 and is **not** run here (t=7). Two true distinct stations may carry equal types only when the type occurs at least twice. The checker rules out edge states by translating integer fields by zero, one, two or three actual station fields. Tests using a residual norm vs mass subtract each distinct known pivot just once. The triangle masks also obey exact pair codegrees and residual neighbor-feature sums. Every impossibility from a projected interval follows by bounding the sum over the remaining multiplicities independently; this relaxation need never construct a graph. No other t-specific geometric input is required. All 30 give two immediately empty pair domains or 28 contradictory after the three-station propagation, with no survivor.

**Replay.** Place the four files together and run `python3 -IB verify.py` with a C++17 compiler. It regenerates the wing, matched pair and pole multiplicity domains, computes every integer product from multiplicities, checks all remaining charts in a temporary build, and refuses any survival. Expected total: 1527 charts = 1375 + 122 + 30, 30 = 2 + 28, zero open. These are chart counts, not numbers of physical squares.
