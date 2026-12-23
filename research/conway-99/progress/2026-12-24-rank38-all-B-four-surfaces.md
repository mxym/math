# Whole-domain rank-38 four-family surfaces, with genuine shell terms retained

Zhang, Yongxian

In the unrestricted atlas let B count true 337 fields; N16,N18,N20 are oriented neutral counts, and N26=344 U026 (not the raw total G026). Set S=8N16+9N18+N26+B, D=2772−G121. There are no missing-shell or graph-automorphism assumptions. Write a displayed term with a zero coefficient as absent. Each of the following is a **different simultaneous inequality**. Take their maximum, never sum their constant terms:
```
S ≥ 56130 + B/4 + 2N16 + N26/2 + N20 + (13/20)G335 + (9/4)D;
S ≥ 53721 + (3/8)B + N16/2 + N26/2 + N20/4 + (19/8)D;
S ≥ 511827/10 + (44/105)B + (107/210)N26 + (2/21)N20
       + (7/8)G228 + (523/210)D;
S ≥ 22402624/465 + (1501/3255)B + (137/465)N18 + (1727/3255)N26
       + (12/1085)N20 + (424/465)G228 + (102118/322245)G335 + (8038/3255)D.
```
The first G335 coefficient is rounded **down** from 0.650609110…; the checker prints the full exact value. Other retained coefficients are exact. All other positive rows have been dropped, not moved across different certificates.

These four inequalities are direct nonnegative row sums on the original 138 coordinates. The complete four-family, no-rank-drop lower-bound proof pins the two input SHA256 values in commit 0f9fdf6f4ddb890cf268fb022819b11d6ba90f6b. Run `python 2026-12-24-rank38-all-B-four-surfaces-verify.py /path/to/original/atlas-and-unres`; no optimizer, floating point or optional dependency. Positive/signed row counts are 50/46, 42/8, 46/14, 55/45 respectively. Color rows are read from the unrestricted global sources; the handful of special atlas labels are already true positive rows of the pinned user's original four-family proof. The nonnegative term D uses the unconditional at-most-two-directions per physical principal edge (with two orientations). The checker verifies each conversion involving W and U, including the raw G335 or G228 contribution, by equality on every original coordinate.

The previous unrestricted joint lower bound, at weakest S≥233703/4+B/16, remains simultaneously valid, as does S≥B. Ignoring all nonnegative shell terms, the five nontrivial slopes followed by the trivial slope one switch in increasing B at **12244, 19272, 2132172/37, 142793/2, 78409184/877**. This is a certified envelope, not a proof that it attains an integer or graph minimum. In particular if all three neutral families of the four-family cover vanish, S=B and B≥ceil(78409184/877)=**89,407**. More precisely 1754B≥156818368+36N20+2968G228+(102118/99)G335+8038D on this face (the G335 coefficient need not be rounded). This is a positive demand, not a proof that no such face exists.

Apply the original combinatorial trimming with no double charging: R′−B≥S−55440, as well as the existing integer floor R′−B≥2988. For example at B=25000,50000,75000,85000 the new necessary integer excesses R′−B are at least **7656,17031,27323,31935** respectively, before the nonnegative inventories in the table. The proof is independent of the additional histogram/long-axis constraints; those can be added to the same system (9d61763b), but are not inputs of these four certificates.
[Exact verifier](2026-12-24-rank38-all-B-four-surfaces-verify.py) independently executed against the hash-pinned original archive: all four inequalities reproduced on all 138 coordinates, exit 0. The example integer excesses and the pure-337 endpoint were also independently checked.
