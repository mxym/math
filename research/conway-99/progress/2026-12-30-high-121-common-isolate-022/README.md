# Short 022 differences between high 121s sharing an isolated positive

Zhang, Yongxian

Let Y,Z be genuine charge-one squared-norm 21 fields in a putative SRG(99,14,1,2), with different positive edges. The following conclusions do not require any rank bound.

* If four or more positive vertices are common, or if exactly three are common and they contain an endpoint from **each** positive edge, the difference is not a genuine 022.
* Now fix any Hoffman 22-coclique C. An actual high crossing field is positive on its root edge pq (p in C, q exterior), on two more C-sites, and on an exterior isolate z; its restriction to C is the indicator of the three-site trace. For two such fields with the same z, if **only z** is a common positive, the difference is not a genuine 022.
* In the first-branch layer with no genuine 016,020,024,026, the squared distance is at least 28 for either (i) these only-z pairs or (ii) a pair with **both** the same exterior primary q and isolate z, and overlapping C-traces. This does not prove the same bound for the residual roles or bound the total number of pairs at one z. In (i) the C-traces are disjoint and the primaries q are different.

## Elementary identities

Use the [121 local identities](../2026-12-30-three-positive-121-no018-difference/README.md): each field has five positives, one positive edge, sixteen independent negatives; each negative sees two positives. Each primary sees seven negatives and each isolate six. A pair of positive vertices has 1,2,1 negative common neighbors when respectively two, one, zero are primary. A zero sees at most two positives, and if two, neither is primary.

For a unit 022 f each shore has 11 vertices; its inner edges are a matching. Indeed, for an inner edge uv of its positive shore take H=d_u+d_v−f, where d_u=(3I−A)e_u. H has charge two and norm 30. Any value ≥2 would give, on subtracting the corresponding station, charge one of norm ≤17<21; any value ≤−2 gives by addition charge three of norm ≤33, either below the universal lower bound, or at equality for value −2 with a positive site, impossible. Hence H is unit and has four positives. Two are u,v; the other two are negative sites of f adjacent to neither. Each endpoint has 4+k opposite neighbors, k its same-shore degree. The unique common cap of u,v counts c=0 or 1 in that shore, so 2=11−(4+k_u)−(4+k_v)+c forces k_u=k_v=c=1. Reverse the field for the other shore. The two shores have the same number e of inner edges, by the opposite-degree formula. For each zero site x set h_x equal to its number of neighbors on either shore. Then
```
sum h = 110−4e,   sum binom(h,2) = 44−9e,
sum (h−1)(h−2)/2 = 11−5e.                     (1)
```
The middle identity counts common neighbors of the 55 pairs of one shore, subtracting the opposite contribution 66+8e. In particular e≤2.

Suppose f=Y−Z is unit 022: no site is positive in one and negative in the other. Write O for shared positives, I,J for the respective private positives, s=|I|=|J|. Each shore contains s private positives and 11−s switched negatives of the other field; 5+s negatives are common. Let A,B be 1 when the root edge of Y,Z is entirely private, 0 otherwise; let E count actual I–J edges. Every same-shore edge contains a private positive. Thus the I-sites have in total 4s+e+A−E neighbors **with multiplicity** among the switched negatives of Y (using their opposite degrees). Every such negative has two Y-positive neighbors; also the number of O–J edges is 1−B (a root edge cannot have both endpoints in O). Hence
```
sum_{x in O} h_x = 23−6s−e−A−B+E.               (2)
```

## Three or four common positives with the two primary roles

If |O|=4 then A=B=0; (2) gives sum h≥17−e, incompatible with (1) for each e=0,1,2 by integer convexity. Five shared positives would require the positive edges equal. For |O|=3 under the primary hypothesis, A=B=0 and the two private sets each consist of one primary (i or j) and one isolate. Equation (2) gives sum h=11−e+E. In particular e=2 is impossible: three nonnegative integer heights summing to at least 9 consume at least 3 in (1) when only 1 is available.

