# No vertex of exact type A in a Conway graph

**Local result.** Suppose a strongly regular graph with parameters $(99,14,1,2)$ exists. At a vertex take as axes its seven incident triangles. Join two axes when they occur in an induced three-by-three rook grid together. This entire seven-vertex clean graph cannot be isomorphic to
$$Q\cup\{05,16\},\qquad Q=\{02,03,04,12,13,14\}.$$
Assumptions about symmetry and the total number of grids are unnecessary. This statement does **not** exclude all copies of $K_{2,3}$ as subgraphs.

**Endpoint consequence.** At exactly 64 grids the [earlier integer certificate](https://github.com/mxym/math/tree/51594ab710313fe2087a0e9ad64685ff7c3ca684/research/conway-99) forces at least eight distinct vertices of exact type A or B. Thus at least eight must now have exact type B, namely $Q\cup\{05,56\}$ up to relabeling. This does not lower the global upper bound of 64 or decide existence.

## 1. Root of the verification chain

* [A.md](A.md) is the unchanged mathematical argument and control description from the initial tests. Sections 1–4 justify all reductions, section 5 gives live controls and section 6 describes the short run, not the full calculation. The full evidence is specified here. In particular no modular zero is interpreted as a proof either of rejection or of existence.
* The [earlier type D geometry](https://github.com/mxym/math/tree/c51cfc413047b689e8995078aeb3a781ee467591/research/conway-99) supplies the dirty-cell bound and base generator. We do not import its terminal enumeration over the extra cell W. The program [ad.py](ad.py) constructs [ad.dat](ad.dat) with all 172 base charts, zero based. Its mathematical orbit reduction and the input hashes are described in A.md §1.
* The frozen programs [A.cpp](A.cpp) and [finish.cpp](finish.cpp) implement respectively §§2–3 and §4. The outer manifest **A-FULL-SHA256SUMS** includes both, all logs, and the inner manifest **A-SHA256SUMS** of the original four intervals. The original eight charts were not counted again in the 23 additional intervals. Each added interval includes its own SHA-256 manifest, a JSON receipt including source and input hashes and the two process exit statuses, and the second program's empty stderr. The pilot intervals use their original inner manifest instead of per-block JSON. No timing is required as a proof input.
* [verify-all.py](verify-all.py) and [replay.py](replay.py) check the complete partition, chart order, counts, handoff row numbers, exits and hashes against [aggregate.txt](aggregate.txt). They audit receipts; they do not reconstruct the search just by reading them. For a complete rerun, use [rerun.py](rerun.py) with argument **all** as below.

**Two frozen-source details.** The first comment in finish.cpp says “33-site” from the preceding prototype. The code actually sets $n=29$, using sites 0–28 in both programs, with no W sites in the base. Also, in finish.cpp the variable ext uses $2-[\text{at least one visible parent}]$. For W the actual number of hidden parents is zero, not the one this expression gives. However its trace has only three or four sites, so $|S|+1-e(S)\le5<7$ and the test never removes such a trace. The other classes have at most one visible parent and use the literal number of hidden parents. A.cpp only tests $U,V$ traces there. The unchanged program hashes therefore represent the stated exclusions.

## 2. Coverage and attribution to the second stage

The following half-open intervals partition $[0,172)$ in order. In each interval $[a,b)$, the prefix **block-a** refers to the decimal value of $a$. The first program's stdout, stderr, exit code are respectively **.txt**, **.open**, **.exit**. The second reads precisely that **.open** file and the same **ad.dat**; its stdout and exit are **-check.txt** and **-check.exit**. The prefix **block-148** is one illustrative complete instance, not an extrapolation.

Exit 4 in the **first** column means unresolved work, passed on record by record. Exit 4 from the **second** program would indicate a cover and stop the argument. Every second-stage exit here is 0, including explicit empty lists. No jobs with a timeout or missing output contribute. The **Final** count is the number of joint assignments at the end of the positive-semidefiniteness stage (the exact place where A.cpp increments nthree). One assignment fixes a base chart, a signed triple of V blocks and a signed triple of U blocks, including all the recorded U–V matches. It has passed the join, the pair tests and the nine-row outward-rounded test after the eight V pivots. It is not a count of all raw joins. The next three columns are **mutually exclusive and exhaustive within Final**: success of fast7 rejects immediately under Fast; on every failure of fast7, including a singular modular inverse, rankM is called and either rank at least 15 rejects under Direct, or rank at most 14 goes to Open. Thus Final = Fast + Direct + Open chart by chart; there is no fourth class or sampling limit. “Open” counts the remaining individual assignments, not distinct graph isomorphism classes. The second program forgets hidden signs and previously chosen matches, so each impossibility is in a relaxation. Duplicate relaxations are harmless and are processed separately.

| Range | Exit 1/2 | Final | Fast | Direct | Open | DFS visits | Covers |
|:---|:---:|---:|---:|---:|---:|---:|---:|
| [0,4) | 0/0 | 0 | 0 | 0 | 0 | 0 | 0 |
| [4,11) | 0/0 | 0 | 0 | 0 | 0 | 0 | 0 |
| [11,18) | 0/0 | 0 | 0 | 0 | 0 | 0 | 0 |
| [18,19) | 0/0 | 429,075 | 429,075 | 0 | 0 | 0 | 0 |
| [19,26) | 0/0 | 4,944,965 | 4,930,377 | 14,588 | 0 | 0 | 0 |
| [26,33) | 0/0 | 5,175,741 | 5,159,771 | 15,970 | 0 | 0 | 0 |
| [33,40) | 0/0 | 4,750,092 | 4,739,910 | 10,182 | 0 | 0 | 0 |
| [40,47) | 4/0 | 17,369,176 | 17,274,832 | 94,340 | 4 | 13,243 | 0 |
| [47,54) | 4/0 | 19,322,894 | 19,209,550 | 113,343 | 1 | 1,828 | 0 |
| [54,61) | 4/0 | 10,776,498 | 10,741,765 | 34,721 | 12 | 32,226 | 0 |
| [61,68) | 4/0 | 1,880,528 | 1,863,899 | 16,602 | 27 | 34,006 | 0 |
| [68,75) | 4/0 | 1,643,608 | 1,627,705 | 15,888 | 15 | 34,591 | 0 |
| [75,82) | 4/0 | 1,220,540 | 1,207,930 | 12,512 | 98 | 187,528 | 0 |
| [82,89) | 0/0 | 193,284 | 193,284 | 0 | 0 | 0 | 0 |
| [89,96) | 0/0 | 63,077 | 63,073 | 4 | 0 | 0 | 0 |
| [96,104) | 0/0 | 4,892 | 4,892 | 0 | 0 | 0 | 0 |
| [104,106) | 0/0 | 0 | 0 | 0 | 0 | 0 | 0 |
| [106,113) | 0/0 | 1,354,380 | 1,354,368 | 12 | 0 | 0 | 0 |
| [113,120) | 0/0 | 2,348,172 | 2,348,163 | 9 | 0 | 0 | 0 |
| [120,127) | 0/0 | 1,771,213 | 1,771,210 | 3 | 0 | 0 | 0 |
| [127,134) | 0/0 | 37,349 | 37,349 | 0 | 0 | 0 | 0 |
| [134,141) | 0/0 | 531,852 | 531,848 | 4 | 0 | 0 | 0 |
| [141,148) | 4/0 | 2,041,099 | 2,040,880 | 187 | 32 | 27,599 | 0 |
| [148,149) | 4/0 | 1,065,194 | 1,065,032 | 100 | 62 | 249,739 | 0 |
| [149,156) | 4/0 | 9,755,786 | 9,755,177 | 508 | 101 | 317,667 | 0 |
| [156,164) | 4/0 | 22,386,752 | 22,386,528 | 212 | 12 | 70,451 | 0 |
| [164,172) | 4/0 | 38,591,402 | 38,590,420 | 732 | 250 | 10,171,067 | 0 |

All 172 initial blocks had positive pivots. Of **147,657,569** assignments at the modular stage, 147,327,038 were rejected by the fast test, 329,917 by direct rank (329,220 of rank 15 and 697 of rank 16), and **614** handed on. All 614 had initial support for the final cover search. It made 11,139,945 recursive visits, at most 364,633 for any one row, finding no cover. It follows by the necessary conditions and coverage in A.md that exact type A is impossible.

Independent of the modular implementation, [control.py](control.py) reconstructs the signed coordinates of every handoff and uses fraction-free elimination on the full 44-child integer matrix of A.md §5. The results are 612 positive semidefinite matrices of rank 30 and two of rank 29 (both at chart 79). In particular these cases cannot be discarded just by the full local Gram rank bound. The first program's residual ranks on them are 14 and 13 respectively. This coordinate check serves as a cross-check, not as a premise of rejection. The final cover search is necessary.

For the two rank-29 cases the complete signed coordinates are **lines 58 and 69** (one-based) of [block-75.open](block-75.open), decoded by A.md §4 and control.py. Their individual records in [block-75-check.txt](block-75-check.txt) read “chart 79 row 58 calls 165” and “chart 79 row 69 calls 140”. Both calls returned without a cover to the same uninterrupted loop, ending at 98 rows, 187,528 visits, no covers and [exit 0](block-75-check.exit). The overall peak occurs in [block-164-check.txt](block-164-check.txt) at chart 171 on rows 220, 222 and 226, with 364,633 visits each.

The 23 additional intervals recorded 960.983 CPU seconds for stage one and 22.850 for stage two in total on the originating machine. Of those, $[164,172)$ alone used 196.334 and 21.566 CPU seconds respectively, with 250 handoffs at charts 164, 168, 170 and 171. Chart 148 from the pilot is a short independent target with 62 handoffs. Chart 79, including the two lower-rank handoffs, is in $[75,82)$ (23.143 and 0.354 CPU seconds). These are timing observations, not limits.

## 3. Replay

Use a fresh copy of this directory. Python 3.10+ without optimization, GNU C++17 with assertions and the indicated arithmetic right shift, and GNU coreutils are sufficient.

~~~sh
set -eu
sha256sum -c --status A-FULL-SHA256SUMS
sha256sum -c --status A-SHA256SUMS
python3 -B -S verify-all.py > audit.new
cmp audit.new aggregate.txt
mkdir generated
(cd generated && python3 -B -S ../ad.py > gen.new)
cmp generated/gen.new generator.txt
cmp generated/ad.dat ad.dat
g++ -O3 -march=native -std=c++17 A.cpp -o A
g++ -O3 -march=native -std=c++17 finish.cpp -o finish
python3 -B -S rerun.py short
python3 -B -S rerun.py tails
cat block-*.open > all-open.new
python3 -B -S control.py all-open.new > ranks.new
cmp ranks.new all-ranks.txt
~~~

The short test repeats both stages of chart 148; “tails” repeats the entire second stage, including all empty inputs. The independent signed-coordinate check on all handoffs rebuilds the original integer Gram matrices without modular arithmetic. For the three 31-by-31 positive definite controls and their rank-30 replacements, see A.md §6.

For targeted independent runs after compilation, the first two commands below regenerate both stages of the interval containing chart 79, then both stages of the peak interval. If time is limited, the third and fourth commands inspect the signed rank-29 cases alone; **tails** above already repeats all peak cover searches.

~~~sh
python3 -B -S rerun.py 75
python3 -B -S rerun.py 164
sed -n '58p;69p' block-75.open > rank29.new
python3 -B -S control.py rank29.new
./finish rank29.new < ad.dat
~~~

For the whole domain (or replace “all” by one interval's left endpoint), after compilation run

~~~sh
python3 -B -S rerun.py all
~~~

This compares both programs' outputs and both exit receipts byte for byte for all 27 intervals, ignoring CPU timings.
