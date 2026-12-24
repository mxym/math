# Every named selected sector is occupied; at least six equitable sectors survive

Zhang, Yongxian

Assume rank 42 and selected unit support contained in `{026,228,230}`. No restrictions on eligible Fano lines or auxiliary stocks are made in Sections 1–2. We use the [whole-graph normalization and identities](https://github.com/mxym/math/commit/6a9814da67cfe52718c59cab7a0d556af8be5821) and [signed integrality](https://github.com/mxym/math/commit/6ad3a9280a5985dbae804b68117bade9b9cf786c). Put \(M=G_{222}, B=N_{014}, S=G_{123}-99-7B, p=M+S\); set \(y=G_{335}/8,t=G_{444}/8,h=8(y+t)\). These are nonnegative, with \(h\in4\mathbb Z\). \(B\) counts both directions of each eligible Fano line. For \(a>0\), \(g_{an}(c)\) counts genuine fields of the indicated *positive* charge and signed residue \(c=(x,y')\); \(c\) and \(-c\) are not assumed interchangeable. For neutral fields negation gives equal opposite populations; neither is divided by two. The norm circle is \(6(x^2+y'^2)=9n-11a^2\) in \(\mathbb F_7\); the eight signed residues on each nonzero circle are permuted transitively by isometries of the auxiliary plane, without assuming any graph automorphism. The bounds are on literal graph shell populations. The cited unit-transfer ledger has no subtraction at 228 or 230; the only raw-to-unit correction at 026 is the absent 121 source.

## 1. Three lower bounds in every signed residue

For any *admissible* signed residue of the given shell,
\[
 g_{026}(c)\ge585+5p+37B+2t/3,\quad
 g_{228}(c)\ge1243/16+97S/112+6B,\quad
 g_{230}(c)\ge30319/200+189S/100+1347B/100+124y/115+1439t/1725.
\]
In particular the integer lower bounds are **585, 78 and 152 in each individual signed sector**, not averages or all-sector totals.

## 2. Equitable 33-set sector coverage on the whole face

Write \(X_c=g_{333}(c)\); these are equitable 33-sets, with \(A1_T=6\mathbf1-4\,1_T\). Their norm circle has \(c\cdot c=5\) in the ordinary two-dimensional dot product modulo seven. For distinct \(c,d\), if \(c\cdot d=4,3,2\) respectively,
\[
 X_c+X_d\ \ge\ 4243/113,\quad 101,\quad 47
\]
respectively. (The integral first bound is 38.) Opposite residues have dot 2; orthogonal residues are the only remaining pair type. Thus **at least six of the eight signed sectors contain an equitable 33-set**, and all four antipodal lines are represented. Any two empty sectors must be orthogonal: no three nonzero vectors on this anisotropic plane are pairwise perpendicular.

An empty sector implies \(h\ge3572/9\), hence \(h\ge400\); two imply \(h\ge1880/3\), hence \(h\ge628\). By \(G_{333}=404+8p+48B+h/2\), one missing sector requires at least 604 equitable sets in total and two at least 718. No feasibility claim is made at either threshold.

## 3. Exact sectors when h=0

Every shell's deviation from its signed-rotation average is then a multiple of one explicit vector. In particular four equitable sectors contain \(101/2+p+6B+\alpha\) sets and the other four \(101/2+p+6B-\alpha\). The four canonical neutral 022 sectors split equally with counts \(27+p/2+3B\pm\alpha\), forcing \(|\alpha|\le27+p/2+3B\). **All eight** equitable sectors consequently contain at least \((47+p)/2+3B\) sets. Here \(p\) is odd and \(2\alpha\) odd; in the smallest numerical inventory \(G_{333}=412\), the counts lie between 24 and 79, not necessarily all equal.

## 4. Exact certificate and conventions

Run `python verify.py rank42-one-fano-rich.tar.gz` with Python 3.10+, NumPy and SymPy. The [pinned public source archive](https://github.com/mxym/math/tree/2b6a274df0a988b4701d0367b72dd661968ee9f5/research/conway-99/progress/2026-12-22-rank42-one-fano-rich) supplies the auxiliary short-shell decompositions, not the face assumptions or endpoint inventory. The checker includes the raw 014 sector; it is isotropic and contributes no independent directional deviation. All forbidden raw species, including the universal 224 absence, are exactly those justified in the signed-integrality source above.

For the ordinary means, the integer rank-46 equations over 51 species include
\(2W_{333}-2M-2W_{123}-y-t+2B=-97\), the literal mass identity in the normalization \(W_{333}=G_{333}/8\). They yield the affine mean of every shell in \(M,S,B,y,t\). The directed theta coefficients for degrees 2, 4, 6, 8, 10, 14, the four translates, all 16 gluings and ten test directions give 4,480 actual homogeneous equations. Subtract each shell's rotation mean and eliminate its last deviation by the zero sum: 292 named coordinates, 51 shells, 241 free coordinates. Modular elimination merely selects 233 independent genuine rows. Each claimed identity is checked against the exact *rational* span of those rows, and its scalar mean is checked symbolically. Thus no numerical dual, LP status, or assumption that all sectors have the same size enters the proof. On \(h=0\) the rank rises to at least 240; the displayed primitive nonzero direction is checked against all 4,480 rows and both absent shells. This proves the exact one-dimensional assertion.

For example, at the representative neutral residue \((0,2)\),
\[
g_{026}(0,2)=585+5p+37B+2t/3
+\tfrac32[g_{335}(1,0)+g_{335}(6,0)]
+\tfrac34[g_{444}(0,2)+g_{444}(0,5)]
+\tfrac5{12}[g_{444}(2,0)+g_{444}(5,0)] .
\]
All extra terms are nonnegative actual populations. The other bounds use similarly explicit positive prices in the checker. For the conditional bounds, the negative coefficients on one or two \(X_c\) are identities before imposing their vanishing; all remaining prices are nonnegative. The representative equitable residue \((1,2)\) meets the other seven in four orthogonal-group pair orbits, checked by the dot products above.

These are necessary conditions, not an exclusion of this support or of rank 42.


Independent cold replay regenerated all 4,480 signed identities, exact ordinary rank46 and directional rational rank233 (rank240 at h=0), all three individual and five combined prices. Exit 0. The explicit 026 price includes 5 G222 in addition to 5 S, as written above.
