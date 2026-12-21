# Five crossing orbits excluded for one angle-two pair

Zhang, Yongxian

From the [four-crossing theorem](../2026-12-21-dark-four-crossings/README.md), one angle-two pair of cost-21 directions has fourteen possible crossing orbits. Exact integer Farkas certificates exclude orbits 0, 1, 2, 4, and 5 for all associated wing labels and mate permutations. Nine crossing orbits remain. The result is rank independent and does not by itself eliminate angle two.

Extract `replay.tar.gz` and run `python3 verify.py` with NumPy. The verifier generates 3,447 admissible outside columns in the five systems and separates each system using fixed integer rows. The exact margins, ordered by orbit, are 18,856,780; 128; 176; 128; and 40. The archive README gives the condensed 39-station census and why enforcing local admissibility is a relaxation, not a hypothesis about global wing realizations.

Replay SHA-256: `10ac56c6e3ea6ddd2a249f6f5bcc5ded018d0126415085e485f4f1ed365a0e58`.