Seven negatives are common. Their total O-incidence number is 19+1−sum h=9+e−E: 19 is the sum of Y-negative degrees on O, and one is the O–J edge. At least four distinct common negatives see two O-sites. For a shared primary w this follows from its two mixed pairs, each of which uses both physical common neighbors in both fields. **The two isolates' required negative witnesses can be different.** For different common primaries, their own pair uses two common negatives in both, and each of the two other pairs is mixed in one field (uses both available vertices), isolate-isolate in the other (uses one). Distinct pairs have disjoint witnesses because a negative sees precisely two positives.

Two common negatives seeing no O cannot exist: they would both touch all four private positives, beyond codegree 2. Thus the incidence count just obtained, with e≤1, forces e=1, E=0, exactly four double-O common negatives, two single-O and one zero-O common negative n. In fact if there are b≥4 double hits and at most one zero, at least 6−b are singles and total is at least b+6≥10, while 9+e−E≤10.

Both private primaries i,j are seen by n. For t=i,j put k_t=0 or 1 for its same-f-shore degree. Since E=0, it sees exactly 7−(4+k_t)=3−k_t common negatives. Of the two single-O witnesses, therefore 2−k_t see t, and at least 2−k_i−k_j see both i,j. Each k_i=1 gives a further switched Z-negative adjacent to i: its Y-value is zero and the Y-primary i is visible, so it cannot see any O. Being Z-negative, it must see both private Z-positives, including j. Reversing parents handles k_j, with a different switched negative. Now i,j share at least 1+(2−k_i−k_j)+k_i+k_j=3 neighbors. Contradiction.

## Only the exterior isolate is shared

Here s=4,A=B=1. Denote the private vertices of each field by p,q,a,b, with p,q the inner and outer primary, a,b the other C-sites. Any I–J edge involves an exterior primary; each such site is zero in the other field, so sees at most two of its positives. Thus E≤4. From (2), 0≤h_z=E−3−e, whence e=1,E=4,h_z=0. The two exterior primaries cannot be adjacent: a zero that sees an opposite primary then sees no further positive. Each must therefore see precisely the other field's two C-isolates. The original root edges already exhaust both f-shore edges.

The nine common negatives include six at z (it has height zero), with private positive labels p,p,q,q,a,b in either field. For the three remaining common negatives, the required incidences at the private sites p,q,a,b are respectively 0,2,2,2: subtract from 7,7,6,6, first the switched-negative incidence 4+k minus the opposite-private degree, then the previous z-near incidence 2,2,1,1. These three common negatives thus see once each the pairs qa,qb,ab. Each of the two among them seeing the first q must also see the second q: otherwise its two opposite private neighbors a,b are both adjacent to the first q, giving two common neighbors of an adjacent pair. Accordingly these two stations already exhaust the cap of each edge from the first q to the opposite a,b and the two common-neighbor slots of the two exterior primaries. Each of the two z-near common negatives touching the first q must now have the opposite inner primary p as its opposite private positive. These two distinct negatives share z,q and that p, impossible. The verifier independently enumerates all 58 two-sided z-near multisets and all six non-z label bijections, with no feasible gluing.

## Distance consequence, including raw norm 26

The [prior same-z theorem](../2026-12-30-three-positive-121-no018-difference/README.md) rules out distances below 22 on this palette. Norms 22 and 24 of neutral fields are pure by station shifts to charge one of norm <21. For neutral norm 26, an opposite-sign overlap is possible only at an exterior primary (all C values are nonnegative, and z is common). If the exterior primary q of Y has difference +2, d_q−f is charge one of norm 21, hence unit. At its neighbor p, membership p in the trace of Y but not Z would instead give −2 there. Thus a double requires overlapping C-traces. Opposite orientation gives the same conclusion. If the exterior primary is shared there is also no possible double. In (i) and (ii), a norm-26 difference would therefore be genuine and is absent by hypothesis. Case (ii) has at least three common positives including q; the three/four-positive theorem applies. All neutral norms are even, yielding 28. No general elimination of raw norm 26 was used.

Run `python3 -IB verify.py`. The proof above does not rely on numerical feasibility calculations or any unproved property of the remaining roles.
