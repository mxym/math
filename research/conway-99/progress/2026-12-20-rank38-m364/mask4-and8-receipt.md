# Two further rooted transfer orbits of M364: masks 4 and 8

Zhang, Yongxian. These extend the masks 0,2,6 packet to five of the 32 transfer orbits (320 of 2048 labelled endpoint transfers in the specified orientation). No global symmetry or occurrence of M364 is assumed.

Use the previous packet's `data.py`, `star.cpp`, `unit-runner.py` or identical standard-library generating replacement. Compile with assertions enabled using `c++ -O3 -std=c++17 star.cpp -o unitwing`. Then run:

```sh
OPENBLAS_NUM_THREADS=1 python unit-runner.py --data data.py --exe ./unitwing --mask 4 --pair 2 5
OPENBLAS_NUM_THREADS=1 python unit-runner.py --data data.py --exe ./unitwing --mask 8 --pair 2 24
```

**m4.** Terminal permutation 2,3,4,6,8,0,5,10,7,11,1,9. P2 and P5 have the common root vertex in their own fiber and no other common old vertex; exactly one far site must contain both labels. The planar form is split: a norm-zero word requires both zero and nonzero isotropic alternatives. There are 1045 footprints, 162 failing single-word real positivity, and 1003 finite-vector orbits on the remaining 883 words. All 1003 fail; no cutoff. Complete receipt:
```
COMPLETE 4 0 det 3 tau 631216543635 scale 15585593670 range 26358 27403 words 1045 hist {'PSD_NO': 162, 'NO': 1003} sha256 6bd09c664bc7ca419589bbb6a08b03ca6a34f249b71824c22ea0a5901207bbff
```

**m8.** Terminal permutation 2,3,4,6,0,8,10,5,7,11,1,9. P2 and R0 here are directly joined but have no common old neighbor, so exactly one new cap must see both. The two-plane is anisotropic, one orbit per allowed norm including zero. There are 1410 mandatory possibilities (not all integer IDs in the range); 423 fail real positivity and 987 fail the full eight-neighbor/extension test. Complete receipt:
```
COMPLETE 8 0 det 2 tau 633857936625 scale 626032530 range 362 33714 words 1410 hist {'PSD_NO': 423, 'NO': 987} sha256 0193573e334ad520f4ab8e1e281753fa65bf23a24044d25380712c8a8337cf87
```
The m8 run also carried the optional local ladder predicate (at most one word can three-hit any open six-site axis), which is vacuous on every one of the 73,802 incidence-feasible words of this chart: checking each occupation count yields largest value 2 on every physical axis; the elementary square-cap argument independently explains this. Thus the earlier algorithm without this predicate is sufficient and enumerates the same alternatives. Hashes remove timings. The runner verifies exact ID set, multiplicity of every zero-norm orbit, status on each ID and absence of cutoff. Each of the five classes contains 64 endpoint labelings. These 39-site cores themselves have prisms based away from the selected zero-transversal root; the three distinct prism-free odd-translation inputs are separate.
