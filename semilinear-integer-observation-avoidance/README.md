# Integer observations avoiding semilinear differences

An observation is an integer linear projection, and the input is an explicit union of signed affine integer semigroups of forbidden differences. This note shows a sharp change: scalar existence is Σ₂ᴾ-complete, and every feasible input has a polynomial-bit scalar witness; at every fixed dimension at least two, the problem on a specified lattice-difference subclass is polynomial-time many-one equivalent to rational polynomial solvability.

The scalar algorithm uses real sign chambers, a finite valuation/residue test, and rational-direction patching by CRT. The higher-dimensional result compiles known rank-two arithmetic constraints into a single kernel-avoidance instance. The latter equivalence is unconditional as a reduction and makes no claim to settle rational polynomial solvability. The reverse reduction is only for the explicitly based subclass. For ordinary epsilon-free automata with free edge weights we prove scalar decidability, not the above complexity classification. The lower bounds for automata concern a different model in which features are part of the input and only a linear projection may be chosen.

* [PROOF.md](PROOF.md): definitions, full proof, and automaton distinctions.
* [UPSTREAM.md](UPSTREAM.md): primary sources and overlap boundaries.
* [RESULTS.txt](RESULTS.txt): exact outputs of the two finite regression checks.

Replay without dependencies using Python 3.9 or later:

```sh
sha256sum -c SHA256SUMS
python3 -B verify_scalar.py
python3 -B verify_rank.py
```

The scripts check complementary finite instances; they do not replace the general proofs or implement a rational-solvability decision procedure.
