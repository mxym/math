# An uncovered-diagonal cut rules out exactly 549 axes of type 026 without 018

Zhang, Yongxian

For any hypothetical Conway graph of station rank 38 with no genuine 018 axis, there are **at least 550** genuine unoriented 026 axes. This does not rule out this entire branch. The proof couples the few cheap local patterns allowed by an edge price to the degree sequence of a single global graph.

## Near equality

Assume T=549. The [empty-site price](../2027-01-01-ordinary-empty-station-price-549/) forces the absence of empty vertices: ordinary multiplicity m is positive everywhere. Use the [two-direction price](../2027-01-01-ordinary-two-way-price-546/) in its no-empty, g=3 case only. Write Q for the local charge in units of 1/10000, so that ΣQ=10000 ΣC. Let

    r = Q + 236155305  (odd m),
    r = Q + 209223530  (even m).

By the local calculation below every r is nonnegative. There are at least nine even vertices and replacing an odd by an even raises the charge floor by 26931775. Since the Fano correction is at least −459128, the available excess above the baseline for 90 odds and 9 evens is at most

    40000 (2399·549+459128−2354099) + 90·236155305 + 9·209223530
      = 20189220.

Thus there are exactly nine even vertices, and Σr≤20189220.

Rebuild the two-direction local table, retaining the through count m, the number U=84−s−2m of uncovered nonedges at the site, the ordinary external height-two count z, and the lower bound for r. Here s is the number of distinct full labels. The program emits every local row whose minimum r is at most 20189220, hence includes the row of every actual vertex. The 45 records, including duplicates, give the following necessary ranges:

    m    max U      z       minimum r
    1      77     32–36           0
    18     17     15–17    10292353
    19     14     12–13    13223344
    22      7      7–14           0
    23      4      0–9           11

At m=1 we have U=77 exactly. There is at most one vertex in the two exceptional rows m=18,19 combined.

## The cut

Let a count m=1 vertices and c count the two exceptional rows together. We have c≤1, and the sum of all ordinary occupancies is 2268−22a−4c, a multiple of 16. Also Σ(2z−m)=0 by the [height count](../2027-01-01-ordinary-height-flow/). Using the ranges above, even allowing 12 extra units for the exceptional vertex,

    63a−23(90−a)−22·9 ≤ 0 ≤ 71a−5(90−a)+6·9+12c.

Hence 5≤a≤26 and the congruence a≡2+2c (mod 8) strengthens this to 10≤a≤26.

Now use the uncovered nonedge graph: two vertices are joined if they are physical nonneighbors not sharing a shore of any ordinary line. This is a simple graph of degrees U: among 84 physical nonneighbors, the covered ones are exactly the s full labels and two further private same-shore sites per ordinary line, as in the height count. Each of the a vertices has at most a−1 of its 77 neighbors inside their set. The cut from these vertices therefore has size at least a(78−a), but the total degree on the other side is at most 4·90+7·9+17=440. Already 10·68=680>440. This is impossible.

**Replay:** run `python3 -IBu verify.py` with the sibling `2027-01-01-ordinary-two-way-price-546` directory present or pass its path as a positional argument. It uses that directory's hash-pinned tip.cpp, Python 3.10+ and a C++17 compiler. The local recurrence enumerates incoming and outgoing loads in reverse order compared to the original tariff; both computations gave the same multiset of 45 records.

