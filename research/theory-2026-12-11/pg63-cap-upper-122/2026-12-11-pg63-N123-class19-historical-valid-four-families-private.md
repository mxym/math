# N123 class19 exact previously completed rows
Source named N123-J9-K19-Class19-normalized-parallel-verify.py, verified SHA b37510944de363b2fdaaa3d9b284b1096736abd5edcba053ca73d5dfa1782b3c. The following are actual observed worker stdout lines from the 20:14–20:21 orchestration (some appeared before early stop; the last line was handed back at cancellation). They are preserved here because the cancelled multi-family driver did not reach its outer combined-exit logger. Out columns: raw matched pairs, number of exact independent hole-cap calculations, successful independent pair count, placeholders / first successful witness information.

N123 start exact class19 normalized banks 17664 129172 512
N123 fully normalized class19 left indices 1560 76 17893 4 4 4
N123 exact class19 family shard 47/46 0 0 17664 76 [1237564, 5569060, 0, 0, 0, 0, 0, 0]
N123 exact class19 family shard 47/45 0 0 129172 76 [8853317, 24430436, 0, 0, 0, 0, 0, 0]
N123 exact class19 family shard 46/46 0 0 17664 1560 [25983160, 111483720, 0, 0, 0, 0, 0, 0]
N123 exact class19 family shard 46/45 0 0 129172 1560 [186622105, 362848582, 0, 0, 0, 0, 0, 0]

These are complete actual ranges and exact zero at the source's target-pair lists, not evidence about its unfinished (45,45) branch. None uses P2, numerical relaxation or an assumption confined to the original J. For replay one can run the complete parallel source; the only outstanding scope is H45/H45 width26+26, which now also has a dedicated full-joint verifier as a safety fallback. This note does not claim the parent driver exited 0; it was canceled after the row-specific worker confirmations as we repaired the earlier published P2 issue.
