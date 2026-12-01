# Four complete high-rank clearings in an eight-state binary blank halter

Machine and construction: **mxym**. The [proof](proof.md) starts from a standard all-zero tape, proves explicit halting, and gives a quantitative lower bound for both runtime and terminal population. It also compares both actual quantities with one specified earlier eight-state machine; this is not a claim of official leaderboard recognition. See [comparison data and pinned sources](comparison.json) for the scope and attribution.

The ASCII [machine](machine.txt) uses standard initial state A. Run `python3 verify.py` with no dependencies, compare [expected output](verification-output.txt), and optionally run `sha256sum -c SHA256SUMS` for the five primary assets. The finite verifier accompanies the all-parameter proof rather than replacing it.
