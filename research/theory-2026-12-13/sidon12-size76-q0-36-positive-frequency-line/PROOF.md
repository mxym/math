# The projected 36-side forces a positive frequency line

Under the hypotheses of [LABELS.md](LABELS.md), the thirty frequencies of magnitude twelve contain a line whose three spectral signs multiply to **+1**. Equivalently two independent characters split the original 36 points into parallel nine-dimensional sections of sizes **18,6,6,6**, and the opposite 40 points into corresponding sections of sizes **10,10,10,10**. Indeed in the notation of [F](https://github.com/mxym/math/blob/c887c4fd6198179625196a6ed18959d11a25ca22/research/theory-2026-12-13/sidon12-size76-q0-36-forced-frequency-line/PROOF.md), the three Walsh magnitudes prescribe the cell counts by two-bit inversion; the 40-side Walsh values at those same three frequencies vanish. This is a local consequence for 76 points, width at most 45, nonzero sum, ambient polar rank ten with q zero on its radical, a 36+40 split, and projected rank **two on the 36-side**. It does not exclude this rank, forbid negative lines coexisting with the positive one, or improve the overall bound.

## Remaining cases after the hand argument

Assume there is no positive line. The companion proof [LABELS.md](LABELS.md) gives a partition into nine X-planes with disjoint direction sets, the hypotheses of the ten-line and center tests of F §§6–7. The argument also excludes label dimension d=4 and higher. F §§8–9 already excluded d=0 and all d=1,2,3 having only magnitude-one nonprincipal label characters. We use exactly those published exclusions, not a new run on the old cases. It remains to handle d=1,2,3 with at least one label character of magnitude three.

The original F representatives and classification argument, all ten choices of the marked position W, and all kernels satisfying F (4) remain applicable. We change the label enumeration but not the geometric exclusions.

## Enumerating label assignments

Fix the marked position W and the nine other positions in their physical order. A common translation sets the label of the first position to zero. Whenever a label is outside the span of its predecessors, extend the ordered basis by it. In this basis the labels then in the preceding span are the integers from 0 to m−1, where m is the size of that span, and the first new label is m. Hence `gen` starts at m=1 and the second position, and at each step tries 0 through m−1 and also m when m is less than 2^d, doubling m only for that last choice. This is just translation and an invertible linear reparametrization of the quotient, lifted as in F §7, never a reordering of the nine lines. Failure to span the full label space would give a magnitude-nine nonprincipal coefficient.

Let sig be the Walsh sums on the nine labels. Require every nonprincipal coefficient to have magnitude one or three, and at least one to have magnitude three. At each such x let g be the number of y such that y and x+y both have magnitude three. Every line there is negative, so reject any positive product. The vertex x is in at most one such line and each contributes two choices to g. In LABELS (1), dim(E_x∩H)=1+g/2 because E_x has dimension two and a second independent constant character in H yields exactly that line. The set of labels in its smaller block is recorded by bit mask l, selecting positions j where sig[x] times their character value is negative. Thus `g≤2` and `d=wt(l)+g/2` are necessary.

Across the ten marks in each matrix the resulting assignment counts are 840, 46,900 and 214,200 for d=1,2,3. An independent short script `labels.py` checks them without the ordered basis recursion: it enumerates multiplicities on all labeled points, evaluates the same necessary conditions, counts all ordered realizations by multinomial coefficients, and divides by the size of the affine linear group. The group acts freely on every surviving ordered tuple because it affinely spans the space.

## Center feasibility

The center solver and quotient filters are those proved in F §9. Specifically, the mask P marks equally labeled pairs of unmarked indices, while M marks zero-label-sum quadruples not using W. Every pair in P requires the eight exclusions F (5), every quadruple in M requires F (6), and the other label sums are automatically nonzero. The span and kernel tests use those same physical indices. Before any clause is stored, each chart is checked to have |M|+8|P|≤220. The C++ code exits with status one if even a necessary-condition assignment of centers survives.

`extra.cpp` uses the full list for d=1,2. For d=3 it stores each chart at the least index of P; for every kernel it visits such groups for each set bit of `valid`, checking the **entire** condition P⊆valid and all four-line masks. This version was used for matrix 0 in all three dimensions and for the other matrices in dimensions 1 and 2.

`bucket.cpp` is a more selective indexing of the same d=3 test. Each matrix has exactly 113,400 charts with (|P|,|M|)=(2,18) and 100,800 with (3,15). These counts are asserted at generation. Store every chart under the increasing sequence of its two or three bits of P (slot 45 terminates a pair). Enumerating the increasing two- and three-element subsets of each kernel's valid mask therefore gives exactly the charts with P⊆valid, once each. For those charts the same rejection against M and the same linear solver are used. This is solely a retrieval change.

## Recorded coverage

The 57 additional processes all exited zero. Summing over matrices:

    d   kernels   surviving    candidates      pass      visits
    1     12615       12615      10596600   3796754   549975768
    2    885779      135920        352760     63480     1129642
    3   4994570       22466         49884      3332        3596

As in F, these are admissible kernels, kernels with at least one chart passing the preliminary masks, **kernel/chart combinations** passing those masks, combinations reaching the solver after singleton equations, and recursive calls, respectively. The positive counts do not represent Sidon examples. There are no feasible leaves. This contradiction proves the claimed existence of a positive line.

## Reproduction

Use a writable copy, Python ≥3.10 and GCC with C++17, unsigned 128-bit integers and assertions enabled. The code check of F is supplied with its source filename adjusted. To check the matrix list, independent label counts and every new native output:

```sh
sha256sum -c SHA256SUMS
python3 -BS replay.py
```

The original serial runs used approximately 74, 55 and 73 seconds respectively for dimensions 1,2,3 excluding compilation. The optional `python3 -BS replay.py small` checks both combinatorial scripts and just three native runs: matrix zero in dimensions one and two, matrix one in dimension three. It is not a complete replay.

Each native log starts with the SHA-256 of the source and of its original executable; these were checked for the recorded batches. It then records actual stdout and the individual exit code for each matrix. Every original stderr file was empty. `d1.log` and `d2.log` cover matrices 0–18, `d3first.log` covers matrix 0, and `d3rest.log` covers matrices 1–18. The executable hashes need not match across compiler versions. The replay script checks source hashes and all matrix indices and compares each fresh result exactly to its fixed stdout and status. This is an incremental package relying on F as cited, not a rerun of F.
