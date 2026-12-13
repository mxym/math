# Conditional column energy at most 84 for exactly four long pairs

Author: Zhang, Yongxian

A 44-word even binary code of length 21 and minimum distance at least ten with exactly four unordered pairs at distance 20 must have column energy **at most 84**. The [proof](PROOF.md) excludes energy 92 after the earlier [bound 92](https://github.com/mxym/math/tree/abd63f2778a88ced18a538cff535ec18a175ae85/research/theory-2026-12-12/binary-a21-four-pair-energy-cap92) and the congruence modulo eight. Four long pairs in general have not been excluded, and the unconditional interval is still **42–44**.

The [independent replay](INDEPENDENT-SCOPED-REPLAY.txt) fully reproduced the integer/component and graph certificate stage, regeneration of all chart inputs, and every local test other than TT4. It also repeated TT4 ranges **6,000–6,999** and **18,000–18,985** byte for byte. The [ledger audit](TT4-LEDGER-AUDIT.txt) verifies that the original TT4 receipts cover all 18,986 charts across 19 nonoverlapping ranges, with 13,477,874,449 calls to the main node routine and no completions. The other 17 TT4 ranges were **not** independently rerun. Full commands and original receipts are included.

Archive `binary-a21-four-pair-cap84-20261213.zip`: SHA-256 `d45167456ee37fb336ea397dd0e98076ddd85ea6e75d7af0876bd9e845624af3`.
