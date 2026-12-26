# Original 221-coordinate upper inventory for the last D=384 candidate

**Zhang, Yongxian.** On the fourth rank-38 no-125 face, previous exact results reduce N=4, D=384 to L=16, C=C028/2=375, g=2772 and I=Q0=0 ([inventory](https://github.com/mxym/math/commit/d7c71bc1f727993b0275f783f610884089186eb9), [last 17-Fano exclusion](https://github.com/mxym/math/commit/00c9b0c7ac69c8f760a1fe6334585ab32d60b3d7)). On this entire remaining case let U=G123−99−7G014 count all true 123 fields. The exact upper price (not needing g=2772 or a new Fano lower charge) is U ≤ 17779/386 < 47, hence U≤46 and there are at most 42 nonnative targets. This is the algebraic half of the exclusion with the empty illuminated-root tariff.

    python -IB verify.py source.zip base.py replay.tar.gz joint.b64 H0_directory nine_parent_verify.py

The standard-library checker verifies all 221 coordinates and signs of every inequality multiplier from pinned inputs. It uses no distinction between the two support choices for 228.
Independent cold replay passed all 221 coordinates, 25 positive and 66 signed multipliers, giving the exact upper bound stated above.
