# Three further ten-odd, three-positive square populations are excluded

Zhang, Yongxian

Use the same rank-38 L+226 palette and the same four genuine c=1 mothers, one in each direction on an actual square, as in the matched 34-site-core theorem fd9512cd454e4a7ce7000ad484126920544dc684. The population numbering comes from the complete census b52e8baa97484570ccb93c3da1faa7c9deccb474. The method and its complete from-source validation on the first two populations (32,1043) are the prerequisites, not exclusions of any new parent by assertion.

|Population|Odd edge words at 0,1,2 negative matching edges|Multiplicity of tested matching types at 0,1,2 edges|Entire joint domain|
|---:|---|---|---:|
|90|3378 / 7263 / 2350|1 / 2 / 2|22604|
|268|2743 / 4209 / 867|1 / 3 / 3|17971|
|486|3232 / 5982 / 1568|1 / 3 / 3|25882|

All **66457** combinations are rejected before the budget, and no candidate extends. These are numbers of labelled-histogram orbit and edge-word combinations, not graphs or counts of physical squares. In particular these three populations and the previously excluded 32 and 1043 are distinct; the other eleven three-positive populations are not addressed in this package.

The original checker constructs the 99 actual types, all odd-field graphs, every permitted labelled matching of negative doubles up to permutation in equal types, the rational two-sided spectral tests and all exterior signature constraints. No further deletion, new projection, or saved input domains are used. `check.py` pins each of the thirteen upstream source files, starts the original full checker in an empty temporary directory, asserts exact closure at every matching, and checks the three totals separately. Its requirements are Python 3, NumPy, C++17 and GMP/GMPXX. Run `OPENBLAS_NUM_THREADS=1 python3 -B check.py /path/to/ten-three-shore34`. A following numeric subset reruns only the indicated parents. first.log records the original untouched development trace; its historical '19 independent' line prefix is an output caption only, not the matching hypothesis: the checker regenerates **20** doubles and all the physical 0-,1- and 2-edge patterns in the table. The wrapper's fresh build uses the corrected output caption.
