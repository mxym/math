# Any cap of 119 points in PG(6,3) must contain nine points in a solid

Author: Zhang, Yongxian.

**Conditional reduction.** Suppose a cap C of 119 points has at most eight points on each projective 3-space (solid). We derive a contradiction. This is **not** a proof that a 119-cap is impossible: the case of a solid with at least nine remains separate. The earlier no-nine-solid result for **120** points does not imply the hypothesis here and is not used.

Write J, K and H for the intersections with projective spaces of dimensions 3, 4 and 5 respectively; use subscripts or numbers to indicate their true cardinalities. Let h denote the maximum H size. The four H through a given K partition the cap away from K and hence have total width **119+3|K|**. The thirteen K through a given J similarly total **119+12|J|**. These identities, rather than the size-120 targets, are used below.

## Reproduce and trace the inputs

Use Linux x86-64 with POPCNT, a GNU C++17 toolchain and executable memfd support, and CPython 3.10+ without optimization. From the extracted directory run

    sha256sum -c SHA256SUMS
    python3 -B -S -u verify.py

This checks 21 original archives and all 237 enclosed objects and executes their indicated commands in fresh directories. It is a mixture of short source/receipt checks and live enumerations, **not** a fresh execution of every historical native run. The full new H47/H48 calculation is always run. For the additional long reruns provided by the new modules use `--full-new`. To examine or rerun individual components use `python3 -B -S -u verify.py --unpack parts` with a **new** directory. Each component's own README gives its scope and command lines; its ordinary entry arguments are listed in components.json relative to that component. In particular low119 takes `../low17 ../maximum45` and h44119 takes `../h44work ../low17`.

Seven of the enclosed archives are exact prior modules from the upper-119 proof in mxym/math at commit `7e8547b4e749a5557d1a1871fa0cc9df7fe424bf`: commoncut, low17, h44work, maximum45, cover45, hillcuts, h47cap. Their earlier **ambient** exclusions are not premises. The original six local classifier files are external, pinned individually by Git blob and SHA-256 in commoncut/SOURCES.txt at commit `07dc074b789d13097bab0d65018b26384de89f11`. See commoncut/README.md for paths, commands including the full Gamma interval 1–16570, and terminal records. These historical computations remain distinct from the present replays. All fourteen other archives concern this reduction at size 119 or purely local supporting geometry.

## 1. Fixed geometry, before any restriction on h

From commoncut use the local seven 18-cut frames, the fourteen physical transfers through 19 and 20, and the fixed single-bank classifiers. In particular K≤20. In an intact Delta 20-cut chart, widths starting at 43 have their exterior inside a signed translate of the same 36-label parent. In Gamma the threshold is 44. In a 19-cut chart the threshold is 44 with no 20-cut in that H. No statement about the old numerical width sum is needed. The saturation check cover45 uses maximum45's **one-section** lists only. If an H of width ≥46 had no K≥19, taking 45 of its points would yield a saturated 18-cut through any extra point in that H, a contradiction. Thus hillcuts supplies local containment in the explicit Hill 56-cap for such H and at least four intact Delta 20-cuts when H has width ≥49.

The component hill44 strengthens this to local containment of **every** H of width ≥44. It uses only the local single-section lists in h44work and low17 for the lower cases. It also checks uniqueness of the completion inside each 4-space after one, two or three deletions of a 20-cut. Thus two Hill parents over a common cut of size 17,18,19 have the same full set of twenty directions there. Apply the fixed intact classifier inside a completed member, not by adjoining a point to C. This supplies the shared parent coordinates in the later mixed arguments and prevents a circular use of an ambient no-20 hypothesis.

Use signed119 for the new three- and four-bank obstructions at size 119. These account for actual signs, shifts and quota orders. In particular in an intact 20-cut pencil at most two members reach the appropriate threshold. The same holds at a 19-cut for width 44 when its local chart hypotheses hold.

## 2. No maximum above 48

We know h≤56 from §1. The following cases require no assumption of prior exclusion of lower widths.

* **49,…,52.** The component one20 (using the numeric tests of intact119, not its h-dependent conclusion) gives at most one large member through each intact 20-cut, at thresholds 43 in Delta and 44 in Gamma, **without** assuming h≤48. A largest H in the stated range contains an intact Delta cut; its pencil needs total 179 but could have at most 52+3·42=178.
* **55,56.** The dual counts in upper56 use the actual exterior masses 64 and 63, respectively. For 55 the energy lower bound is 9632 against an upper bound 8588; for 56 it is 9639 against 4284. The punctured direction is never counted as an actual point. Only the coordinate and simultaneous-loss arguments of this component are used by the two following widths.
* **54.** In upper54 the 65 actual exterior points are corrected to a 66-element multiset for the moment calculations only. The resulting two-sector and quotient bounds give 9620≤E≤9187 on the actual exterior.
* **53.** Use energy53 with hill44 and one20. All intact Delta cuts have 22,22,22 exterior counts and the Gamma cuts are forced balanced as well. For each of the one-, two- and three-puncture cases the mixed tests exclude a companion ≥44. All 27,720 missing triples enter the rank and incidence computation; the projective dual energy satisfies 9603≤E≤8604.

## 3. After h≤48

The intact119 calculation now excludes K20. Equivalently, with one20 a K20 could have total width at most 48+3·43=177<179. The 19-cut chart in §1 therefore applies everywhere. Suppose two widths ≥44 through a K19 are 55−r and 55−s, with r,s between 7 and 11. By signed119 the remaining two shores have at most 24 points each. They need total 28+r+s, so b=r+s≤20 and each needs at least 4+b. Use:

* **b=14,…,17:** pun17-solved, using the difference bound and a separate matching on the 56 loss indices. The 27 Delta difference suspects are **not** presumed empty: their maximum depth of seven suffices in the sum calculation.
* **b=18,…,20 except (10,10):** puncture46, retaining both orders of the deletion quotas, in particular (9,11).
* **(10,10):** d19 and g19, since the difference shore necessarily needs 24 labels.

Thus at most one width ≥44 occurs through every K19. Its pencil total is **176**. A width 44,45 or 46 through it would give at most 46+3·43=175. Hence H46 is impossible by saturation, and H44 and H45 can have no K19. Through any K19 in an H47 the other widths must be 43,43,43; in an H48 they must be 43,43,42.

## 4. All remaining maximum widths

* **47,48.** Use balance119. The local unmarked 47-section atlas from h47cap is used only as a geometric list up to projective maps, not as a statement about its old joint searches. K18 tests take all seven frames in actual common coordinates. For width 48 one point with multiplicity corrects the 71 exterior points to 72 on all K19 simultaneously; for 47 the 72 points are already genuine. After the K18 restrictions the even lift immediately contradicts H48. The odd lift at H47 uses the nonradical K17 normals and four further physical K17 checks, after which its even lift is contradictory too. The central argument is a last-column pivot in a system of 111 even monomials with a prescribed constant target, not a claim that a matrix of column rank 111 alone would be inconsistent.
* **45.** All K≤18 by §3; use the second part of low119. It uses new size-119 quotas and a single corrected centroid, with all 39,274 ordered leading-bank pairs tested and none feasible.
* **At most 44.** The first part of low119 forces h≥44 and, at equality, a K≥18. By §3 a true K18 is then necessary. The component h44119 rules it out, using all seven physical frames and the actual remaining total 49 when the leading pair is 44,44, as well as the distinct single-large alternative.

This exhausts the maxima under the solid hypothesis. Therefore any 119-cap contains at least nine points in some solid. No other hypothesis on larger solid sections is addressed here.
