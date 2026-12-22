# Exact rank-38 terminal-six upper band \(B\ge100249\)

Zhang, Yongxian

The two proof trees rule out the integer interval \(100249\le B\le100260\) in \(Q=1,T=E=0\) under the already certified terminal-six assumptions. This is not a graph nonexistence proof. It uses the previously certified upper \(100260\) (1c1ae9df486a7a103bc05d4a9eb5a4408de1d12b) to supply the top of the interval, and the independent high-band shell proof giving \(G014=0\) for all \(B\ge100229\) (8852e555217de91b10ceccdc531785a649094267). It uses neither the new G022 low-degree coclique conclusion, nor any unproved DPP or fixed-C bound. The 249 shell count certificates in cb1454b11b93787703cba11b3986cd9217624114 are not needed either.

The verifier and its source use the exact low-tail chart of 3d9c83e34328cb67121fc06be204cc2bf4af7909, SHA256 59274faea6646cad1e1900aed2668abd575addaa3b38ebc690918fa1fe655a35, the identical six upstream artefacts, and the published full-deck bill \((12,8,4,4,6,0,2,0,0,0,0)\) (d95efdfa). The two proof trees respectively fix \(G=0,1\) where \(G\) is the number of genuine shared-zero marks in the unique charge-three original nonunit field \(Q_0\). Since \(T=E=0,Q=1\), there is just this one field with two independent positive singles, and one negative double. The eigenrow at the double forces it to neighbor both positive singles, two of whose common neighbors are available. The other common neighbor is zero or negative. Thus \(G\) is 0 or 1, not \(G014\); \(G014\) is zero on both trees.

| File case | Nodes | Leaves | Gzip bytes | SHA256 |
|---|---:|---:|---:|---|
| G0 | 2461 | 1598 | 90196 | a6b3863c102a4410f67710e1933e7267fa38f06a4522b893ff225cafcadaebaa |
| G1 | 3534 | 2191 | 101950 | 28f7e175d754505862f4e1da31401336c6cd663522c548b900762fc55197f336 |

Concatenate the numbered pieces in ascending order, separately for each tree. For example, `cat G0-block*.b64 | base64 -d > G0.json.gz` and `cat G1-block*.b64 | base64 -d > G1.json.gz`. The gzip hashes above identify the complete inputs. The command is:
\[
 \texttt{python verify.py OLD TRANSFER STATION UNRES CONVEX STOCK JOINT G0 G1}.
\]
Input order is exactly the old verifier, transfer-reduced gzip JSON, original archived stable station atlas gzip tar, four original arrays in old order, then both proof trees. Optional FLINT accelerates RREF only; CONWAY_PURE_PYTHON=1 uses exact Fraction throughout. No optimizer runs at replay.

## Integral branch forms

The names are the same genuine quantities used in the older integer packages. \(B\) and the other \(G\)-shell symbols count actual directed raw shell fields, hence integers. \(I\) counts actual oriented native unit 028 fields; \(i=I/2\) is integral by free sign negation. \(R\) counts their positive-edge flags in this \(T=0\) branch (no extra raw correction), and \(r=R/2\) is integral: for a given unit neutral \(f\), summing \(Af=-4f\) on its equally-sized positive/negative shores shows the same internal edge count on both; pair \(f,-f\). \(S=S_g\) is the actual count of unit 236, and \(\mathrm{Spar}=(S-1)/2\) is integral by the previously certified \(S\equiv Q\pmod2\) (1b74856d) and \(Q=1\).

\(n\) counts isolated positive sites of actual unit 236 fields, with multiplicity over fields. In \(T=E=0\) the exact ledger has zero positive whole-P3 sources (3d9c83e, and the genuine ledger); each positive shore therefore has only matching edges and isolates on seven sites. Each field's isolated count is odd; \(n-S\) is even and \(\mathrm{NminS}=(n-S)/2\) integral. This reasoning is not an assertion of parity when true 123s are present. \(J0\) is the count of actual original native 339s with three independent positive singles; \(P,D\) are the productive shared-zero path flags and the double-negative common-neighbor pairs of these actual fields, respectively. \(X\) is the raw original \(339\) positive-zero-zero triangle flag count \(693a_{3715}\), and \(K\) the raw original \(236\) positive-positive-negative cap triangle count \(693a_{3660}\). \(Y=C137-14I-D\) on this branch is an integer combination of integers; \(W=7S+18J0+11Q_0-2R-2D\) is as well. The eleven \(m_j\) are actual unoriented two-side private pairing mask counts from the public deck result. \(\Delta125half=(2N_{125}-E_{125})/2\), with \(N_{125}=344U125\) actual directed genuine 125s and \(E_{125}=344\cdot693a_{772}\) actual positive-edge flags, is integral: the positive-edge reflection gives a fixed-point-free involution on the flagged actual fields. The station pair has some one-touch exterior sites, so half its station sum is not integral and cannot be a fixed flagged field. See e7678588 for this actual deficit.

For better branching, the trees can use three integer affine combinations, not new physical inequalities:
\[
 \mathrm{Crel1}=i-\mathrm{Spar}+J0,\quad
 \mathrm{Crel2}=5i-\mathrm{Spar}-J0-G222,\quad
 \mathrm{Crel3}=2\mathrm{Spar}+P-3D+X-\mathrm{NminS}.
\]
Exact interval duals bound a branch form above and below. Both bounds are rounded inward to the entire remaining integer interval, and every integer is enumerated. A binary split uses the full integer disjunction. Each Farkas leaf gives \(-1\) as a nonnegative rational combination after computing the exact equality quotient. The gzip gives each weight support; the verifier reconstructs its unique rational weights, checks positivity and every projected coordinate. Hence a search/LP numerical status is never a claimed proof.

## Whole-face coverage

Positive \(T\) is already covered by the independent all-\(T,E\) replay (16e7d678f68113a33fe4fe19a494b59597726815): maximum \(100172\); the \(Q=4\) positive \(T\) branch was previously excluded (411c206d3f7e62970e0d748fa7ee4aea6b0f21af). For \(T=E=0\), the four other unrestricted exact LP endpoints are respectively \(100073,100154,100025,99896\) for \(Q=0,2,3,4\). The [four separately replayable public certificates](../2026-12-22-terminal-six-other-Q-upper/README.md) use the same six original inputs. None of these four certificates assumes the new high band or \(G014=0\). Therefore the two trees together give a whole terminal-six upper \(B\le100248\), with the [previous exact lower bound](https://github.com/mxym/math/commit/f22f874eaa86f3a9a90318ba94f66497d1a47d89) \(99316\) unchanged. No other rank or family branch is claimed excluded.

Consequently the verified terminal-six interval is **99,316 ≤ B ≤ 100,248**, with gap **932**. This does not cover other rank-38 faces or other ranks.
