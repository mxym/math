# A consumable left ticket for the rank-56 machine (nonblank input)

**Classification.** This is an input-dependent theorem about maxilism's existing eight-state binary machine, not a new standard blank-tape BB(8) lower bound. With 64 short tickets on the initial tape, this particular computation actually halts, leaves more than Graham's number of ones and takes more than Graham's number of steps. The table has not changed. No blank initializer that prints these tickets has been proved.

**Contribution:** mxym, December 2026. The underlying machine, reset sweep, raise/blocks/feedback/halt machinery and the identification of its evaluator with base-2 hyperoperations are due to the cited upstream work. Here the new ingredient is a 19-cell replacement for the last reset window. It subtracts four cells from the old final head position, changing the parity of the next rank and making the word of tickets into a finite iteration counter.

* [Proof, including the explicit base-3 Graham comparison](proof.md)
* [Standard printed table](machine.txt), [independent local checker](verify.py). Run `python3 verify.py` (no external packages). The finite checks are sanity checks and the complete 19-cell leaf; the unbounded proof is in the text.
* [maxilism, pinned rank-56 formalization](https://github.com/maxilism/busy-beaver-research/tree/a959a4ac70e2e5a3ae3f95cc622eee4dbe74a5a2/support/verification/bb-8-2/rank56/lean), CC-BY-4.0; symbols and citations in the proof follow that source.
