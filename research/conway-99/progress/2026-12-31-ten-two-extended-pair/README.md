# Two more low-positive ten-odd populations are impossible

Zhang, Yongxian

Under exactly the hypotheses and zero-based numbering of the 33-station extension theorem (commit d4b7ad677b6f363be027e8084f8b074a7b6582fe), neither population **2481** nor **2809** can arise. This leaves only **405** among the eight two-positive ten-odd populations. No three-positive case or other odd weight follows from this check.

Use the original physical 99-site histograms, independent 19 negative doubles, and the unrestricted eight ten-site support topologies, with no additional graph symmetry. For 2481 the enumeration gives 2742 inequivalent odd edge words. Two complete cores survive the first exterior-signature propagation; all extensions fail in six branching nodes. For 2809 it gives 3739 odd words and nineteen such cores, all refuted in 181 branching nodes. The whole domain is **6481 impossible / 0 open / 0 budget**. The two searches test 12910854 and 12566979 exterior-row candidates respectively, with repetitions across different cores allowed. No numerical optimizer or search cutoff eliminates a word.

**Replay.** Python 3, NumPy, GNU C++17 and GMP. Place the original 357 source package from the above commit beside this directory, or supply its path. Run `OPENBLAS_NUM_THREADS=1 python3 -B check.py /path/to/357/source`. This wrapper pins and checks every actual source dependency (SHA-256 in manifest.json), compiles into a temporary empty directory, rebuilds both source populations, forces the strict zero-extension/budget assertions even on the new parent IDs, and checks each domain total separately. To rerun only one of the two, append its index. first.log is the first complete per-parent trace, not an input to the verifier.
