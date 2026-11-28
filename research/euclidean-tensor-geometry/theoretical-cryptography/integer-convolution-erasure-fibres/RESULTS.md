# Exact replay

```
sha256sum -c SHA256SUMS
python3 -B check_gate_program.py
python3 -B check_erased_lattice.py
python3 -B check_path_and_overlap.py
```

First, verify the four-slot program with direct convolution, including the zero tail, equal or zero weights, 50-bit weights, all solutions of small subset programmes, and projection back to truth assignments in the parsimonious digit construction.

```
subset programs / Boolean subset witnesses / long-word targets: 487 566 9
three-clause formulas / exact projected witnesses: 54 219
```

The second checker uses exact rational rank and independently enumerates coordinates of the erased output on small unimodular examples, comparing direct exact fibres and lex prefix counts, including rectangular polynomial matrix rank.

```
nullity checks / exact padded completion panels / points / lex prefix checks: 438 970 2926 13308
```

The third checker compares signed finite differences, inclusion-exclusion, and labelled counts, and independently tests the inverse-component product decomposition with retained interval observations:

```
signed-difference coefficients / bounded-composition cells: 412 1125
inverse-overlap panels / components / weighted factor entries: 42 55 3212
```
