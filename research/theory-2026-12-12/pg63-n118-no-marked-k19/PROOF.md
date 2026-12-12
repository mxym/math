# A 118-point cap cannot carry a Class19 cut under two local hypotheses

Author: Zhang, Yongxian.

Let C be a 118-point cap in PG(6,3). A solid is a projective 3-space, a cut a 4-space, and width counts cap points in a 5-space. Assume (1) no solid contains ten points, and (2) no cut of size at least twenty contains a nine-point solid. **Then no 19-point cut of unmarked type Class19 occurs.** The type is defined by the representative in high118/README.md, not by its size alone. A second input, the local width-47 lemma (component 03, mxym/math commit `7e8547b4e749a5557d1a1871fa0cc9df7fe424bf`), is used with precisely these section hypotheses.

With the separate seven-other-types result at `663a631e09854871db211dbb897790aa8e10d831`, this means that *through every nine-point solid* all cuts have at most eighteen points. It does not bound unrelated cuts by eighteen, exclude every nine-point solid, or give a new global bound.

## Geometry, changing flags, and ordering

If such a cut occurs, choose a hyperplane H of greatest width h among **all** incidences of a Class19 cut and a containing hyperplane. The four widths through any such cut sum to 118+3·19=175, giving 44≤h≤47. For h=44 the sorted profile is necessarily 44,44,44,43. The star118 component treats precisely this case, with three 44's, not four.

For h≥45 normalize H first. On a fixed cut the change of basis is a projective equivalence, and the independent seventh vector always extends it. In the further whole-H reduction each deleted left row has an explicit invertible six-dimensional map taking its **entire** section to a retained section of the same width. The inverse image of the marked target cut is thus a real Class19 cut inside the original H, even if it is not the cut originally chosen. The image of the whole cap under the extension still has each width through the new cut at most h, by our choice over all incidences.

Only **after** this change choose the next largest width r at the new cut. Its minimum is ⌈(175−h)/3⌉, and its maximum h. Thus the complete fallback domains are:

* h=45: r=44,45.
* h=46: r=43,44,45,46.
* h=47: r=43,44,45,46,47.

The second member is never restricted by the left reduction. Changing its transverse vector by a sign and translation leaves H fixed, makes its stripe row a physical right representative, and may permute the last two rays. Concretely, in quotient directions U=(1,0), V=(0,1), the remaining rays are U+V and U−V. Replacing V by −V interchanges them; replacing U by −U interchanges them and changes both signs. Adding a vector of the common cut translates the corresponding labels. Collinearity and cardinalities are unchanged. Rather than infer a zero in one fixed ordered target from its reverse, **both** orders are tested, with the equal split taken once. For exterior counts s,t on those rays the precise conditions are s+t=137−h−r and 0≤s,t≤r−19. The wrapper enumerates all 39 sorted profiles and checks the ordered lists. See high118/PROFILES.md, high118/README.md and SCOPE2.md for the transfer proof and one-bank enumeration, and rectangle118/SCOPE.md for the two-colour relaxation and exact fallback. In particular all 13,889 GL6 transfers and 1,330 forbidden rejections are checked during regeneration.

## Coverage and raw inputs

All eleven rows below have a genuine process exit 0. In the provenance column R is rectangle118/receipt.txt, S is high118/receipt-seven.txt, P is high118/receipt-45.txt, and A and B are high118/receipt-43-47.txt and high118/receipt-43-46.txt respectively. A and B each cover **41** parts and **531** tested group ranges. Each seven-box component has a DONEPAIR marker before the common seven-box terminal. These are labelled pairs; counts are not counts of inequivalent caps.

| h/r | Origin | Normalized left × full right | Full pairs | Prefix pairs | Exact fallback pairs | Joint |
|:---:|:---:|---:|---:|---:|---:|---:|
|45/44|R|5,344 × 934,084|4,991,744,896|64,256,256|2,418,276|0|
|45/45|P|5,344 × 129,152|690,188,288|9,747,456|61,550|0|
|46/43|B|279 × 5,960,614|1,663,011,306|27,466,434|1,800,993|0|
|46/44|S|279 × 934,084|260,609,436|3,354,696|48,729|0|
|46/45|S|279 × 129,152|36,033,408|508,896|265|0|
|46/46|S|279 × 17,664|4,928,256|374,976|1,044|0|
|47/43|A|10 × 5,960,614|59,606,140|984,460|51,919|0|
|47/44|S|10 × 934,084|9,340,840|120,240|905|0|
|47/45|S|10 × 129,152|1,291,520|18,240|0|0|
|47/46|S|10 × 17,664|176,640|13,440|36|0|
|47/47|S|10 × 512|5,120|640|0|0|
|Total|||7,716,935,850|106,845,734|4,383,717|0|

The 48,370 unresolved prefix pairs were forwarded to the exact routine with **every actual extension**, not counted as exclusions by a depth limit. No physical pair passed both individual tests for an ordered split. In the separate last profile, star118 has 1,844 separate passes and no possible fourth completion: the independent exact upper bound on the fourth size is at most 12 for a requirement of 24. The latter 1,844 are not joint witnesses.

The three original archives are unchanged. INDEX.txt lists the input and source hashes, original argument vectors, actual terminal markers and the raw table checksums. The physical width-43 list has SHA256 `3c325013f2f0dfc31381de164cf969ced3f60b662900fc3c5471201aeb6f6d5d`; the 83,356 first stripes, 327 blocks and all 5,960,614 rows are regenerated rather than distributed. The width-44 catalogue for star118 is the unfiltered catalogue of 935,394 rows before its own filtering; it is **not** the already filtered 934,084-row right file in rectangle118.

## Reproduction

Use CPython 3.10+ with assertions enabled. Native reruns require Linux x86-64, AVX2, BMI1, POPCNT, executable memfd access, GNU C++17 and ld. No Python packages are needed. The following are alternatives, not necessary sequential runs.

    sha256sum -c SHA256SUMS
    python3 -B -S -u verify.py
    python3 -B -S -u verify.py --control
    python3 -B -S -u verify.py --geometry
    python3 -B -S -u verify.py --full

The short command checks all component ledgers and original terminal exits, compares the shared native and geometric code, reconciles all eleven rectangles and tests the raw spot checks and the 1,844 fourth-bank obstructions. It is **not** a full re-enumeration. The control level also recompiles and runs both orientations of the 146,728-pair control and both local positive controls. The geometry level regenerates the high118 catalogues and transfers, re-reads all original rows including the exact fallback hashes, and reproduces the sample selection without rerunning the long joins. Full mode also reruns the complete star118 work and all five join processes, comparing every line of stdout. It builds the common geometry once for the two rectangular components. For only the 44,44,44,43 short check:

    mkdir star118
    tar -xzf star118.tar.gz -C star118
    (cd star118 && python3 -B -S -u verify.py)

To check two individual physical inputs for every rectangle using only direct vector arithmetic and a separate include/omit recursion, run:

    python3 -B -S -u sample.py

Each entry in example-rows.json consists of h,r, left filename, zero-based left row, its actual labels on (0,1), right filename, zero-based right row, its labels on (1,0), and the BC group index or null. In a rectangle with exact fallback entries these are the first and last such entries including respectively the first and last physical right extensions. Otherwise they are the two endpoint rows. The positive controls give the solver indices, then U,V,X,Y in that order. They use **6/6**, giving 82-point local caps; they are neither 118-point examples nor an additional 118-point obstruction. The samples are for independent checking, not part of coverage.
