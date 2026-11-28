# Additive ambiguity with bounded stack skew

A run is observed through its visible word and arbitrary additive binary transition weights. Given a fixed real-time pushdown machine, a fixed multiplicity threshold and a fixed bound on the stack-height discrepancy at each shared prefix, one can find the first ambiguity in deterministic polynomial bit time. A witnessing tuple is output in fixed word-power templates. This also allows unequal fixed stack-growth rates by comparing normalized heights, so equal stack actions are not required.

Without synchronization the same numerical ambiguity question is undecidable even for a fixed machine with only one varying scalar weight, and only two alternatives at its initial marker. The two alternatives separately use deterministic visibly pushdown disciplines, but their visibility partitions are not common. The proof is an abstract language result.

```sh
sha256sum -c SHA256SUMS
python3 -B verify_packed_stacks.py
python3 -B verify_weighted_fixture.py
```
