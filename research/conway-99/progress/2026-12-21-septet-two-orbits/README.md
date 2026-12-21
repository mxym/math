# Two complete seven-direction cases ruled out; rank 40 has at most six

Zhang, Yongxian

At the root edge of a seven-direction family the previous global edge results imply θ=6 and all seven six-bit words have the same parity. In the normalization of the [last octet paper](../2026-12-21-rank38-last-octet/README.md), enumerate all seven-subsets of the 16 even projective words modulo signed coordinate symmetries. Restrict the modular Gram rank to at most six. Four orbits remain (the two-column wing Bessel test ≤8 imposes no extra condition), with sizes/ranks:
* (0,3,5,6,9,10,12): 240, rank 4, **excluded**;
* (0,3,5,6,9,10,17): 2880, rank 6, **excluded**;
* (0,3,5,6,10,12,17): 2880, rank 6, open;
* (3,5,6,9,10,12,17): 960, rank 5, open.

Only the first can occur at graph rank 40 (modular Gram rank≤4), and so no edge has seven directions at that graph rank. At rank 38 the last two families still survive this test, so the unconditional m≤7 cannot be reduced here. At rank 42 all four exceed the rank-two test, as already known. The cap at rank40 is a new pointwise six bound; replacing θ=6 by m≤6 alone does not strictly improve the graph-wide 8,060 ceiling in the presence of θ=4 with m=6.

The pointwise real framed-census proof is identical to the last-octet proof, but retains fourteen individual half-cycle blocks after the 27 singleton root/wing sites. Drop indices 2,25 and invert their 39 remaining Gram rows using denominator 39,690 or 5,384,610. The only differences are the supplied weights and the [wing-resource rows](../2026-12-21-rank38-octet-two-024/README.md): a nonmate pair in X or Y has exactly one dark common neighbor; every X/Y site sees one dark parent per cycle plus 10−7=3 dark outsiders, one cap-wing Z site; a paired X/Y transfer has one dark-or-Z common neighbor, a distinct nonmate X/Y pair two. The 72 target vertices are 42 marked dark, 18 dark outsiders and 12 Z, still summing to 72. The signed-half rows F,H,L and their RHS are unchanged apart from index ranges. Run `python3 words.py`, `python3 verify.py 0`, and `python3 verify.py 1`. The second script requires NumPy. The first certificate has maximum score 0 across all numerical columns and required total 64; the second has maximum score 6 and total 9,999,800, impossible since **72·6=432**. These are rigorously integer inequalities, not an approximate LP adjudication. All footprints and sign counts are tested in their labeled physical orientations.

