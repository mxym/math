# Independent ten-position parity support cannot have six positive sites on a full L+226 square

Zhang, Yongxian

Consider rank 38, palette L+226, four true one-negative-cap 226 mothers in the four directions of the same square C, and their sum W minus (3I−A)1_C. If the ten odd positions O are independent, the layer where exactly six of them are positive is empty. This result concerns only the zero-edge case. Along with the [eight-edge exclusion](https://github.com/mxym/math/commit/f60e11d0fbf56fba0a1b35a535d6fb553f85ba54) and the [ten-word census and positive bound](https://github.com/mxym/math/commit/f6cab910e65aec407ab84121733a1e395e746c39), any remaining six-positive ten-word has O equal to a square and six isolated sites.

Use the same sign-mask census, 18 named vertices, and neighbor columns as the cited eight-edge proof. Here the induced graph on O is the empty graph, so there are no internal pair-choice columns, no positive/negative correction terms in their absence, and no restriction that the four-hits must belong to I. A corner may have four odd neighbors; all 430 role profiles are used, without the eight-edge corner filter. The all-site numbers with 0,2,4 odd neighbors are 34,60,5. Each odd site neighbors exactly two four-hits by the weighted two-step equation. All other rows (named degrees and codegrees, mother-neighbor quotas, actual wing mate, opposite-group balance and the at-most-three distinct missed-positive pairs for the degree-two centers of I) are unchanged necessary conditions from the cited proof. The generated system allows all fractional populations satisfying these rows; none are feasible.

Decode the supplied price, then independently regenerate all matrices and run the signed integer inequalities:
```sh
python3 -IB parents.py >parents.rows && python3 -IB unpack.py >prices.txt && c++ -O2 -std=c++17 replay.cpp -o replay && ./replay prices.txt <parents.rows
```
The three base64 pieces are numbered in concatenation order; the standard-library unpacker checks the plaintext SHA-256. Do not disable C++ assertions. Expected: 430 domains, 284 distinct prices, 1,207,829 columns, least strict integer difference 1. The four-edge case is not decided by this bundle.
