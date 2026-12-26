# Sharpened 024 price and a forbidden 414-source, 38-dimensional frame

Zhang, Yongxian

Scope: rank 38, fourth entry (no true 018 or 026), no true 125; both remaining supports. Write N for the native true 123 count, D for the unoriented 016 count, E for the total positive-shore edges of the native 123s, and L24=G024/2 in the parent chart. This is a partial exclusion, not a nonexistence proof.

On these supports with N=8 we already have E=0. The new original-coordinate identity gives the affine upper bound

    L24 <= 2073587/91 - (1804/91)(D-414) + (7255/182)(N-8) - (238/13)E.

All 37 inequality multipliers are positive. The other 57 entries are signed weights, including the three displayed free parameter rows. Thus the affine formula does not require fixing D to evaluate it. The checker uses the same six upstream inputs and hashed parent as the N=5 bound in d8af5c47af2f08891b078eee1e92353bba8c3058. It reconstructs the entire original 221-coordinate chart and compares all entries over exact rational numbers.

Suppose the real span of the true 016s has dimension 38 (six-dimensional complement in the 44-space). In the N=8 layer the previously proved projective spectrum result 628610c16d35291227a70b88b42783dc541d797f forces the native bucket excess e=0. Its second trace bound is then Q <= 448D + 60D^2/43 + 32 L24, where Q=tr(M^2) and M is the true 016 frame operator. The rank bound gives Q >= (16D)^2/38. At D=414 the upper bound minus the lower is **-64319792/74347**, so this case is impossible. At D=412 and 413 the same upper-minus-lower is, respectively, 619441696/74347 and 277958076/74347. These positive numbers are not exclusions. This new argument does not by itself exclude a smaller complementary dimension or N=8.

Reproduce with Python 3 (the 6 path arguments are the same as the prior locked-edge-750 package):

    python verify.py source.zip base.py replay.tar.gz joint.b64 H0-directory nine-verify.py

The H0 directory contains verify_prices.py and certificates.json. Keep this package's certificate.json next to verify.py.


Together with the independently replayed [dimension-at-most-five endpoint prices](https://github.com/mxym/math/commit/81fc52962810adec0e9d9d9a01475a8a645f6b5a), this closes the entire D=414, N=8 layer. The previous D≥415 exclusion and D≥412 lower bound leave only D=412 and D=413 at N=8. The original-coordinate and variance calculations above were independently cold replayed successfully.
