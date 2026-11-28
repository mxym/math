# Exact finite replay

```text
full prime-power kernel sandwiches 56; exact Boolean kernels 112
periodicity checks 420; compatible linear state lift steps 720; incidence ranks 27
published homogeneous/affine rank distinction fixture 4/6
exact stabilized rank raw checks 16; local coefficients 14; primitive equalities 8
affine top-degree invariance and improved primitive cutoff checks 3
Z4 delta-zero binomial coefficients homogeneous [1, 2, 2, 1]; affine [1, 3, 2, 1]
```

The first checker builds raw rank kernels over prime fields, including Boolean lengths larger than the modulus, independently calculates finite differences, and tests lifted state transitions by multivariate integer interpolation. It also tests all three incidence formats, the exact finite-difference polynomials on raw homogeneous and affine kernels, their primitive restrictions, and invariance with respect to lower affine-table coefficients.

```text
raw additive Fourier coefficients 15848; primitive-profile rank checks 28; pure conductor ranks 20
mixed Newton/conductor block tests 4
```

The second forms the selected Fourier columns **by direct sums over the entire original vector group**, and independently checks the primitive-lift block ranks. It tests several exact pure-character conductor ranks and a hybrid output with two Newton degrees, two conductors, and a genuine constant. The scripts check finite fixtures, not complete algorithms for general minimal realization or a universal rank certificate.
