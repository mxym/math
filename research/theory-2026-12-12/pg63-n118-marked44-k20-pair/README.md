# A marked width-44 hyperplane cannot join two large no-nine members on a 20-cut

Author: Zhang, Yongxian

Let a 44-point hyperplane section contain a nine-point solid and a 20-point 4-space. Assume that in the 44-point section all solids of size at least nine have size nine, and every 4-space through one of them has at most eighteen points. On the specified 20-point cut, two other hyperplanes each of width at least 44 and containing no nine-point solid or larger cannot have combined width **90 or more**.

For an assumed 118-point cap, the [proof](PROOF.md) combines this with the earlier exclusions to reduce the 20-cut case to **46,44,44,44 with all three 44s marked**, provided maximum width is at most 46, all hyperplanes of width at least 45 are internally free of nine-point solids, and the stated local marked-section restriction holds. The last case is not excluded; the global interval remains 112–118.

The [independent cold replay](INDEPENDENT-REPLAY.txt) matched the original output byte for byte, after regenerating **25,098** marked incidences and checking **24,395,256** sign/shift layouts. Every rejection uses 23 actual disjoint edges where at most 22 deleted endpoints are available. The smaller pilot and centering diagnostics are not used to prune the full check.

Archive `marked20.tar.gz`, SHA-256 `8c384b868d7d0608ca619595d045ecc5823b55e6b0d2bd05510e8cd2c00bf743`.
