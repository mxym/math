# A mixed-projection exclusion for size 76, m45, t20, restricted rank ten

Author: Zhang, Yongxian.

**Scope.** This is an exclusion of the entire specified rank-ten branch, not of all m45 or all size76. The restricted quadratic is on the genuine nonzero total-XOR annihilator, dimension 11. Use the exact earlier local [phase one and phase two](https://github.com/mxym/math/blob/795d3701d2476372b5045210da5c19eaa5d85efb/research/theory-2026-12-11/sidon12-size77-m45-t20/README.md#2-phase-one-exclude-the-20997-shape) only within their audited physical scopes. Their transfer to the present actual size76 geometry is proved in the [companion structural reduction](structure.md). The full ambient polar rank is not being used as the parameter.

The transferred local theorem forces every actual H45 to own an A29 of full actual peak-normal rank10. Its two physical ambient parallel B16 banks are even at every peak and hence have XOR0. The two actual H45s containing A29 then share its XOR, and their normals differ by a genuine nonzero radical vector of \(q|_{g^\perp}\). Their common third pencil member is a real H44 of XOR \(g\), with real parallel B32 of XOR0. When the restricted rank is ten, the radical has dimension one, so all H45s are partnered along the same direction, with each pair’s common A29 contained in the same actual side H44.

Use physical affine coordinates with this H44 at transverse side0, write \(A=A44\), \(B=B32\), and regard their literal parallel charts as subsets of \(\mathbb F_2^{11}\). Their XORs in those charts are respectively \(g\ne0\), zero. In particular \(g\) is in the common chart direction. Their literal pair-direction sets \(D_A,D_B\) are disjoint by Sidon. Define \(\epsilon_A=1_{D_A}(g)\), \(\epsilon_B=1_{D_B}(g)\); their sum is at most one.

For a local frequency \(u\) with \(u\cdot g=1\), let \(a=\widehat{1_A}(u)\), \(b=\widehat{1_B}(u)\). The lifts have actual Walsh \(a+b,a-b\). As the total set's cap11 is 45, \(|a|+|b|\le14\). Because \(a\equiv2\bmod4\) and \(b\equiv0\bmod4\), the combination attaining 14 at exactly one lift cannot occur: every such true H45 is paired simultaneously under the sole genuine radical direction. The only allowed magnitude pairs on this actual odd coset are
\[
 (2,0),(6,0),(10,0),(14,0),(2,4),(6,4),(2,8).
\]
Let \(y\) count its \(|b|=4\), \(x\) count its \(|b|=8\). Exact orthogonality over 1024 odd frequencies gives \(4x+y=2048-128\epsilon_B\). Thus the normalized odd coefficient product satisfies
\[
 E_{\rm odd}(a^2b^2)\le(576y+256x)/1024=128-8\epsilon_B+y/2. \tag{1}
\]

## Real quotient pair mass

Let \(T_B(g)\) be the number of actual four-element subsets of \(B\) with XOR \(g\). Exact second/fourth odd moments of this width32 bank are \(32-2\epsilon_B\) and \(3008-368\epsilon_B-24T_B(g)\). On this coset \(b^4=64b^2-768\,1_{|b|=4}\) since \(|b|\le8\). Hence \(T_B(g)=40-10\epsilon_B+y/32\).

Project the actual \(D_B\) into \(\mathbb F_2^{11}/\langle g\rangle\). A nonzero class occupied by both pair directions \(\{t,t+g\}\) gives a unique unordered pair partition with sums \(t,t+g\). If the underlying pairs are disjoint this is one of the three pair partitions of an actual four-element B subset of XOR \(g\); Sidon ensures no repetition across those partitions or across distinct four-sets. If the two pairs meet, their two other endpoints are the unique actual \(g\)-pair (only when \(\epsilon_B=1\)), and the common endpoint is one of the other30 points. Each such endpoint yields a distinct nonzero quotient class, since a collision among them would imply an additional \(g\)-pair. Therefore the exact number of doubly occupied nonzero quotient classes is \(3T_B(g)+30\epsilon_B=120+3y/32\). With \(|D_B|=496\), the number of singly occupied nonzero classes is \(256-\epsilon_B-3y/16\).

Put \(C=|D_A\cap(g+D_B)|\). A double B class cannot contribute since \(D_A\cap D_B=\varnothing\); the zero class cannot contribute since 0 is no pair direction. Thus
\(C\le256-\epsilon_B-3y/16\).
Expanding \(a^2=44+2\widehat{1_{D_A}}\), \(b^2=32+2\widehat{1_{D_B}}\), odd orthogonality equals value at 0 minus value at \(g\). The zero mixed convolution is zero by actual disjointness, so
\[
E_{\rm odd}(a^2b^2)=1408-64\epsilon_A-88\epsilon_B-4C
\ge384-64\epsilon_A-84\epsilon_B+3y/4. \tag{2}
\]
Combining (1) and (2) implies \(256-64\epsilon_A-76\epsilon_B+y/4\le0\). The left side is at least180. Contradiction.

## Extra necessary statement at lower restricted ranks

The mixed projection calculation is intrinsic to any actual generated H44/A44+B32 with these XORs, irrespective of rank. For a fixed such H44, allow the three possible odd exception pairs \((2,12),(6,8),(10,4)\), occurring \(z,p,t\) times respectively. Each such odd frequency corresponds to a physical pair of ambient lifts with only one true H45, so cannot be paired by this H44's direction. The moment proof above with \(4x+y+9z=2048-128\epsilon_B\) gives
\[
T_B(g)=40-10\epsilon_B+(y-15z)/32,\qquad 
C\le256-\epsilon_B-3y/16+45z/16.
\]
The corresponding product upper bound is \(128-8\epsilon_B+y/2+2p+t\), because the \(z\) term cancels when substituting \(x\). Hence
\[
45z/4+2p+t\ge256-64\epsilon_A-76\epsilon_B+y/4\ge180.
\]
At least 16 distinct true H45s cannot be paired by the chosen H44 direction, although each must be paired by some generated radical H44. Consequently at least two distinct genuine nonzero radical H44 directions must be available. This also excludes any lower-rank scenario with only one generated physical direction, but it does not exclude all remaining ranks.
