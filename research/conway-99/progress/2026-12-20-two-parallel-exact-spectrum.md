# Exact spectrum and cycle tests for two parallel six-grid roots

Research progress, 2026-12-20. Zhang, Yongxian.

Suppose two parallel rows of a 3×3 rook grid H in a hypothetical SRG(99,14,1,2) are six-grid roots. Their exterior groups X,Y each contain five triangular prisms; the third 30-site group Z consists of ten disjoint transversal triangles linked by three same-hue perfect matchings. See the [two-parallel pure-matching note](2026-12-20-two-parallel-no-vertical-pair-preservation/README.md) for this construction; it does not assume the third row is a six-grid root. Contract those ten triangles to obtain a loopless cubic multigraph G on ten vertices, retaining the three perfect matching colors. Write F for the 60-site graph induced on X∪Y, C for the adjacency on Z, and χ for the monic characteristic polynomial of an adjacency matrix. The following identity holds for every realization and does not depend on enumerating possible G:
```
χ_F(x)=(x−8)(x+2)(x−1)^7(x+1)^5(x−3)^18(x+4)^8 χ_G(x²+3x−1).
```

First remove from the 99-space the invariant 18-dimensional subspace spanned by the nine individual H vertices and the nine collective (root group, physical hue) indicators. Its invariance follows from the fixed local and cross-group hue degrees: an exterior site of group i and hue j has one neighbor at each hue within i and 1,2,2 neighbors of each other group (one at its own hue). The trace on the 18-space is 9: the H diagonal is zero, and each collective exterior cell has internal valency 1. Remove the four independent sum-zero prism-constant differences in each of X and Y. These are +3 eigenvectors: each remote exterior site sees exactly one point of each prism of a high root, and no other group distinguishes two prism constants. The orthogonal remainder of dimension 73 has trace −33 and, being perpendicular to constants, only eigenvalues 3 and −4. Their multiplicities are 37 and 36.

Split this 73-space into the 46-dimensional X,Y part B and the 27-dimensional Z part C′ (C less the three hue indicators). For any real symmetric A with eigenvalues 3 and −4, its resolvent is ((x+1)I+A)/((x−3)(x+4)). The principal-complement determinant identity, applied to the bottom right 27-dimensional block of this resolvent, gives
```
χ_B(x) = (x−3)^10(x+4)^9 det((x+1)I_27+C′).
```
This follows directly by the inverse Schur formula at generic x, then by polynomial identity, including at both poles. To rebuild F, reinsert eight prism-contrast constants of eigenvalue 3, the two X,Y group constants of eigenvalues 8 and −2, and the four collective hue contrasts with eigenvalues +1,+1,−1,−1. The last two statements follow from intrinsic collective J3 and crossing aggregate 2J3−I3. Conversely C′ is obtained from C by deleting its collective hue matrix J3, whose eigenvalues are 3,0,0. Therefore
```
χ_F(x)=(x−8)(x+2)(x−1)^2(x−3)^18(x+4)^8 χ_C(−x−1).
```

For the last step, let S be the 30×10 site-to-triangle incidence matrix and P the adjacency permutation exchanging paired sites along each multigraph edge. Then C=SSᵀ−I+P, P²=I, SᵀS=3I, and Sᵀ P S=G with edge multiplicity. From det(I−UV)=det(I−VU), using ((t+1)I−P)^−1=((t+1)I+P)/(t(t+2)), one gets
```
χ_C(t) = [t(t+2)]^15 det(I−((3t+3)I+G)/(t(t+2)))
       = [t(t+2)]^5 χ_G(t²−t−3).
```
Now put t=−x−1 to obtain the claimed formula.

Three direct consequences:

1. Each candidate F must have exactly eighteen +3 eigenvectors. The −4 multiplicity is eight plus the number of connected components of the cubic multigraph (the multiplicity of its eigenvalue 3). No eigenvalue of F lies strictly in either (1,3) or (−2,−1), since |ν|≤3 for each eigenvalue ν of G.
2. Conversely the degree-20 part left after removing the displayed degree-40 prefactor must be a degree-ten polynomial in x²+3x−1, in particular invariant under x↦−3−x; it then recovers the uncolored cubic spectrum exactly. Neither this nor the gaps are claimed sufficient for a 99-point graph.
3. Write d=Σ_{v<w} binom(m_vw,2), the number of pairs of parallel cubic edges with the same unordered endpoints. Then tr G²=30+4d. A pair of roots x²+3x−1=ν contributes 119+40ν+2ν² to the fourth moment and −393−165ν−15ν² to the fifth. Adding the prefactor gives tr F⁴=8880+8d, tr F⁵=24540−60d. Equivalently F contains exactly 210+d ordinary four-cycles and 2034−6d ordinary five-cycles, so #C5+6 #C4=3294 independently of G. Here cycles are non-induced and unoriented: in an 8-regular graph each basepoint contributes 8·15 non-cycle closed four-walks; the only shorter odd cycles contributing to tr F⁵ are triangles, and there are precisely twenty of those. The five-walk correction per triangle is 30(8−1): 30 walks wholly on it, plus ten for each of its 3(8−2) external incident edges used immediately out and back. No mixed X/Y triangle is possible because each site sees just one vertex of each remote prism. These checks apply directly to candidate signed physical permutations and are not graph-existence conclusions.