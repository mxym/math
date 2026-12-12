# Four binary linear-code distances from the Sidon upper bound

Author: Zhang, Yongxian.

The [upper bound of 76 for Sidon sets in the binary space of dimension 12](https://github.com/mxym/math/blob/428c93aeaf4d984774200976bb45bb069ece34b2/research/theory-2026-12-12/sidon12-upper-76/README.md) gives the following exact optima for **binary linear** codes. The direct CodeTables entries, checked December 12, 2026, provide the matching constructions; their listed upper bounds are shown for comparison.

| Length and dimension | Listed interval | Exact optimum |
| --- | --- | --- |
| [[76,64]](https://www.codetables.de/BKLC/BKLC.php?k=64&n=76&q=2) | 4–5 | 4 |
| [[77,65]](https://www.codetables.de/BKLC/BKLC.php?k=65&n=77&q=2) | 4–5 | 4 |
| [[77,64]](https://www.codetables.de/BKLC/BKLC.php?k=64&n=77&q=2) | 5–6 | 5 |
| [[78,65]](https://www.codetables.de/BKLC/BKLC.php?k=65&n=78&q=2) | 5–6 | 5 |

A linear [76,64] code of distance at least 5 would have a 12-row parity-check matrix in which no nonempty set of at most four columns sums to zero. The 76 columns are nonzero and distinct. Adjoining zero gives a 77-point Sidon set, contrary to the cited bound. For [77,65], shorten in a coordinate whose projection is nonzero. This reduces both length and dimension by one and does not reduce distance, so distance at least 5 is again impossible.

For [77,64] or [78,65], a code of distance at least 6 could be punctured once without changing dimension and with distance falling by at most one. This would yield one of the two excluded parameter sets at distance at least 5. The listed constructions therefore attain all four optima.

These are consequences of the same Sidon bound, not new computations. They do not decide whether a 76-point Sidon set, or equivalently a binary linear [75,63] code of distance at least 5, exists.
