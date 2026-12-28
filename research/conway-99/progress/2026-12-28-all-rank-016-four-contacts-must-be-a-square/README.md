# Common squares for ordinary 016 pairs of absolute product four

Zhang, Yongxian

**Theorem.** In any SRG(99,14,1,2), orient two ordinary 016 lines f,g to ordinary product +4. Their intersection consists of two common positives and two common negatives, with all four edges between the two pairs. This holds in the presence of genuine 026s and without any rank or symmetry restriction.

## Reduction to two diagrams

The difference h=f−g has norm 24. It has unit entries on its support, since eliminating a double by a station translate would produce an absolute-charge-one field of cost at most 19, below 21. Thus there are no oppositions. The [three-site bound](https://github.com/mxym/math/commit/3dad48e52bb529b00a8dea38cf780d18592a1de2) splits the four agreements 2+2. Label the common positives 0,1 and the common negatives 2,3.

For clarity about the scope of the earlier results, the empty graph fails by the local [double calculation](../2026-12-27-opposite-cap-three/), a single edge fails by the [two forced norm-21 fields](../2026-12-27-angle4-square-only/), and the [two-star obstruction](../2026-12-27-016-no-star-edge/) uses just the two incidence graphs. The application of those tests without assumptions on the marker classes is detailed in the [physical pencil argument](../2026-12-28-fourth-real-pencil-cap/). The argument that a path or a matching produces a genuine 026 does not rule out either one here. We test both diagrams directly.

Write C for the induced graph on the common sites. Take edges 02 and 13, with 03 added only for the path. For each 12-point shore of h let e be its internal edge count. The counts agree by the eigenvector equation. For a zero z of h let H(z) count its neighbors on either shore. By the [norm-24 height identities](../2026-12-21-n024-ten-positive-packing.md),

    Σ H = 120−4e,     Σ binom(H,2) = 60−9e,
    Σ (H−1)(H−2)/2 = 15−5e.

A leaf of C has H=3, since it sees four opposite sites of each original field, one of them common. Thus e≤2. On the 12 private sites of f, sum the heights relative to g, counting at each site the neighbors in g of sign opposite to its f sign. Contacts with C contribute 16−2|E(C)|. The remaining contacts are exactly the internal edges of the two h shores, each counted once. This gives 16−2|E(C)|+2e on each private side.

## Cover of labeled pairs

Use the two copies of the ordinary signed 8+8 incidence graph. The [catalogue](shapes.py) checks all sign-preserving maps obtained by permuting the eight columns, and checks a fixed sign-reversing isomorphism. The distinct rows determine the row permutation. For the ordered common quadruple modulo the eight sign-preserving maps there are eight types for a matching and 26 for a path. Each same-sign pair in an ordinary core has one or two internal common neighbors. For either common diagonal, sum these numbers from both copies. The sum is at most two for the matching and three for the path because respectively zero or one common neighbor is counted twice. In particular both counts are one in the matching.

Exchange of the two copies and simultaneous permutations of the common labels preserve the tests. For a simultaneous sign reversal use the fixed duality in both copies. These actions give 16 and 41 pairs of marked types respectively. Taking e=0,1,2 for each gives the following cover.

| Common graph | Groups | Joined graphs | After outer tests |
|---|---:|---:|---:|
| Two disjoint edges | 48 | 9,939 | 691 |
| Three-edge path | 123 | 1,280,487 | 220,746 |
| Total | 171 | 1,290,426 | 221,437 |

## Local test and audit

The [checker](verify.py) specializes the [product-three programs and exact completion tests](../2026-12-28-all-rank-016-product-three-excluded/) to 28 vertices. The private positives and negatives are respectively 4…9 and 10…15 in the first copy, 16…21 and 22…27 in the second. Enumerate the contacts of every private site into the other copy using the equal-height masks and the preceding sum. Enforce reciprocal adjacency and the degree and common-neighbor quotas. Use the outer tests on 71 more vertices, including the two ordinary height-two assignments, allowing the same two-contact mask on a nonedge twice. The files record the count and SHA-256 of each surviving list before choosing roots.

For the matching use the pair of roots (0,3). For a path use (0,3) internally or (1,2) at the endpoints. A root has 8 minus its degree in C known neighbors, leaving seven holes at a leaf and eight at an internal vertex. Enumerate all ways to complete its neighborhood including the matching on the unpaired tips. This leaves a 35- or 36-vertex graph. Each remaining vertex has a unique label consisting of two nonmatched neighbors of the root. The residual codegrees give exactly 64 or 63 labels. The mask, quota and integer Schur tests apply as in the product-three proof. A set of 64 choices uses all bits of an unsigned 64-bit word, with a separate initializer to avoid shifting by 64.

For paths with more than 3,746 retained graphs, or key 1-10-13-0, the first roots are endpoints. On that key any graph still open at both endpoints is passed individually to the internal roots. Only exhaustion at a root counts. Interrupted runs and unresolved attempts give no exclusion.

Run `python3 -IB verify.py -j 4` with Python 3.10+ and a C++17 compiler supporting signed 128-bit arithmetic. The `--only KEY` option is partial. The [replay](replay.txt) columns after the key are joined graphs, surviving graphs, neighborhoods visited, further trials, fallbacks, incomplete root attempts. The last four columns count work and can vary across platforms. We partitioned the lists into batches of at most 1,500 records, further splitting the exceptional group by hundreds. All generated lists were checked against [groups.txt](groups.txt). For the exceptional group the internal retries contribute work but do not increase the number of distinct graphs.

The complete run closed all 171 groups. The exceptional group left six endpoint cases, at one-based positions 243, 2165, 2379, 2553, 2556 and 2559. Each closed at the internal vertices. Earlier interrupted attempts on that group are discarded. The full totals are 9,745,951 neighborhoods, 26,109,168 further trials, four fallbacks and 677 incomplete root attempts. The only common diagram left at absolute product four is the square. Its realizability is not asserted.
