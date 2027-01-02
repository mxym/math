# Two paths on a native 028 leave at most two paid flags

Zhang, Yongxian

This is a further restriction at the **rank-38 L+226 endpoint F=0, N=749** of the [shell inventory](../2027-01-02-rank38-shell-boundary-749/). Suppose that across the two shores of an actual unoriented original-native 028 there are exactly two three-vertex path components. **At most two edges on the axis are paid.** Thus each such axis has deficit at least two relative to the four-flag baseline. The endpoint itself is not excluded.

The [nonmatching classification](../2027-01-02-native028-nonmatching-complete/) rules out two paths on a shore facing a matching, so there is one on each side. Use the established notation: e is the number of edges in each shore, d the number of one-hole edges in each shore, and c the number of isolated two-hole edges that are unpaid, counted across both shores. The formula for paid flags is
~~~
h = 2e − 2 − 2d − c.
~~~
We have e≤5, d≥1, and e=5 implies d≥2 by the double-path exclusion, independently of c. The [forced double-grid calculation](../2027-01-02-native028-forced-double-grid/) gives h≤3. Thus h=3 requires exactly
~~~
(e,d,c) = (4,1,1) or (5,2,1).
~~~
The lone unpaid **two-hole isolated** edge in this statement is additional to the one-hole edges and the unpaid path edges.

## Separating hole counts from payments

Use the complete two-path strip construction of the forced double-grid calculation, keeping all transposed orders. The strip predicates, center budgets, norm tests and mask populations do not use c=0; they concern the two path components, the total hole count and the known crossings. In particular the bound of one opposite edge capped at any given core vertex follows from the two-triangle 446 restriction, not from payment. This gives respectively 9 and 94 joined strip records.

For the remaining isolated edges, first choose all assignments of their **hole degrees**. One path edge on each side already has degree one and the other degree two. Thus in the four-edge case both isolated edges per side have degree two; in the five-edge case exactly one of the three isolated edges per side has degree one. Compute all required occupied-block margins before assigning any payments. Of the four isolated degree-two edges across the two shores, choose precisely one to have no opposite cap. The other three must each have an opposite cap. These four choices exhaust c=1; no orientation of the exception is assumed.

The included C++ checker retains the upstream bit-mask enumeration of each occupied two-by-two block and the separate residual completion tests. In the inner loop the two status arrays are reinitialized for every exception. After the margins have been fixed, status 1 means **unpaid** and status 2 means **paid**. This is valid because all remaining uses of these arrays test precisely cap incidence: neither an already named cap nor a later cap is allowed for the exceptional edge. It is *not* given an extra occupied block. The residual subsets have size at most four; an isolated vertex has no same-shore neighbor, so a missing degree must be supplied by the residual-residual links. The full opposite mask census and all old point degrees are still required. As in the parent computation it suffices to disprove a single side's completion while relaxing the other.

| e | d | Joined records | Core assignments | First residual family possible |
|---|---|---:|---:|---:|
| 4 | 1 | 9 | 28 | 0 |
| 5 | 2 | 94 | 160 | 0 |

Assignments are search records, not counts of nonisomorphic graphs. No cutoff or floating-point infeasibility test is used.

**Replay.** Use Python 3.10+ and a GNU-compatible C++17 compiler. Run `python3 -IB verify.py` with the forced double-grid package as a sibling, or pass its directory as the single positional argument. Its strip generator is hash-checked. The checker also enumerates the payment arithmetic and requires a separate result for every joined record.
