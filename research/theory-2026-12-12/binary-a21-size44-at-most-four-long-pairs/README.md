# At most four distance-20 pairs in an even binary (21,44,10) code

Author: Zhang, Yongxian.

Every set of 44 even binary words of length 21 and minimum distance at least ten has at most **four unordered pairs at distance 20**. The result excludes the entire five-pair branch and does not exclude a code with 44 words or improve the general interval 42–44. It does not assert that four such pairs can occur.

Start from the [public cumulative Q34 proof archive](https://github.com/mxym/math/tree/663df2a4b8645c1c0b96c68e95e342626234a1fe/research/theory-2026-12-12/binary-a21-five-pair-contact-upper17). Then, in order, use these fixed packages. See [the dependency and replay notes](DEPENDENCIES.md) and [the last step](FINAL-PROOF.md).

| Step | Archive | SHA-256 |
|---|---|---|
| SixEights | [binary-a21-five-pair-six-eights-20261212.zip](binary-a21-five-pair-six-eights-20261212.zip) | `b1eed58f933d262a4dfa862cacdaccb855f27bacfc4317c89dffdab260b50ea0` |
| TenPairs | [binary-a21-five-pair-ten-H-pairs-20261212.zip](binary-a21-five-pair-ten-H-pairs-20261212.zip) | `e5e8b40eeacc38566cecef9eb109fc72498f1c07fa2754ffa08057a84603205d` |
| NinePairs | [binary-a21-five-pair-nine-H-pairs-20261212.zip](binary-a21-five-pair-nine-H-pairs-20261212.zip) | `e39be9d7ee8cfc022e7516ffc17a58c41c89d5b404f57a4f599d746a10d6513e` |
| FourProfiles | [binary-a21-five-pair-four-profiles-20261212.zip](binary-a21-five-pair-four-profiles-20261212.zip) | `b7f105bed48e46d5049d0db3312b3ccce17a5871cb3517b9b9c31e19f8997a69` |
| SoleProfile | [binary-a21-five-pair-sole-profile-20261212.zip](binary-a21-five-pair-sole-profile-20261212.zip) | `e4cf9c7fb12555a9f14167db7716db25fe07d40a97bb3a2b9bad237313d3694c` |
| Final energy-three exclusion | [binary-a21-size44-at-most-four-pairs-20261212.zip](binary-a21-size44-at-most-four-pairs-20261212.zip) | `12602e5dedb4481e53f73d559c45f3e4d05ac3f0d8e654779c361160bc5458d2` |
 
The independent checks include complete fresh replays of SixEights, TenPairs, NinePairs and SoleProfile, verification of all final label-preserving mappings, and the analytic FourProfiles argument. The final extension enumeration also has the author’s complete fixed-package replay and exact terminal receipt; the independent final-step run here exercised all its mappings, not a second full extension enumeration. See [the independent replay transcript](INDEPENDENT-REPLAY.txt).
