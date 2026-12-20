# Odd translations in three triangle wings: rank-38 progress
Zhang, Yongxian. This is a conditional local exclusion, not a claim that the ambient graph is prism-free or that any graph must contain such a local geometry.

Take a physical triangle with vertices t0,t1,t2. Label the twelve other neighbors of tj as (j,i), i mod 12, mated by i↔i xor 1, and let successive wings be connected by bijections i↦i+d_j. Assume all three d_j are odd. Replacing the label in each fiber by an even translate results in d0=d1=1, and the last shift is h−2, h=d0+d1+d2 mod12. A reflection i↦1−i in all fibers flips h; hence h=1,3 or5. No graph automorphism is assumed: this acts on descriptions of inputs. All three 39-site graphs are genuinely prism-free: a non-root triangle must either be a mate triangle containing tj, or a transversal of the three wings. The latter requires h=0. Two mate triangles on distinct root points can form a prism only if their mate pairs are aligned under the horizontal map, impossible for odd shifts; same-root triangles meet, and the central root meets each mate triangle. Both adjacent old common-neighbor <=1 and nonadjacent <=2 budgets hold in these 39-site inputs. The necessary 3-edge-connectivity gate does not separate them either.

For h=1, a single fixed nonmate pair (0,11) in wing 0 has exactly one still required common far neighbor. Enumerate its six-site contact words, always two nonmate sites per wing and respecting known old pair capacities and near/far degrees. The real Schur 1x1 gate rejects 765 of 1178 words. The remaining 413 words have 469 finite-field root orbits, counting zero and nonzero isotropic representatives separately. Every orbit failed to admit a full star consistent with the eight-neighbor condition and its continuation count. The real old subspace is the full 36-wing span. Its reduced Laplacian determinant is 177540878700, its old F7 Gram determinant using this basis is 5 and its residual plane is split. The seed output (timing and nothing else stripped from SHA256) is

    COMPLETE 1 0 det 5 tau 177540878700 scale 486540 range 10366 11544 words 1178 hist {'PSD_NO': 765, 'NO': 469} sha256 adb67feba6df0fd7ed7c50f9017e89a808a42d22da08e8065ac091df05883397

No nonexistence of prisms was imposed on the remaining sixty sites or on pairs of new words: this concrete input is excluded at rank38 even in a completion that contains arbitrary prisms elsewhere.

For h=3 and5 the search uses the following transparent reduction in possible choices of a required word. The 36 coordinate maps g: (j,i)→(e j+a,e i+c_j) for e=±1,a∈Z/3, c0 ranging over the six even values for e=1 and the six odd values for e=−1, preserve the explicit 39 sites when c_j is propagated through the three shifts. These maps form an input group. For h=3 use the orbit of old pair (2,1) and the orbit of (12,2); for h=5 use pairs (6,0), (12,0) in the global 0..35 wing numbering. For any real-Schur-feasible far word let u,v count, respectively, members of these pair orbits contained in it. In a completion the total of u over its 60 words is 18 and that of v is 36 by exact SRG pair budgets. Hence at least one actual word has u>0 and 2u>=v. We test one word per orbit with this property, including both zero norm cases in the split plane. This reduction uses the input's relabeling group, not an automorphism of the putative complete graph. The normalized scope is exactly the above three input shapes, not all prism-free shells.


Replay h=1 with the [common endpoint search sources](2026-12-20-rank38-m364/README.md):

```sh
c++ -O3 -std=c++17 2026-12-20-rank38-m364/star.cpp -o unitwing
OPENBLAS_NUM_THREADS=1 python3 2026-12-20-rank38-m364/unit-runner.py --data 2026-12-20-rank38-odd-cyclic-data.py --exe ./unitwing --mask 1 --pair 0 11
```
