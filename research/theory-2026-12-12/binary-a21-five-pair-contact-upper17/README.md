# Five distance-20 pairs in a hypothetical 44-word binary code

Author: Zhang, Yongxian.

Assume a binary code of 44 **even** words of length 21, minimum distance at least ten, with exactly five unordered pairs at distance 20. Delete the ten endpoints and call the remaining set of 34 words Z.

* The column energy K defined in the Structure proof is exactly 60.
* Within Z there are at most **17 unordered distance-12 pairs** (q ≤ 34 ordered pairs). This is a constraint on distances, not a bound on the size of Z.
* Each distance-18 pair has at most eight distance-14 neighbours in total. Each degree-three vertex of the distance-16 graph has at least one neighbour of lower degree.

These necessary conditions do not settle the five-pair case, say anything new about fewer pairs, exclude 44 words, or supply a construction.

## Reproduction

This archive includes the complete chain. No online data or solver is needed. Extract into a clean writable directory with Python 3.10+, NumPy, GNU C++20 (a 64-bit target with 128-bit integers), sha256sum and a POSIX shell. Leave assertions enabled. From its root run:

    sha256sum -c SHA256SUMS
    sh replay.sh

The second command reruns all the long searches. Each directory also has independent commands in its README. The directly new Q40 and Q34 calculations can be run separately in 15-Q40 and 16-Q34. Read their proofs together with the earlier modules identified below. The driver prints results; check the terminal lines against those in the proofs, not just the exit status. The root checksums cover the original submanifests, proofs, programs, certificates and terminal records.

## Identification and dependencies

00-Structure contains all files of the earlier archive in mxym/math at commit ee16146ec90bfad71c3b6d664b0eeb35340e98c7, path research/theory-2026-12-12/binary-a21-size44-structure/binary-a21-size44-structure.zip (ZIP SHA-256 f543149aede74e859c1b540d1a5af7293d6241f49a1fa06e5354b5a90d0a4040), plus the accompanying REPLAY.txt. Follow its internal 01–05 order. FivePairs is 00-Structure/05-FivePairs (README SHA-256 5a0813cb934013b15adf34bd7537419da64469b3b0197ad272b8169a1313e001). The short range clarification in 13-Cap60 before Section 1 applies to the cited FivePairs script and is also reproduced below.

All remaining dependencies are included in full here. For each, TERMINALS.txt reproduces the recorded terminal block of the corresponding proof. These are the existing calculation results, not an assertion of a second independent rerun of every long search. In 08-Cap68 the five14 and five16 logs also include intermediate counts. Counter ordering and some recursion call counts can vary as indicated in the proofs.

| Directory | Earlier modules to consult | README SHA-256 |
|:--|:--|:--|
| 06-Cap84 | 00 | 18d0eca5fb66871a0c4cdf852b1ce07dd09df63d67ad235119ee2e4fd2ef4544 |
| 07-Cap76 | 00,06 | c0ed70963732fc3f647f267a7d14516f31a409dbf7cf002f7938a29c60df4771 |
| 08-Cap68 | 00,06–07 | 98b5955223c2e620ae7a774a0034ec0a6bde11092b8e2cc8789bd580811685d2 |
| 09-NoFull68 | 00,06–08 | 5fd4d853f0f6e4f69ffeb5ea10e73a00717e30027d1ca93f4a617131b39cbed1 |
| 10-NoAllH | 00,06–08 | 2387cacb4de80353671ca94433a1deabc3d918207d71343afcb1b77b3de26216 |
| 11-Bicyclic | 00,06–08,10 | f01eaf7971a02e6932f0811df0fb9459637477b7bb2a2ec7f5529ea8e7157b02 |
| 12-Nine | 00 (basic identities) | dd4cf383bd2dda1529c7a383e73c55f68107cb0f2fc97131bf8e92582c6f213f |
| 13-Cap60 | 00,06–12 | 0c6dbfeeddc1d02d06a18234f5257ab5c7d1b2c219f51c8720fca5de30a168e1 |
| 14-Q48 | 00,06–13 | fb6ab5c4e39a2f3f6f362eb44ee8e82cfa5bd24272a9c352631a46a6bd208a58 |
| 15-Q40 | 00,06–14 | 5cc05edf43b7d7d5ecc7bfd6d55011196498802f9785d93be7910fc9ab9345be |
| 16-Q34 | 00,06–15 | 446551377ae32b0a3ae76f0a8a7d6a4a616077fb40e0dbcbaa3f760b61666d09 |

In particular:

* 09-NoFull68 uses the budget-20 plain test (23 charts); only this completed threshold is used by 15-Q40. The upper limit on a clean family fed to this test comes from 08-Cap68.
* 11-Bicyclic uses 10-NoAllH including the sparse parity and repetition arguments.
* 12-Nine supplies both ten- and nine-neighbour exclusions. The nine-neighbour search is needed for 13-Cap60 and 16-Q34, not for the Q48 local ten-neighbour test.
* 13-Cap60 includes the actual plus generator and plus_cover.cpp. The first three charts are run at 20 and the remaining 92 at 19. The two-root test here supplies the inputs argument of 16-Q34, which also includes its own double.py and its modified paired.cpp.
* 14-Q48, 15-Q40 and 16-Q34 reduce the contact count at K=60 successively. The local tests reused across energies are justified by their anchor and distance hypotheses, not by applying a global conclusion outside its hypotheses.

**Range clarification for FivePairs.** For $m\ge6$ the safe loop bound for $j$ there is $\lfloor(d_{\max}+3f)/6\rfloor$. The shorter $\lfloor d_{\max}/6\rfloor$ in the cited script omits only the following impossible branch. For $n=26,28,30,32$ the values $d_{\max}=5,20,37,56$ with $f\le\lfloor d_{\max}/21\rfloor$ allow an extra $j$ only for $n=32,f=2,j=10$. Then $b=3i+2j+k-f\le18$ forces $i=k=0$, $b=18$, $h+q+e\le2$, $N=j+2k-4f=2$ and $t\ge18$. At least $t-N\ge16$ cubic vertices must be full, impossible for $q\le2<2(n-19)$ by the full charts of FivePairs Section 3. Thus the quoted conclusion is unchanged.
