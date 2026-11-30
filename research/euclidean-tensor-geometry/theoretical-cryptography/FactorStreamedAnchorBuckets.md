# Streaming projected supports and packing signed bucket entries

This is a memory follow-up to [online signed pruning](FactorOnlineSignedMessagePruning.md) on its same circuits and physical 0.05 bias budget. It changes the representation and iteration, not the signed-error theorem or elimination order. The 18-wire depth-10 peak process RSS falls by more than half. It is a deliberate time/space trade: the large dense raw exact comparison remains faster.

## Compact entries

An intermediate signed message has nonzero integer values and one binary key of length w per retained entry. Let b=1+bit_length(max absolute value). When w+b<=64, encode (key,value) in the single unsigned word

    key * 2^b + (value + 2^(b−1)).

The signed value is recovered exactly. Sorting packed words implements key order (keys are unique), and a search for key*2^b finds the entry or its absence by checking the high bits. A message wider than this test uses separate exact key/value arrays; arbitrary-precision messages are never silently rounded. Small dense arrays remain permitted under the earlier 4,096-cell limit. Sign buckets themselves still use exact int64 with a checked product bound, or Python integers.

Packing alone was not enough. The old projected anchor required forming an array of all keys with the eliminated coordinate deleted, followed by a full unique/sort. That temporary can dominate RSS independently of how small the permanently stored messages are.

## Stream an anchor without its complete projection

For a candidate child anchor, denote the eliminated coordinate bit by s. Read its present sparse keys in small chunks. Emit the projection of every key with s=0. Emit the projection of a key with s=1 **only if** its complementary key obtained by toggling s is absent. Each projected key corresponds to at most two original entries. This rule emits exactly one representative when there is one or two, and none when there is no source support. It certifies the same cover as a global unique of the deleted-coordinate keys, without constructing the global array. There is a first pass to count projected keys for choosing an anchor and a second pass to generate their free-interface completions in chunks. An inexpensive lower bound from half the populated source keys avoids comparing candidates already known not to beat the best.

This method may change candidate order because the original sparse key order is not necessarily the sorted projected order. The signed truncation still combines both actual branch contributions before any edit and debits exactly the declared exterior-weighted tail. There is no correctness requirement that two runs choose the same dropped labels. The total physical bound remains the one in the predecessor note, and no dense support or complete Pauli table is added.

## Measurements

The widths, circuit-to-factor planning, positive envelope and 0.05 budget are unchanged. RSS is the actual peak of a whole replay process under single-thread NumPy rather than the nominal live-byte sum. Timings vary with load.

| Circuit and representation | Width | Generated candidate labels | Total retained nonzeros | Dropped nonzeros | Cert. bias error | Solve s | Peak RSS MiB |
|:--|--:|--:|--:|--:|--:|--:|--:|
| 15/16 old sparse | 18 | 7,590,262 | 7,106,494 | 38,460 | .04992382 | 1.19 | 52.5 |
| 15/16 packing and streamed anchor | 18 | 7,590,185 | 7,106,336 | 38,541 | .04990394 | 1.55 | 44.9 |
| 18/10 old sparse | 25 | 89,960,513 | 80,336,902 | 1,349,937 | .04990891 | 17.60 | 575.4 |
| 18/10 packing only, full anchor projection | 25 | 89,960,513 | 80,336,902 | 1,349,937 | .04990891 | 23.31 | 572.1 |
| 18/10 packing and streamed anchor | 25 | 89,960,513 | 80,336,902 | 1,349,937 | .04990891 | 19.89 to 30.21 | 263.4 to 264.7 |

For 18/10 the exact proved bound and the rational estimate 42656945802083/281474976710656 are unchanged in the streamed replay, and the maximum completed output still has 8,280,304 entries. The packed lane's logical live-array peak falls from about 195.4 MiB to 130.2 MiB, but packing **alone** does not substantially affect process RSS. The large practical saving is avoiding the complete projected-support temporary. The 15/16 run's independently enclosed difference is <.00011481, and the 18/10 run's is <.00003181.

The fully instrumented 18/10 run reads 69,510,197 keys in preliminary anchor counts and 60,910,584 while generating the selected anchors, with 35,753,950 and 31,441,470 complementary-key probes respectively. These are additional work, not counted as evaluated output labels in the table. For 15/16 the corresponding key read counts are 4,457,514 and 2,868,495. This is not a generation-time win across all work, or a conversion of exponential worst-case width to polynomial work. The predecessor exact raw dense lane solves 18/10 in about 3.15 seconds at about 677 MiB RSS, versus about 20–30 seconds here at 263–265 MiB. Planning is additional; it was 6–10 seconds on the two shown streamed 18/10 replays.

    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 verify_factor_streamed_anchor_buckets.py
    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 verify_factor_streamed_anchor_buckets.py 15 16
    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 verify_factor_streamed_anchor_buckets.py 18 10

Run normal Python. The first command checks 100 little exact and approximate networks including exercised packed messages, optimistic/nonoptimistic anchors, and 39 genuinely changed approximations. The next research question is whether this companion lookup/search can be reduced while retaining the memory saving, or whether an algebraic change to the physical signed contraction eliminates the earlier wide live supports. These are separate from whether P=BQP.
