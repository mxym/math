# Necessary spectrum and mod-five coloring of a 444 shore

Zhang, Yongxian.

A charge-four norm-44 marking is −1_H, where H has 44 vertices. The marking row says the graph B induced by H is 4-regular, and every one of its 55 exterior vertices sees exactly eight vertices of H. Write χ_B(t)=det(tI−B), F for the 44-by-55 rectangular cross-adjacency, and r for the global F7-Seidel rank.

On the constant line the principal Q_H=27I−9B+J has eigenvalue 35, and on its 43-dimensional rational orthogonal complement it equals 9(3I−B). Accordingly det Q_H = −35·3^86 χ_B(3). Comparing with the full-rank Gram minor formula det Q_H=3^86·7^(44−r)·k² from the [square-minor theorem](README.md) gives, for r≤42,
```
       −χ_B(3) = 5 · 7^(43−r) · s²
```
for some nonnegative integer s; indeed −5χ_B(3)=7^(43−r) k² requires 5|k. Zero is allowed. For even rank r≤42, this says the characteristic value is zero or minus 35 times a square, with the square root further divisible by 7^((42−r)/2). The simplified exponent convention is not used for r=44.

There is also a rank-independent geometric mod-5 refinement. The full Q/63 mod5 is a symmetric projection onto a nondegenerate 44-dimensional space; its dimension is 44 since the nonzero Smith factors of Q divide 63. On H, Q_H·1=35·1=0 mod5. The 44 projected columns at H have singular Gram there, so fail to span the nondegenerate 44-space. Some nonzero coefficient vector h supported on H therefore satisfies Qh=0 over F5. But Q·1_H has outside coordinates 44−9·8=−28≡2, so h is not constant on H. Write h=c·1_H+x, with x supported on H and Σx=0; this decomposition is unique because 44 is nonzero mod5. The inside and outside equations for Qh now give
```
        x ≠ 0,     B x=3x,     Fᵀ x=−2c·1.
```
Thus a proposed 44-site quartic shore has an actual nontrivial mod-5 eigen-coloring whose weighted neighbor sums are equal at all exterior vertices. The characteristic obstruction only involves the 44-site subgraph; the constant-sum strengthening can be used as exterior incidences become available.

The existing triangle-switch, overlap and rooted-444 packets examined specify local labels and population counts, not a complete 44-vertex candidate adjacency list. No additional incidence bucket is claimed excluded by this application alone.