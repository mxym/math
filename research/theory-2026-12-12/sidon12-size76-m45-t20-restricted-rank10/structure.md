# Size 76, m45 and t20: full actual A29 peak rank and radical H45 pairing

Author: Zhang, Yongxian.

Necessary structural reduction. Here \(|S|=76\) is binary Sidon in \(\mathbb F_2^{12}\), its maximum eleven-width is 45, and its maximum nine-width is 20. The XOR \(g=\oplus S\) is nonzero; all H45 normals have \(u\cdot g=1\). The two cited finite local inputs are the already published phase-one and phase-two local scope sections of the [size-77 m45,t20 proof](https://github.com/mxym/math/blob/795d3701d2476372b5045210da5c19eaa5d85efb/research/theory-2026-12-11/sidon12-size77-m45-t20/README.md#2-phase-one-exclude-the-20997-shape), not its size-77 global inference.

## Genuine A29 and local C20 chart

Global cap10≤29 from \(76\le a+3(45-a)\). Every true H45 has an actual A29: otherwise its affine evaluation code is binary \([45,12,d\ge17]\). The affine span is full by cap10≤28. Removing the support of a minimum word gives an \([45-d,11,\ge\lceil d/2\rceil]\) binary residual: kernel exactly the minimum word, and weights of a word and its sum with that word add to \(d+2w_{\rm residual}\). Pad to length28 if needed and parity extend to impossible \([29,11,\ge10]\) (Jaffe, DOI 10.1016/S0012-365X(99)00135-1). A29 has a true C20 by the same Jaffe obstruction directly on length29. Its three full ambient ten-companions have sizes16,16,15 since they sum 47 and each is at most16.

No actual H45 contains a true A16 of dimension eight. Indeed under cap9=20 its fifteen parallel eight-banks have capacity4 and total60, so each has exactly4; every real hyperplane through that A16 has width16+7·4=44. Thus every actual C20 inside H45 has intrinsic eight-cap≤15, even if an A16 elsewhere exists.

For any true C20 peak of a true A29, let \(n_x\) be the exterior nine-widths in the actual Fano quotient and \(d_x=9-n_x\), \(\sum d_x=7\). Every line has deficit at least2. Each zero lies on three disjoint remaining pairs with deficits 2,2,3, so \(d_x\le3\). A line with labels \(d=(0,0,2)\) would be a real 20+9+9+7 H45, prohibited by the published phase one because that C20's intrinsic eight-cap is at most 15. Three zeros would force three distinct sums of two zeros each to have deficit at least3, exhausting more than7. Exactly one zero gives the profile \(0,2,1^5\); two zeros give \(0,0,3,1^4\), with their sum the unique 3. These are necessary profiles for a true C20 in A29, not separate existence assertions. For the particular A29, **both actual ambient 16-ten banks split 8+8 at every actual C20 peak**: their two component nine-banks have deficit2, and split 9+7 would be precisely the excluded phase-one line.

If the real A29 peak-normal span had rank≤9, take either of those actual B16 mates in a true H45. The physical hypotheses of the old phase-two finite checks now hold: true C20 intrinsic eight-cap≤15; R9 and two Q/B8 banks; real final caps 20 and29; and mate balance at every actual signed peak. The fixed catalogue showed only sources842/845 have rank<10 owners and their true 220+220 balanced tails both vanish. Thus every actual A29 in S76 has rank10. Since both B16 XORs vanish on every real peak normal, they vanish. This inference does not assume XOR of S is zero.

## Radical pairing of actual H45 normals

Let \(M\) be the polarization matrix of \(q(u)=\binom{(76-W(u))/2}{2}\bmod2\), so \(Mu=\sum_{x:u\cdot x=1}x+(u\cdot g)g\). Write \(H=g^\perp\), \(r=\operatorname{rank}(q|_H)\), and \(R=\operatorname{rad}(q|_H)\). For any A29 choose the two **true** H45s formed using its two B16 neighbors, with normals \(u,v\) and actual affine offsets \(b,b'\). They each have XOR equal to the actual A29 XOR \(c\), so \(Mu=c+b g\), \(Mv=c+b'g\). Therefore \(u+v\in R\). The third affine hyperplane in this real hyperplane pencil through A29 is the actual H44 made with its B15 companion, and its XOR is \(g\) (as both complementary B16 XORs vanish). In particular its normal is a nonzero element of \(R\cap q^{-1}(0)\) because its actual signed width yields \(|W|=12\) on this even frequency. Both H45 mates have the same physical XOR center \(c\), which lies in the actual A29 flat; the B32 complement of the H44 has XOR0.

Thus every H45 normal has an actual distinct H45 partner in its \(R\)-coset. More precisely its real A29 sections correspond one-to-one with the actual partners whose intersection is width29. The q-on-radical-zero subgroup \(R\cap q^{-1}(0)\) is mandatory: if it had no nonzero vector the branch would already be impossible.

## In restricted rank 10, a single genuine H44 and exact palette conditions

If \(r=10\), \(R\) has one nonzero vector \(v\). Then \(q(v)=0\), all actual H45s pair via \(u\mapsto u+v\), and each H45 has exactly one A29. Each pair intersects in an A29 contained in the distinguished true H44 side of \(v\); call its 44 points \(A\), with genuine parallel exterior \(B\) of width32. We proved \(\oplus A=g,\oplus B=0\). Translate coordinates so the H44 is the side \(v=0\). If \(a,b\) are the two signed local Walsh sums, the two full lifts are \(a+b,a-b\). For \(h\cdot g=1\) one has \(|a|\in\{2,6,10,14\}\), \(|b|\in\{0,4,8,12\}\), and \(|a|+|b|\le14\). Any magnitude14 must occur in both lifts (not one), and the signs must agree because their actual common A29 is on the distinguished H44 side. Thus the only possibilities for \((|a|,|b|)\) are
\[
(2,0),(6,0),(10,0),(14,0),(2,4),(6,4),(2,8).
\]
For \(h\cdot g=0\) and \(h\ne0\), both amplitudes are multiples of four with sum at most12. These are tight necessary physical moment constraints for the rank10 branch; no profile feasibility or impossibility is claimed here.
