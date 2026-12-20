# 121 mixed-loss obstructions for A4 + B (rank 38)

Zhang, Yongxian.

Assumptions: a rank-38 Conway graph, a 24+12 wing with two three-edge-connected components of type d4+d1, the unique big type A4 not already eliminated, and exactly one mixed invisible direction. Not the pure branch. Fix a generator g of the harmonic line of the small component; the big coefficient vector f has 2400 nonzero choices in its four-dimensional space over F7. There are three relative small orientations B13, B26, B27, hence 7200 labelled pairs. Connectedness and the fact that each old site has exactly one old neighbour in each of three colours let us list all simultaneous colour-permuting isomorphisms by the first site's image and propagation. Transport both fields, scaling to restore the small generator. This gives 612 orbits (weight = projected number of those 7200 choices, not number of graphs).

Every far point must select four big and two small sites, two per colour overall, such that the sum of their known six scalar labels is zero. Big word physical exclusions are the old pair capacities and the old point/far point common-neighbour cap. Enumerate all legal physical 4-site words. Group their sites by harmonic residue (level 0), or by colour and residue (level 1). For each actual small-site pair e and each matching big multiset w, a variable counts how many such far rows occur. Bounds and marginals:
- all 60 rows have their exact small-pair and grouped big-pair frequencies, as determined by 2 minus the old adjacency, old length-two counts and shared-root bit;
- for each small site, grouped big-site co-occurrences sum to the known mixed pair total (2 minus same-colour);
- each distinct physical big word can occur at most once since any repeated four-site contact would give at least four common neighbours. For each aggregate word class impose its population upper bound;
- at level 1, two rows incident on the same small site cannot also share two big sites (three common neighbours). Thus every grouped big pair can match that small site at most the number of distinct available physical pairs in the bin. Two rows using the same small pair must have disjoint big sets, providing the analogous individual-site bound.

The inequalities are necessary, not sufficient. At level 0, 55 strict integer dual gaps and 2 absent required physical small pairs reject 57 orbits, covering 630 labelled inputs. The second level rejects 64 more by integer dual gaps, covering another 892 labelled choices. Net 121/612 orbits or 1522/7200 labelled; the other **491** orbits are not asserted to be realizable.

## Replay
Requires Node and Python 3 with NumPy. No LP solver is used in verification. Run `node orbits.js && python3 verify.py`. The three small inputs match the labelled old matrices/bases of the [published seven-type atlas/coverage](https://github.com/mxym/math/commit/50a3c4d42c8bccd60476b549a69707bdf83394d0). Orbits are reconstructed; verify.py rebuilds the variable ordering, every coefficient and RHS, then checks every exact integer signed certificate:
`b*l + d*v > sum(max(0,E^T*l + U^T*v)*upper)`, with v<=0. It separately verifies the absent positive-demand rows. No solver failure or unverified infeasibility flag contributes to the count.

**Follow-on:** The [exact five-site-per-shore search](../2026-12-20-rank38-a4-mixed-five/README.md) excludes five further orbits. The cumulative count is 126/612; 486 remain.
