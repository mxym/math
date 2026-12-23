# Two more perfect-factorization cores for three 018 slots excluded

Zhang, Yongxian

Use exactly the all-rank physical hypotheses and original 23-site positive core labeling of the [independent 022 triple-slot factorization census](../2026-12-24-independent022-triple-slot-factorization/README.md). The earlier [twelve-cap proof](../2026-12-24-independent022-triple-all-twelve-caps/README.md) explains how to fill a complete five-negative group and derive the exterior word constraints on 28 physical stations. As always, all three differences must be true 022 with independent shores; no global rank or absent marking assumption is needed.

The new certificates handle two previously surviving 23-site templates with zero-based generator tags 1 and 5. Install negative group 2 for tag 1 and negative group 1 for tag 5. For each group enumerate all five distinct four-parent masks, checking exact degree and common-neighbor necessities, and reduce only by explicitly verified core automorphisms preserving the installed group. For both tags the complete 44 labeled expansions have 24 representatives. The supplied original-coordinate integer prices strictly contradict the target over every admitted exterior word for all 24 representatives of each tag. No optimization result or old incomplete mask is taken on trust.

Run `python verify.py prices.json` (Python standard library). The exact coverage check compares the orbit representatives generated from the physical core with the price keys.

Independent complete fresh root replay (exit 0):

```
PASS 1 source group 2 labelled 44 orbits 24 explicit 24
PASS 5 source group 1 labelled 44 orbits 24 explicit 24
```

The original 20 perfect-factorization 23-site templates now have four fully excluded (tag 3 at the 23-site level, tag 0 in its 48 expansions, and tags 1 and 5 here). Sixteen necessary core templates remain; they are not realized graphs. No broader triple-slot or rank exclusion is asserted.
