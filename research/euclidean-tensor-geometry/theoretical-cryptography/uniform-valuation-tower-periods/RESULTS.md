# Exact finite replays

The period script chooses one prime per small format, checks the Frobenius orbit of the formal root in each binomial quotient, verifies the quadratic-chain exponent on independent test values, and checks the elementary binomial estimate for the least common multiple.

```text
prime-scale panels / quadratic systems / Frobenius steps / chains: [3, 13, 2521, 4324321] 30 460 300
elementary lcm/binomial divisibility checks: 7874
```

The second script checks the coefficient thresholds for multiplication by powers of a uniformizer in five finite Eisenstein algebras, including a quadratic unramified coefficient base and a nonrational Witt-residue coefficient. It separately evaluates the cutoff product over every element of six binary residue fields.

```text
Eisenstein quotient threshold checks / finite algebra sizes: 24 [16, 256, 64, 729, 81]
characteristic-two cutoff panels / residue products: 30 630
```

The scripts use Python's standard library. They are finite checks of the arithmetic examples and residue-ring bookkeeping, not substitutes for the elimination or stratification arguments.
