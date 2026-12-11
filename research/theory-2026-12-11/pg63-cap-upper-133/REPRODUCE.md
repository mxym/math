# Reproducing the upper bound of 133

Run `python3 verify_all.py` from this folder (Python 3.10+, standard library only; do not use `-O`). The replay validates the five script hashes before running their exact computations. No external files, downloaded packages, or solver are used. Typical runtime is 3–5 minutes on one CPU.

| File | SHA-256 | bytes |
|---|---|---:|
| pg63-N134-no9solid-verify.py | `d26e7303d258c9e9dbef8647f1ef3e5ae2b1405c3ac109905e47a35334cee291` | 5553 |
| pg63-N134-no53-verify.py | `ec29886574bdc7ee4a0733a829d7e47f373138fed9d22d778e46848d3f098b4e` | 10755 |
| pg63-N134-max50to52-verify.py | `1e50c3f7c8353146a961369e22b386dbdb09bb5cd40e7e5d9ac59223d9cb2c95` | 8609 |
| pg63-N134-max48-verify.py | `e2fc794e2fd53f57b467aba912301861bbc53d8fcc30acb6c6bbfb6ad4af6ebc` | 7791 |
| pg63-N134-max47-verify.py | `f06032198838afcf59e268c56799d4fa3fe4dda1943fdbc7d97896726d62acf2` | 1038 |
| verify_all.py | `ada2bb532e8a48e3e364a2035d091f62545ca7da5b99f98e657583c528acd6a9` | 1283 |

Expected landmarks:
1. **no9solid**: 84,240 projective 9-caps, 3,682 affine translation classes, 354 complete 19s, six pointed orbits of sizes 72,144,18,72,36,12, no possible width-9 last affine part among 245,166 C10 fibers. Observed 26 seconds.
2. **no53**: 40/42 base negative holes with exact labeled matchings; Δ mask totals 6/12/19, Γ 1/3/5/6; low-deletion high-cut frequencies 110/38; h56/55/54 E+ 6804/7126/7792 against 9009/8927/8840; maximum h53 E+ 7173 against 8748. 486 genuine 23-or-more matchings; 40 alien Δ size-29 tails with maximum raw holes 30, and no alien size-30 extensions for either type. Original full replay 3m33s wall under concurrent workloads, ~2m33 CPU.
3. **max50to52**: profiles in the main proof; (r,s,target)=(4,8,25),(5,7,25),(6,6,27); orbits 444,2544,12653; DFS calls 1234153,3289996,6152597, no survivors. Observed 59 seconds.
4. **max48**: two literal 29-point Δ exceptions, none Γ; 10 Delta and 1 Gamma bank multisets, each 4×243 real matching instances; certified cardinalities 22,15,8,1 according to the number of Hill parents. Observed a few seconds.
5. **max47**: 4841 exact flag profiles; strict minimum 6,238,394,768, at x=2 and sections (23,23,47,47), maximum 71,664,645,261,722. Observed less than 1 second.

None of the computations validates the imported primary geometric classification theorems or substitutes for the stated analytic normalization/Fourier arguments. The proof only states 112≤maximum≤133, not the exact cap number.
