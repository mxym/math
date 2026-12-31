# Any 27 genuine Fano axes contain a contact of absolute product four

Zhang, Yongxian

In station rank 38, independently of the palette, the four-contact graph on the genuine Fano axes has independence number at most **26**. In particular F≤26 if this graph is empty, and any family of 32 axes with exactly six strong edges must have all six vertex-disjoint (otherwise a vertex cover of size at most five would leave 27). “Family” here always means an arbitrary selected set of distinct unoriented axes.

**Physical lower bounds.** Suppose that n=27 selected axes have no four-contact. Write blue for absolute product two, red for absolute product one. At a station let k be the *selected* support occupancy, δ=5−k≥0 by [the five-at-a-station bound](../2027-01-01-fano-five-at-a-vertex-33-total-510/), and w the selected blind occupancy. Let S=Σδ=495−14n and D=Σδ². For an axis i write U_i for its fourteen support sites together with its fifteen blind sites, s_i for the sum of δ on its support and b_i for its selected blue degree. With each distinct weak other axis, U_i contains exactly four of its support sites (one support plus three blind in the red case; two plus two in the blue case). Counting the selected supports across U_i and then across its own support gives
```
δ(U_i)=135−4n,     b_i=57−n−s_i,    s_i≤135−4n.
Σ_i b_i=n(127−n)−2475+D.
```
Indeed Σ_i s_i=Σδk=5S−D. Thus b_i≥3n−78=3. With A the SRG adjacency matrix, each Fano support has respectively four, zero and two neighbours from a supported, blind or bright station. This yields w=n−30−δ+(Aδ)/2. Summing δ(U_i) over all selected axes, equivalently computing Σδ(k+w), gives
```
δᵀAδ=2n(135−4n)−2(n−25)S+4D.
```
Since A+4I is positive semidefinite with constant eigenvalue 18, δᵀ(A+4I)δ≥2S²/11. Therefore D≥(S²/11−n(135−4n)+(n−25)S)/4, and D≡S (mod 2). At n=27 this gives S=117, D≥189 and Σb_i≥414. Counting common blue neighbours over the unordered pairs gives Σ binom(b_i,2)≥18·binom(15,2)+9·binom(16,2)=2970>8·binom(27,2). Hence a red or blue anchor pair has nine common blue neighbours.

**Finite obstruction.** In the square-discriminant six-space over F7 there is no 27-element weak family with minimum blue degree three, total blue degree at least 414, and an anchor pair with nine common blue neighbours. The [six-space model and two-root reduction](../2027-01-01-fano-at-most-thirtytwo/) apply to *any selected family*: orient the anchors as e and a e′ in a hyperbolic plane, e·e′=1 and a=1 or 2. Every other element can be oriented as t e+u e′+v with u=1 or 2. Require at=±1,±2, and v·v=−2tu for v in the nonsquare four-space diag(1,1,1,3). This gives 2,800 candidate oriented points, with the 700 common-blue points exactly those satisfying u=2, at=±2. Two candidates are compatible if their full dot product is ±1 or ±2; blue means ±2.

The nine required common-blue points include five in one of the two t-layers. In a chosen layer all v have the same nonzero norm, so fix its first point and take one representative for the second for each inner product and proportionality scalar (zero for independent). Witt extension applies also when their span is degenerate. Complete these two to five in the layer. When choosing the remaining four of the nine in the combined layers, discard other points of that same layer with index below the largest of the three new starter indices: in any solution those three may be chosen to be the three smallest indexed remaining solution points in the layer after fixing the initial two. This pruning does not assert uniqueness or completeness of a graph-automorphism list.

For each resulting nine-point record obtain the allowed full-pool extensions by intersecting the nine neighbourhoods. Iteratively remove optional vertices unable to reach minimum blue degree, rejecting if a fixed point fails. Bound the achievable degree sum by adding the degree ceilings of the fixed vertices and the greatest ceilings for the required number of still-optional vertices (every ceiling at most 26). Greedy independent color classes are used only as a clique-size upper bound. Branch exactly on all surviving compatible choices, dropping unused optional points before testing a complete solution. Both anchor products exhaust to zero. The four counters are same-layer starts, nine-point records, records with enough full-pool vertices and records passing the degree tests before the final search. These are labelled search records, not claimed inequivalent graphs.

Run `python3 -IBu verify.py` with Python's standard library and a C++17 compiler. No previously computed ledgers are read.
