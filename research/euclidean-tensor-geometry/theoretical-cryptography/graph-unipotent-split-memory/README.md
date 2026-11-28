# Exact observation on a strongly connected unipotent graph

A finite graph constrains a lattice affine word model. When its based homogeneous loop group has a common nilpotent difference filtration, this note gives:

- The leading deterministic split-state count for full equality: a forward/backward circulation-body intersection volume, multiplied by the size of the compatible graph phase.
- The exact growth exponent for any fixed partial rational observation. A polynomial-time computation uses normalized spaces of suffixes of **exact** length, with a proved finite plateau cutoff.
- A period-two example with different limiting coefficients in a 1:2 ratio and a common limiting body.

`PROOF.md` is self-contained. The two finite replays below check separate portions of the theory and need only a standard Python installation.

```sh
sha256sum -c SHA256SUMS
python3 -B verify_graph_phases.py
python3 -B verify_exact_rows.py
```

The graph is strongly connected, labels identify their edges, and the integer alphabet contains a large fixed centered cube. These are abstract lattice and observation results, not a theorem for arbitrary graphs or for operational systems.
