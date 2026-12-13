# Simultaneous phases reduce the common-point profiles to one potentially full 15-direction

Author: Zhang, Yongxian.

## Setting

Use the precise common-point branch of mxym/math 651c016bef8f82ce820c6bd5ae49490380fa7a41. Namely X is a 118-cap of PG(6,3) with hyperplane maximum ≤46, four-space maximum ≤19, all true 19-pencils of widths 46,43,43,43, and at most eight points in each solid inside any section of width ≥45. The ambient Gram is aaᵀ+bbᵀ for distinct actual points. The 45-section G is of rank-one type and b is its common 18-cut point. Use G as infinity, a as origin, and project the remaining 72 exterior labels modulo b. For each projective quotient normal p retain its cut size h in G and the three external counts nᵢ. Write ρ=(24−nᵢ)/3 modulo three, independently of i, and e=Σᵢ(nᵢ−24)²/54. We use the integer triple table and Σ_p e=76 of b54c9edf5eb18c0560638f8fa52ccd8624f10833.

For each of the two orbits in 651c016b the preceding filter left 132 profiles with a forced full direction and 11 with no possible full direction. The present test **rejects 88 of the 132 per orbit**. It leaves 44 per orbit with exactly one potentially full direction among the 15-cuts, and no potentially full 9-direction. The 11 no46 profiles per orbit are left untouched and can be discarded here **only** if we additionally know that some hyperplane of X has size 46. No retained energy list certifies a lift or even a globally consistent phase choice. No change to the global cap bound is claimed.

## Phase rules

Put Y=X∖{a}. Each 19-cut of X contains a,b by the ambient Gram and pencil balance. Hence every four-space of Y has width ≤18. A hyperplane through b has X-width congruent to 1 minus the indicator that a is absent, so after deletion its Y-width is a multiple of three and ≤45. For each of the three phases let

    dᵢ=(45−h−nᵢ)/3.

Full means dᵢ=0. Take any projective line of four quotient normals. For a common affine cell (i,j) the actual four phases are i,j,i+j,i−j in suitable orientations. The corresponding ambient four-space K contains b (all four normals annihilate b). The four hyperplanes through it have widths 45−3d in Y, so their sum 117+3|Y∩K| gives

    |Y∩K| = 21−Σd ≤ 18.

If a member is full its 45 points in Y satisfy the solid bound by inheritance and the Hill containment input of 651c016b. Moreover, by the independently checked zero-residue conclusion for full members of that note, every such K has size divisible by three in Y. The two spectra of 1d44672d654a9d98e9f58776f1d36d38206d8190 and the presence of b allow only 18,15,9. Thus Σd is then 3,6 or 12.

When one member is full and K has size 18, no other is full: apply the two-bank theorem of 2db5593d4e13f0815ca68272076e45c6ec20d687 directly to **Y**. Two 45-sections on the true 18-cut of Y would require 117−18−27−27=45 points on the two other rays, exceeding 42. This holds whether or not K had size 19 before deletion. All three remaining hyperplanes contain b, have widths at most 42 and sum to 117+3·18−45=126, so they all have size 42. The only allowed deficit pattern for a cell of size 18 having a full member is therefore a permutation of (0,1,1,1).

The program tabulates these necessary rules for **all nine cells at once** on each tested line. For a specified order of the four directions, scale representatives of the first two so that the third is their sum; then the fourth is proportional to their difference. This only rescales phases. All ordered count triples satisfying the stated size, residue and mod-nine bounds are tried for each direction, including both orders of the nonzero phases. The output table drops the phases only after testing all nine cells: it keeps a list of possible energy tuples, with counts of input choices. The same direction has the same energy on every line; requiring that does not permit discarding a genuine set of phases. Conversely, we do not impose all global phase-consistency conditions.

## The three eliminations

Abbreviate the (h,ρ) pairs by

    W=(18,0), A=(15,1), N=(15,0), B=(15,2),
    D=(9,0), J=(9,1), Z=(9,2).

A is a forced full direction. Its triples are 21,21,30 (one full phase, e=1) and 12,30,30 (two full phases, e=4). All line indices are zero-based in the sorted projective lines of fourier.py; the certificate files list the actual indices for every covered row.

1. **Nine or thirteen A (44+22 profiles per orbit).** Each has a line with A,A,N,W. Take a full phase at each of the two independent A directions. The other two phases are then fixed by the same cell, but N and W have constant counts 24. The resulting deficits 0,0,2,1 violate the preceding rule. In orbit 6107236932 examples are profile 709080 on line 13 (00001,10000,10001,10002) and profile 3260230 on line 158 (00100,01001,01101,01201).
2. **Twelve A (11 profiles per orbit).** There are 54 B, ten D and one Z. Nine lines with four A each use every A exactly three times. In the table on each such line at least one A has two full phases; hence at least three distinct A have energy four. The energy starts at 12+54+1=67 and the three increments of three exhaust 76. Exactly three A can have energy four and the Z must have energy one. Four further lines of type A,A,A,Z partition the twelve A. Each of these with Z-energy one needs an A of energy four by the nine-cell table. The four distinct requirements contradict the bound of three.
3. **Four A (11 profiles per orbit).** There are 46 B, 16 N, nine D and two J. The four A form a line. Its table gives either one or four A of energy four. Both J occur on lines A,J,N,N forcing energy four each. For each fixed assignment from the four-A table start every D with energies {0,3,9}. For every line A,D,W,W and A,D,B,W intersect the list of its actual D with the choices allowed by its actual A energy. The first table allows only 0 or 9 for D. The second allows only 3 or 9, and only 9 when the A has energy four. In each row the remaining product gives no choice with 46+8+Σ_A e+Σ_D e=76. The script checks the product explicitly; different incidences of a given D are not different variables.

## Surviving energy lists

With a single A the remaining types are 43 B, 22 N, nine D, two J and the 44 W. In particular there is no Z and no 9-direction can be full. Fix the energy of the unique A to 1 or 4. The 40 lines through it partition the other 120 directions in triples. Take all energy tuples allowed by these line tables with that fixed A energy, retaining total energy 76. This is a relaxation: the same energy must hold globally, but full phase positions have not been chosen globally. All passing lists are kept.

| Orbit | Profiles with 1,4,12,111 lists respectively | Total lists | A energy 1 / 4 |
|---:|---|---:|---:|
| 6107236932 | 16,24,4,0 | 160 | 160 / 0 |
| 6912543368 | 16,16,8,4 | 620 | 600 / 20 |

## Reproduction

The two input JSON files and their indexing scripts are byte-identical to 651c016b. Their original generation need not be repeated for this step. Each sync-*.json contains [rejections, retained]. A rejection is the profile index, number of A, and the line lists in the order used above. A retained item is [profile index, A coordinate index, energy lists] using the same 77-coordinate order as the input. The 11 untouched no46 rows per orbit remain in the original JSON files.

    sha256sum -c SHA256SUMS
    python3 -B -S sync.py > replay && cmp replay sync.log
    sha256sum -c SHA256SUMS

Use Python 3.10+ with assertions. The generator recreates the sync-*.json files.
