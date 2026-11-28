# Exact replay

```text
biased two-letter exact samples: [(8, 8, 32, 17), (16, 526, 2766, 65), (32, 8908546, 64678112, 257), (64, 9747120868919060, 98890366718809428, 1025)]
centred two-step exact samples: [(4, 95, 28, 128), (8, 1113, 2156, 17152), (12, 5167, 240280, 2852912), (14, 9353, 2787320, 38824780)]
exact composition covariance panels and words: 80 7364
mixed rank and scaled diagonal variance fractions: (3, 2, 1) [(4, 165, 65536, 127, 3072), (8, 2709, 1048576, 511, 12288), (16, 43605, 16777216, 2047, 49152), (32, 698709, 268435456, 8191, 196608)]
uniform crossover enumerated weighted variance cases: 50
```

The first checker enumerates the biased two-letter inversion distribution through length 64 and the centred two-step sample through length 14. The reported quantities are integer counts, not floating point entropy claims. The second independently enumerates conditional permutations at small compositions, checks the precise covariance formula from the degenerate kernel, and tests a mixed drift-rank example and 50 exact weighted panels with moving bias. The asymptotic statement comes from the proof.
