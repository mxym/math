# Rank 38 terminal six: actual 569 demand at B = 99316–99320

> **Later result:** the stated 99,316–99,320 band was [excluded by exact integer trees](../2026-12-22-terminal-six-low-tree-99321/README.md). The conditional deductions below remain valid.

Zhang, Yongxian

Here B is the true 337 population on the rank-38 terminal-six face.
In the five-value band 99,316–99,320 there must be at least
**1,068,829 distinct actual favorable 569 images**. The result is a
necessary demand, not a supply bound or an exclusion of this band.

## Scope of the five-value band

On the whole terminal-six face, H=0. The existing
[positive-T envelope](../2026-12-22-terminal-six-positive-T-envelope/README.md)
has lower endpoint above 99,320 in each allowed T>0 case. With T=E=0,
the four unrestricted certificates in this package give lower endpoints
99,508, 99,361, 99,479, and 99,654 for Q=0,2,3,4 respectively.
Consequently the low band forces Q=1, T=E=0. The four lower proofs
make no assumption of a common upper/lower B bound or a value of G014.

The six additional dual certificates then prove, on that band,
G123≤105, 211≤G222≤217, G333≤7, G335≤7, and G014=0. In
particular every one of the K=G222 actual 22-cocliques is nonnative
(H=0). The [certified nonnative-axis tradeoff](https://github.com/mxym/math/commit/3902f5fb129bb25224b323ad716d84fc26f8b792)
gives at least A=ceil((843754−2960·105−105·217)/95)=5371 genuine
favorable 337 incidences for each such coclique.

The [rank-free 333 Mantel bound](../2026-12-22-rank-free-333-intersection-eleven-mantel.md)
gives at most E=12 actual unordered intersection-eleven pairs when
G333≤7. The [degree-weighted inverse bound](../2026-12-22-terminal-six-333-mantel-high-band/README.md)
now gives at least A(K−E) ≥ 5371·199 = 1,068,829 distinct outputs.
These are actual unit 337-minus-coclique images. With p the number
of 337 positive sites in that inverse coclique, the numeric pattern
is 5+p negative doubles, 47−3p negative singles, and 2−p positive
singles. The negative doubles all lie in the inverse coclique and
are independent. All p=0,1,2 are allowed in the count.

## A second, distinct demand: common 337 fields on two axes

For each true 337 field b, let m_b count actual cocliques favorable to b.
Then the number of incidences of one b and an unordered pair of favorable
cocliques is Σ_b binom(m_b,2). The integer identity
binom(m,2) ≥ t·m − binom(t+1,2) holds for every nonnegative integer m and t.
Apply it with t=11 and divide by binom(K,2). Since Σ_b m_b≥5371K,
B≤99320, and K is an integer from 211 through 217, some pair of actual
cocliques is simultaneously favorable for at least
ceil((59081K−66·99320)/binom(K,2)) ≥ 267 true 337 fields.

Alternatively, discard one endpoint per intersection-eleven edge, at most
12 endpoints in total, then take exactly 199 remaining cocliques. With
t=10 the same argument gives a pair **not meeting in eleven** with at
least ceil((10·5371·199−55·99320)/binom(199,2)) = 266 common favorable
337 fields. This counts the same b favorable to both axes, not the same
569 output from two inverses.

## Replay

Run both commands with the same SHA-pinned verifier and six original
inputs as in the
[100248 exact upper package](../2026-12-22-terminal-six-exact-tree-100248/README.md):

```sh
python3 verify-other-Q.py OLD TRANSFER STATION UNRES CONVEX STOCK JOINT other-Q.json
python3 verify-shells.py  OLD TRANSFER STATION UNRES CONVEX STOCK JOINT shells.json
```

The first checks four duals (50/55/49/49 positive terms); the second
checks six duals (55 terms each) in the exact equality quotient.
No optimizer is used. FLINT is optional; exact Fraction RREF is available.
