# Exact finite checks

Run with Python 3 alone:

```sh
python3 -B check_integer_squares.py
python3 -B check_anova_energy.py
sha256sum -c SHA256SUMS
```

Expected stdout, in order:

```text
integer letters / covariance energies / signed defects: 8 36 8 -4/9 1/2
energies / strict square deficits / nonzero cross-block losses: 240 240 1920
```

The first script derives the eight normalized energies of the two finite integer examples directly from their within-class covariance matrices. The second tests the cancellation and loss formula in independent rational matrix panels, with unequal conditioned class weights and nontrivial attenuation in both orthogonal directions. These check finite identities and examples, not the proof's assumptions or limiting consequence.
