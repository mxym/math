# Every 118-point cap in PG(6,3) has a large solid or a large 4-space

Author: Zhang, Yongxian.

**Result.** Every such cap contains at least nine points in some solid (projective 3-space) **or** at least nineteen points in some projective 4-space. Neither alternative is individually forced by this argument. In particular this is not a global upper bound of 117.

## Proof by contradiction

Suppose every solid has at most eight points and every 4-space has at most eighteen. Keep both assumptions throughout this argument. The enclosed FIVE-INPUTS.md gives the dependencies and statements of the first five calculations. These show that some 4-space K has eighteen points and **each** hyperplane on K has exactly 43. Indeed, the first packet forces an 18-cut, and the next four give h≤44 and exclude a width of 44 on it. The four widths total 118+3·18=172. Thus the exterior sets on the four rays of the quotient by K each have size 25.

Use **nonparent118**. The included atlas, unchanged from the cited commoncut geometry, first maps K to one of seven point sets in five coordinates. No marked solid must be preserved: it is reselected in K. The atlas normalizes an eight-point solid by choosing a basis, exhausts ten exterior labels under its cap and solid restrictions, and covers 68 remaining proposals by seven frames and 61 explicitly checked invertible maps. This uses a cover, not a presumed count of classes. The local non-containment search checks all five ordered slice sizes in each frame, branching on a required exterior point of the first compatible parent if present. Its final test always asks for one and the same parent covering all slices. No non-contained exterior set was found.

Fix the map on K once, extending by the identity on a complement. For this **same frame**, nonparent118 supplies a single additional invertible matrix M on K, independent of any exterior set. Apply it simultaneously on all four rays. The one-section assertion applies to each of the four 43-caps since they inherit both local bounds. All four 25-sets thus lie in signed translates of one model A in common coordinates. Independent translations and signs inside the single-section proof preserve this family; there is no need to realize four independent translations by one ambient transformation.

Orient each ray so its labels lie in a translate of A. Some three of these representatives sum to zero, as proved in **three118**. That packet shows that their three difference sets with the prescribed shifts cover the entire fourth ray. Its proof verifies the two models directly, including all possible shifts; the mere absence of a forbidden triple within the first three sets would not be enough, as its counterexample demonstrates. The fourth ray is therefore empty, contradicting its 25 points.

## Reproduction

From this directory with Linux x86-64, POPCNT, Python 3.10+, GNU C++17, assertions enabled:

    sha256sum -c SHA256SUMS
    python3 -B -S -u verify.py
    python3 -B -S -u verify.py --full

Each of the seven archives is byte-pinned in verify.py. Extract each into a separate directory to read its proof. The short command unpacks automatically into temporary storage, verifies all manifests and terminal bindings, checks the two long join receipts, checks frame/shift coverage totals and the small counterexample. It is not a fresh search. The full command additionally replays all seven packets serially, including the previously published, size-independent K18 atlas. It reports wall and CPU seconds. The earlier local geometric classifications listed in FIVE-INPUTS.md remain external inputs, not part of these seven replays. The last two archive digests are:

```
d6fd6239c9686c3346df0a3353d27e6401d9b372b3bf0ceb4b90b7a415bfc391  nonparent118.tar.gz
c66da2d689a74e299ecfe3856f2be820a5e2a3480f2fcc3a8506f010db0dbc9d  three118.tar.gz
```

The independently replayed transcript is in [INDEPENDENT-REPLAY.txt](INDEPENDENT-REPLAY.txt). The seven-packet archive is [smallroute118.tar.gz](smallroute118.tar.gz), SHA-256 `8f1de134c7d36c3207754c234223c0df895ffc4f694bbf0ffd58f96c05b40567`.
