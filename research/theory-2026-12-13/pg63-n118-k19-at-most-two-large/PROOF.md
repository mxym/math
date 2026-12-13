# Three large members on a 19-cut cannot include a marked member, subject to local conditions

Author: Zhang, Yongxian.

Assume that no four-space of a 118-cap contains twenty or more cap points, that no four-space with at least nineteen points contains a solid with at least nine, and that every hyperplane of width at least 45 is internally free of nine-solids. A width-44 member is called marked if it contains a solid with nine points. On a 19-cut there cannot be three or more hyperplanes of width at least 44 including a marked member. The numerical matching proof is confined to triples with a marked member. It does not exclude the entire 19-cut case or give a new overall bound.

Read PUNCTURE.md for the physical inputs and coordinate changes, then GEOMETRY.md for the comparison and graph proof. The normalization source described as check.cpp in the original single-bank note is named normalize.cpp in this package and additionally exports the normalized frames. The geometric data, input digest and incidence order are unchanged. The diagnostic missing-direction pair count makes **no deletions**.

## Signed matching test

In each of the 69,982 normalized incidences let W be the 25 actual labels of the marked member B, and A the common 36-label model. B is chosen with smallest overlap amongst the marked members of the proposed triple, but we test every incidence independently and do not attempt to select a triple. The other two members must each have at least p(W) labels in one signed parent, by the two separate cases in GEOMETRY.md. No signed-parent hypothesis is imposed on B itself.

The projected placement of W is Z=(−1)^s W+t. For a row i and column j of the copies of A, set an edge when A_i+A_j belongs to Z for the sum case or A_i−A_j belongs to Z for the difference case. Diagonal pairs are included since the lifts are on distinct rays. For s=0,1 define E_s(r) as the mask of j for which A_j is in (−1)^s W+r. Thus row i of the sum graph is E_s(t−A_i); for the difference it is E_{s xor 1}(A_i−t). The overlap maximum is recomputed with the same masks and checked by direct comparisons on a maximizing sign and shift.

The maximum is 23 or 24 in every frame, as checked in the separate normalization stage. The two subsequent stages are disjoint and exhaustive. Greedy matching followed as necessary by augmenting paths need only reach 73−2p(W). On every layout the returned matched left endpoints are verified distinct, right endpoints are distinct by indexing, and every matched sum or difference is checked by direct membership in the actual Z independently of the mask lookup. A non-maximal result cannot cause a false exclusion. Failure to exhibit the required matching would report the graph and stop the run.

| Chart | Overlap | Incidences | Sum layouts | Difference layouts | Matching lower bound |
|:---|---:|---:|---:|---:|---:|
| Delta | 23 | 104 | 50,544 | 50,544 | 27 |
| Delta | 24 | 58,562 | 28,461,132 | 28,461,132 | 25 |
| Gamma | 24 | 11,316 | 5,499,576 | 5,499,576 | 25 |

All 68,022,504 layouts pass. This proves the marked-triple assertion since at most 72−2p(W) deletions are available. Each matching BIN record gives chart (0 Delta, 1 Gamma), overlap, incidence count, then the number of layouts, minimum matching certificate size and number reaching augmentation, first for sums and then for differences. These are lower bounds, not exact minimum matching claims. Both actual stage exits are recorded.

## Conditional combination at h≤46

If in addition the maximum width h is at most 46, a 19-cut has at most two members of width at least 44 under the assumptions above. For the unmarked alternative take 25 labels from each of the three no-nine members in a common signed chart, using the no-twenty hypothesis. The signed 25-triple exclusions at mxym/math 977bec411913bbafca5c80ba271e1417ec586772 (three118) and 663a631e09854871db211dbb897790aa8e10d831 (plus118) leave no fourth exterior label. Yet the fourth member has width at least 175−3·46=37, since the four widths sum to 118+3·19. This is independent of any classification at width 43.

Here the common-coordinate step matters. Fix K's unique no-nine completion and a single chart identification taking the missing point to its first direction, and extend these coordinates once to the whole ambient space. Apply the punctured classifier on each of the three actual 44-point threshold subsets in these **same** coordinates. They all use the same 36-set A, because the same puncture in the same coordinates is used each time. Reversing one transverse representative negates its labels. Thus orient each of the three rays so its 25 selected labels form a subset of a translate of +A, with independent offsets allowed but no independent rotations. Three distinct projective rays in the two-dimensional transverse quotient have a dependence with all three coefficients nonzero. Over F₃, up to an overall sign and reordering the three equally sized selections, the only alternatives are u+v+w=0 and u+v=w. They are respectively the finite-model statements of three118 and plus118 cited above. These depend only on the actual off-cut labels; the missing direction of the twenty-point completion is not inserted into the cap. Neither lemma requires a signed parent for the fourth ray.

The possible sorted widths left by this accounting are

    46 46 43 40     46 46 42 41     46 45 43 41     46 45 42 42
    46 44 43 42     46 43 43 43     45 45 43 42     45 44 43 43.

In particular 46,43,43,43 has only one large member and has **not** been removed. The no-twenty condition here may be supplied under the other assumptions and h≤46 by mxym/math cda3c9acc690f7497e090f2ac5d1fc4cdfeef8d2 and its stated inputs. Nothing in this packet assumes that every width-44 hyperplane avoids a nine-solid.

## Verification

Use CPython 3.10+ with assertions, Linux and GNU C++17. For full replay extract pg63-n119-no-nine.tar.gz from mxym/math 78e084a9cf5afa8878540a48c31deb5bc2d5ba95, pg63-cap-upper-118.tar.gz. Extract components/force119.tar.gz from the inner archive. It must have SHA256 f54d14973400abc42ecbf8b3af8455f60997c3d3a040b9c1ef0c1165496ab71e. Work from the extracted current directory:

    sha256sum -c SHA256SUMS
    python3 -B -S -u verify.py
    python3 -B -S -u verify.py --full ../force119.tar.gz

The first Python command reconciles the hashes, terminal counts and recorded exits without doing a second search. The full mode additionally rebuilds the frames in an isolated directory from the named public file and reruns both matching stages. On the original run the C++ matching file had SHA256 6fab8b8a5eff9b2965495314b7ef4c6aaf4c6b533b8d08b11fd2d18f3a929288, and the same single compiled binary processed the two stages. frames.txt (regenerated, not bundled) has SHA256 6b1dc76b5c66444d8a49473dc672a0dbd2f05164e8b7180b34ebe09355cad22e. The first two lines are parent lists; each remaining line gives type, original physical index, normal index, chart, missing point before identification, overlap, number of pairs parallel to the missing point, five linear image columns in least-significant-coordinate-first order, and 25 affine labels. The two stage invocations each read that entire file on standard input but only test rows with their indicated overlap.
