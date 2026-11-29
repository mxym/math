# State-size thresholds for iid counts without independent words

A stationary finite Markov model can match every independent multinomial count law while its ordered words are dependent. For a single window and a binary alphabet the minimum is five edge-emitting states, or three deterministic states per label. For three or more labels, edge emissions require at least three states, and deterministic labels require at least two nonsingleton classes.

For binary joint counts in every partition into at most `b` consecutive blocks, the exact thresholds are `3b+2` edge-emitting states, or `2b+1` deterministic states per label. The first ordered discrepancy ranges from `2b+2` through `d-b` or `d-2b`, respectively, with every delay attainable. The single-block binary count testing horizon is exactly `d`.

Read `PROOF.md` and `UPSTREAM.md`. The four exact standard-library fixtures run in this order:

    python -B check_deterministic_labels.py
    python -B check_edge_emitting.py
    python -B check_multicolor_threshold.py
    python -B check_joint_block_counts.py

Their combined output is `RESULTS.txt`.
