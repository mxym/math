# Length–matrix fibres of abstract affine walks

For an integral affine walk constrained by a finite strongly connected graph, observe its endpoints, exact length, and homogeneous matrix product. When the homogeneous constrained joint spectral radius is 1, the possible differences of additive endpoints are exactly a translation kernel of the normalised loop group. Its rational span and the unique observable additive class are computable. Fixed dimension gives polynomial bit complexity, and an abelian finite grade gives uniform polynomial bit complexity without enumerating its elements. At every sufficiently large legal length, the number of distinct affine actions, the number of observed products, and the maximum size of a positive fibre have sharp computable polynomial orders.

These are abstract matrix/combinatorial statements. The computation is conditional on a realised observation; it neither decides reachability from unpromised data nor recovers individual words or the whole positive fibre.

* [Proof](PROOF.md) and [prior scope](UPSTREAM.md).
* Exact finite replays: `python3 -B verify_positive_fibres.py` and `python3 -B verify_log_lifts.py`, Python 3.9+ standard library only.
* [Expected output](RESULTS.md); `sha256sum -c SHA256SUMS` verifies the packet.
