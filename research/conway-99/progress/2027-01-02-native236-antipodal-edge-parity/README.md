# An antipodal edge-pair parity on native 236 excludes the 751 boundary

**Zhang, Yongxian.** On the rank-38 L+226 face the number of unoriented true 018 axes is **at least 752**. In particular the last F=1,N=751 cell is impossible. This result does not exclude the whole face or all cells at 752.

### A physical involution, before using the spectrum

Use the station columns (d_u=(3I-A)e_u), (D_S=\sum_{u\in S}d_u). For a native (original zero-residue) charge-two, square-norm-36 field X, mark an unordered pair of **anticomplete, disjoint positive-single edges** E,F. Write S for their four endpoints. Since there are two edges inside S, the station product gives
```
||D_S||² = 21·4 − 14·2 + 2·4² = 88,
X·D_S = 4(7·1+2·2) = 44.
```
Send (X,{E,F}) to (D_S−X,{E,F}). The new charge is 4−2=2; its squared norm is 88−2·44+36=36. It is native. At each marked endpoint its value is (3−1)−1=1; the graph and the marked edges have not changed. The map is involutive. If it fixed a field, D_S would be even in every entry. Outside S the contact numbers k=|N(v)∩S| would be even, with sum 4(14−1)=52. Yet the total of binom(k,2) outside S is at most 2·1+4·2=10 from the six pairs in S. For even k, binom(k,2)≥k/2, a contradiction. Thus the flag count is even *for each fixed pair of physical edges*, not merely on summing over supports. In fact this station argument applies to any sign-stable residual bank closed under the indicated translations; we use only the native bank below.

### Exact rank-38 parity, with all raw species accounted for

Use the [native 236 census](../2027-01-01-native236-odd-stock/), [236 positive-path theorem](../2027-01-02-native123-path-surplus/) and [all-mate deficit](../2027-01-02-original137-all-mate-general/). K counts genuine native 236s; M=3I+J+2(Q−P) counts those with one negative double **and no positive double**. Here I,J are genuine independent-, respectively one-edge-positive native 339s, Q counts genuine 446s and P its paired-zero subclass. The other original raw 236s are literal sums on adjacent stations (no positive singles), or S+d_r for a genuine native 123 S, whose positive singles are a subset of the six S-positives and hence span at most one edge. This includes members of this positive-double class that also have a negative double. A triple coordinate or two negative doubles without a positive double is impossible by the same signed-shift census. Thus no omitted raw class carries a marked pair.

Let n_j count members of the K+M population with j positive-single edges, j=0,1,2,3. Let T be the genuine native 123 count, E123 their positive-edge total, and W=9T−5E123 the number of positive three-vertex paths in these 236s. Every such path is its field's entire set of two positive-single edges. In all other cases the positive graph is a matching, so for j=2,3 it contributes respectively 1,3 marked pairs. Consequently
```
                 K+M − n_0 − n_1 − W ≡ 0 (mod 2).
```
In particular B=2n_0+n_1 must be at least 1 if K+M−W is odd. A pointwise strengthening: for **every physical edge E**, the number of K+M fields that have exactly two disjoint positive-single edges, one of them E, is even. Indeed the flag total with E distinguished in the pair remains even by the same involution, while a three-edge matching containing E contributes two. This is separate from any edge-count parity on the original 221 parameters.

### Two boundary applications

If T=H=0 (H is native, not the graph-wide Hoffman count), then J=T+E123−P implies J=P=0. Now W=0, M=3I+2Q. The cited all-mate inequality gives Δ≥3(I+Q)+2B. Thus, **whenever K+I is odd on this face**, one must have Δ≥3(I+Q)+2, allowing Q>0. In particular do not omit the two shifts per unpaired genuine 446 from the population count.

The exact [complement-congruence census](../2027-01-02-rank38-446-complement-congruence/) establishes T=H=0 in these bins and gives, with (F,N,U,Δ,I,Q,K,H₂,S20) in that order, just (1,751,304,94,30,1,425,5,5326) at F=1,N=751. Here K+M=517 is odd, whereas Δ−3(I+Q)=1 permits no B>0. At F=0 the same upstream work excludes 750 and 751, and the [two mixed edges theorem](../2027-01-02-rank38-no-749-two-mixed-edges/) excludes the remaining 749. All smaller values being absent, N≥752 follows. At F=1,N=752 the additional cell (1,752,303,93,30,1,433,2,5314) fails by the same argument (525 is odd, zero slack). The other four cells at that bin and all three current F=0,N=752 cells are **not** declared impossible here.

**Replay.** `python3 -IB verify.py`, standard library only. It enumerates all induced positive-single shapes on up to seven sites obeying the published path condition with components of degree at most two, checks the parity contributions and the pointed-edge version, and checks all upstream 751/752 cells and the integer lower bound. The 221-coordinate reconstruction of the cell lists is the cited companion's `windows.py`; it is not replaced by an LP rounding assumption here.
