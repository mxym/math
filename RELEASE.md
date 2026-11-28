# Archive scope and replay

This archive candidate contains a complete proof of Conjecture 3.5, as stated on printed page 6 of Eoin Mackall's public author manuscript *A factorization algorithm based on Cohn's irreducibility criterion*, internally dated March 15, 2026. The question is specifically about bases at most the square root of the input, that is, the k=2 statistic.

Writing the conjectured exponent as 1+ε, the proof gives ε=1/2, an explicit positive leading constant and an O(x^(4/3)) error term. It proves neither an algorithm for factoring general integers nor a separate asymptotic over semiprimes or all higher-degree cutoffs. Mackall's papers and software are not redistributed; see [UPSTREAM.md](UPSTREAM.md) for the fixed public sources and credit.

The research-branch package at commit `9d1b295c2b5ab71d1bbe836f8f8471c0afd9e3e8` was independently checked for the proof, the source scope and the finite replays. Its seven exact files are reproduced at the root of this isolated archive; the remaining files supply citation, replay, and archive metadata. The proof is self-contained; SymPy is used only by the literal-definition finite check.

With Python 3 and SymPy installed, run `python3 replay.py` from any directory. It checks the bundled archive hashes, runs both verifiers on these exact files, and compares stdout to [RESULTS.txt](RESULTS.txt). No external data is required.
