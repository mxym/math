# Six two-parent sites of a unit same-slot neutral direction

Zhang, Yongxian

Use the integral fields `Ah=-4h-2a·1` of charge `a`, so `Σh=-11a`. Set `d_x=3e_x-Ae_x`, `D_C=Σ d_x`; the station identities are `d_x·h=7h(x)+2a`, `D_C²=2|C|²+21|C|-14e(C)`. The charge-two floor 22 follows from `Σ h_v(h_v+1)≥0`; the forbidden `(2,24)` and charge-one costs ≤19 are proved in [affine witness](../unpublished-neighbor-sieve/affine-witness.md). The fixed-root inverse of the sum is from [the charge-four pair ticket](2026-12-24-any-337-slot-charge-four-pair-two-roots.md), Inverting a fixed root.

Assume only the SRG(99,14,1,2) equations. Preselect one actual 337 representative per short-19 component in each slot, and take two distinct components in a slot (p,Q). Use the 337 normalization two positive, 35 negative. Write r=||b-b'||²/2, X=D_Q+2d_p-b-b', F=d_p-1-b-b'. Thus X²=76-2r, F²=108-2r; the latter has charge 4, is zero at p, -2 on Q and zero elsewhere on N(p). Suppose X is unit. Its two shores have size m=38-r; its near values are +1 on Q, -1 on the four neighborhood mates M, zero otherwise. Distinct q,q' are not needed for the incidence identity below. All prices refer to selected component pairs at their physical slot, not to all possible choices of representatives.

Each pair of Q has a unique common neighbor other than p; these six form C, pairwise distinct since any site remote from p sees just two near sites. In particular C is exactly the remote sites seeing two Q. At any remote x put c(x)=|N(x)∩Q|. Then X(x)=-c(x)-b(x)-b'(x), F(x)=X(x)+c(x)-1. In C one cannot have X(x)>0. Put t=|C∩N_X|, with N_X the negative shore; write d=Σ_{s in Q} deg_{P_X}(s), the positive incidence of Q, and k for the number of negative sites of X with no Q neighbor. Such a site must be remote and b+b'=1 there, using the unique second positive of one of the fields, hence k≤2. A positive Q site sees four plus its same-shore degree many negatives, by AX=-4X. Thus the number of incidences with N_X is 16+d; the number of covered negative sites is 16+d-t: only C can be double-covered (the four near mates are singly covered). Equating with m-k gives
```
t = r-22+d+k.
```

Write e=e(C). Use the actual charge-2 field Y=D_C-F. From D_C²=198-14e and D_C·F=7(6-t)+48, one gets
```
||Y||² = 126-2r-14(e-t).
```
Y(p)=0. Each s in Q sees exactly its three labels in C, so Y(s)=-3+2=-1. No other neighbor of p sees a member of C. Therefore (Y,p) reads Q exactly from the four negative neighbors, reads C as its six pair sites, recovers F=D_C-Y, then the selected component pair by the equal-midpoint uniqueness from the same-slot four-field argument (at r≤26 even the source pair is unique). This prices component pairs, not just a bare unmarked shell; two different slots with different p are not identified. For 20≤r≤28 one has e-t≤4, by the charge-2 lower bound 22. Equality at r=20,21,22 returns respectively the true 230, 228, 226 fields. Equality r=23 would give forbidden 224; r=24 gives a true Hoffman 222 in principle, but is excluded by the positive-on-C proof immediately below; r≥25 gives norm<22. The unit classification at 226,228,230 is unconditional: a positive double after subtracting its station gives charge 1 norm ≤17; a negative double after adding its station gives charge 3 norm ≤33, with equality only at norm 230 and value -2, when the resulting +1 at that same site contradicts charge-3 cost 33 forcing all entries 0/-1. For a Hoffman field the last 0/-1 rule applies to charge 2 at cost 22.

On C itself write m_x=1 for the t negative X values. Then Y(x)=2-deg_C(x)+m_x and hence Σ_C Y=12-2e+t. In particular e-t=4 gives Σ_C Y=4-t. One always has e≤7: interval edges between two QQ labels with a common parent account for at most four edges (at most one edge among the three labels in the matching N(s) for each s∈Q); complementary labels give at most three. Hence t≤3 in this layer, proving the promised positive on C and removing r=24. In fact the elementary local codegree verifier shows e≤6, so at least 4−t≥2 aggregate positive units occur in C. At r=22 this forces t=2 and both genuine positives of Y in C; at r=21 it forces t≥1. Each positive of Y in C sees two distinct independent negative Q sites whose other common neighbor specifies p. The attached local verifier merely enumerates all 15 undecided edges of C with the forced ten other-site incidence pattern (p, four Q and six two-parent points, 11 sites total), rejecting only an internal common-neighbor surplus. The full-scope incidence transfer itself does not depend on that optional enumeration. No bound on the total repeated-slot demand follows from these inequalities alone.

### Reproducible local codegree check

The complete enumeration of optional QQ edges gives `1, 15, 93, 279, 393, 237, 44` survivors at edge counts 0 through 6, and zero for 7 through 15. It is a necessary local test, not a host-graph enumeration. Run the following dependency-free Python 3 code.

```python
from itertools import combinations,permutations
from collections import Counter
E=list(combinations(range(4),2)); E2=list(combinations(range(6),2)); B=[0]*11
def edge(B,a,b):B[a]|=1<<b; B[b]|=1<<a
for i in range(4):edge(B,0,i+1)
for i,(s,t) in enumerate(E):edge(B,5+i,1+s);edge(B,5+i,1+t)
def ok(A):return all((A[a]&A[b]).bit_count()<=2-((A[a]>>b)&1)for a,b in combinations(range(11),2))
counts=Counter()
for v in range(1<<15):
 A=B.copy()
 for j,(a,b) in enumerate(E2):
  if v>>j&1:edge(A,5+a,5+b)
 if ok(A):counts[v.bit_count()]+=1
assert max(counts)==6
assert [counts[i] for i in range(3,7)]==[279,393,237,44]
print(sorted(counts.items()))
```
