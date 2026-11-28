# Exact finite checks

```text
$ python3 verify_block_recoding.py
Prouhet partitions: 48; equal-jet orders checked: 120
exact original-alphabet words: 144; invertible common blocks: 6
$ python3 verify_trajectory_grading.py
graded ranks: 3 operators and their strides, including a complex Jordan pair
exact observation counts: 48 supports including transient and invisible coordinates
```

The recoding checker generates Prouhet colours directly from digits and verifies equality of derivative or binomial moments before and after time spacing. It also verifies the common-unit identity and equality of the emitted word and the stepped wide observation, including two inputs with overlapping cyclic spaces.

The grading checker computes exact Krylov ranks and verifies that period representatives span every quotient in the image filtration, before and after a time stride. The last comparisons use the exact binary size formula for a two-dimensional unipotent block, then show its behaviour with a transient nilpotent coordinate or a fixed invisible expanding coordinate.

Both scripts use only the Python standard library. These checks are finite and do not estimate an asymptotic constant. `sha256sum -c SHA256SUMS` verifies the six payloads.
