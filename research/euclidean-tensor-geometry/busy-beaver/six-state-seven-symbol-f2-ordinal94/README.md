# A six-state, seven-symbol blank halter above f_(ω²)(94)

**mxym’s one-slot change:** F2 = `5LE` instead of `4RF` in Loader3229’s machine. The [proof](proof.md) derives a complete run from blank, shows why F2 is never needed again on the compiled path, proves an explicit halt, and establishes that both steps and terminal nonzero population exceed `f_(ω²)(94)` in the stated Wainer convention. The earlier table was listed with a bound of `> f_(ω²)(75)`. This compares published lower bounds, not the actual scores or runtimes of the two machines.

[ASCII table](machine.txt) · [zero-dependency verifier](verify.py) · [expected output](verification-output.txt)

Run `python3 verify.py` and optionally `sha256sum -c SHA256SUMS`. The finite native checks supplement, not replace, the all-parameter induction and terminal-score proof. No leaderboard endorsement is claimed.
