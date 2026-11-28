# Finite conductor windows for square-zero integral matrix preimages

For a fixed monic irreducible \(f\) and explicit square-zero integer matrix \(N\), this gives deterministic \(2^{O_f(n^2)}L^{O(1)}\)-time decision for the abstract equation \(f(B)=N\) once the prime support of the ratio of the extreme nonzero Smith factors is supplied. It handles nonmaximal ramified orders. When the ratio is supported on the fixed discriminant primes, no prime advice is needed. It also constructs an effective semilinear description of all local Smith profiles of the prescribed global rational type, at a fixed dimension and prime.

The mechanism is to pass to a fixed square-zero comparison order, recover a bounded window for each normalized Smith weight from the queried profile, and enumerate lattices only inside the fixed conductor quotient. After extracting the deterministic lowest \(p\)-power, all required minors can be classified at fixed precision. This last step captures all unit-residue and equal-level cancellations. The example \(f=T^3-4\) at \(p=2\) shows why the actual order matters: an adjacent-level normalized list \((2,2,2)\) produces the observable \((0,1,2)\).

See [PROOF.md](PROOF.md) for the theorem, proof, scope and example and [UPSTREAM.md](UPSTREAM.md) for the classical inputs and nearest comparisons. The result is an existence decision and abstract local classification, not a method for factoring arbitrary integers. No claim is made for variable-degree \(f\), for producing a global matrix within the same time, or for untyped local solvability implying global solvability.

## Replay

With Python 3.10 or newer and no external packages:

```sh
python3 -B verify_windows.py
python3 -B verify_normalized_minors.py
sha256sum -c SHA256SUMS
```

Compare the exact terminal lines with [RESULTS.txt](RESULTS.txt). The replays use independently generated integer or finite-ring examples and check proof components; they are not an implementation of the full local–global decision procedure.
