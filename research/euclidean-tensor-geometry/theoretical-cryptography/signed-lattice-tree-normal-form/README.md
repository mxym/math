# Signed lattice-valued tree normal form

Finite ranked multilinear tree observations taking values in an additive number-field lattice are polynomially bounded at every embedding exactly when they are a finite signed lattice-coefficient combination of regular node-tuple counts. A genuine finite side-state type and true path monoid give an effective construction, with a sharp universal bound on the number of marks. The joint condition can be decided in bit-polynomial time with the field, original state dimension and maximum arity fixed. Formula compilation is effective, not claimed polynomial time.

See `PROOF.md` and `UPSTREAM.md`. Exact illustrations:

```sh
python3 -B verify_marked_expansion.py
python3 -B verify_lattice_and_finite_caps.py
sha256sum -c SHA256SUMS
```
