# Signed tree growth via genuine contexts

For a finite ranked multilinear tree representation with arbitrary real or complex signs, the normalized spectral radii of actual one-hole contexts determine the exact limsup growth rate. The context algebra's radical height gives a sharp polynomial upper correction. Zero rate is exactly finite support; in the dense rational bit model its decision is polynomial-time many-one equivalent to EquSLP, even for one signed bilinear rule and one seed. Strict upper and lower certificates compute the rate as a real number, without deciding general exact threshold equality.

Read `PROOF.md` and `UPSTREAM.md`. Exact illustrative checks with standard Python:

```sh
python3 -B verify_signed_tree_grades.py
python3 -B verify_zero_growth_window.py
sha256sum -c SHA256SUMS
```

The scripts pressure-test structures in the proof rather than supply the general theorem.
