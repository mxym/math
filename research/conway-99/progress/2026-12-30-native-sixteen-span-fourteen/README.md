# Sixteen original-native Hoffman cocliques require fourteen centered dimensions

Zhang, Yongxian

**Theorem.** In any putative Conway (99,14,1,2) graph of station 7-rank 38, if J≥16 distinct original-native Hoffman 22-cocliques occur, the **entire** native family has centered real span of dimension d≥14. The conclusion is palette independent. It does not assert that arbitrary sixteen are independent or span fourteen, and is not a nonexistence proof for the graph or for the remaining kw palette.

Assume d≤13. The [fifteen-set theorem](https://github.com/mxym/math/commit/ad10590e50e9b53e8696fe55cbf334ec798cee7d) implies d=13. Choose a real basis of thirteen actual native sets and three more. The [complete synchronized front](https://github.com/mxym/math/commit/285eb8494099a003011117e9174dd3420de229c3) and [integer core screen](https://github.com/mxym/math/commit/7cd5935399c43d9b05a7d1267e6ed572a522f4d0) left the following cases: one twelve-label core (four labels not yet attached); five fourteen-label cores (two labels not yet attached); no fifteen-label cores; fifteen direct complete sixteen-label diagrams. The [twelve-core full attachment proof](https://github.com/mxym/math/commit/26f7f05250a5a31c9570bb595926b700eb2831d5) excludes the first channel, including all 589 terminal diagrams. The companion [direct sixteen-label exclusion](https://github.com/mxym/math/commit/fdf970ea6c9392079aab45d4356043a6cc8aa2b1) excludes the direct channel. For the five fourteen-cores, the [two-label attachment theorem](https://github.com/mxym/math/commit/0c9c6738ff86b573a7762b5c902869d20c66e30c) enumerates **1,666** final diagrams, with no unassigned pair or restricted choice of the last label.

This package closes exactly that last remaining domain:

| Complete named diagrams | Disposition |
|---:|---|
|287|Impossible by the exact integer station bounds and margin propagation.|
|1,364|Admit a strict nonnegative price on the full station population rows (32,199 terms).|
|13|A whole-coclique quadratic inequality prices each unrooted diagram.|
|1|A required singleton intersection has 27 possible root-mark orbits. Every orbit admits a separate strict rooted price.|
|1|Identical, as a canonical labeled Gram, to the first chart of the companion direct proof; it is excluded there.|

The five numbers sum to 1,666. For the first two rows we recompile the published physical screen, using rank thirteen only because every terminal chart spans the chosen thirteen-dimensional space. For the last three we verify the named canonical codes, use the companion's whole-coclique Schur lemma and exact permitted permutations, and test every actual mark's orbit for the chosen singleton intersection. This requires neither a fixed Witt sign choice nor an automorphism of the putative graph. The sole overlap is checked as equality of full graph codes, not similarity of a degree sequence. The independent [seventeen-set exchange theorem](https://github.com/mxym/math/commit/888314bf66baafa7171670a57aeca1e6f179dd08) is not used.

**Reproduce.** First replay the cited core, twelve-core, fourteen-attachment and direct packages as instructed. W must contain the hash-checked `left-16.json` from the original physical core replay and `14-to16.tsv` from the fourteen-attachment replay. Run `python3 -IBu verify.py J16_PHYSICAL DIRECT_SCHUR W`. The checker compiles the published C++ station enumeration and replays the full ledger with Python integers. DIRECT_SCHUR is the companion direct package that has already been replayed in the same chain. No numerical solver or unverified search cutoff enters any exclusion.
