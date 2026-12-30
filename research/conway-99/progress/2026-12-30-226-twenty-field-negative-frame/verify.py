from itertools import combinations
p=range(4); A={0,1}; B={2,3}
K=lambda a,y:('k',*sorted((a,y)))
S=lambda y,a:('s',y,a)
E=[(a,y) for a in p for y in p if a//2!=y//2]
cc=[frozenset((a,y)) for a in A for y in B]
ii=[frozenset((a,K(a^1,y))) for a,y in E]
bb=[frozenset((a,S(y,a))) for a,y in E]
assert len(set(cc+ii+bb))==20 and len({S(y,a) for a,y in E})==8
# Strictly 22 distinct when one private on each diagonal carries a root at h.
for q1 in (K(0,2),K(1,3)):
 for q2 in (K(0,3),K(1,2)):
  assert len(set(cc+ii+bb+[frozenset(('h',q1)),frozenset(('h',q2))]))==22
H=372;g=8316-H
assert [g-4*H,2079-5*H,2079-5*H-H//2]==[6456,219,33]
assert max(8316-h for h in range(8317) if 2079-5*h-h//2<=0)==7938
assert 4*g-16632==15144
# Complete pair of negative-link populations at the shared positive a.
# Its mate pair h,alpha is labelled 0,1; the other common cap u is label 2.
N=range(14); nI=[set(t) for t in combinations(N,8) if 0 in t and 1 not in t and 2 not in t]
for typ in [1,2]:
 nC=[set(t) for t in combinations(N,8) if {0,1}<=set(t) and (2 in t)==(typ==2)]
 h={}
 for b in nI:
  for c in nC:
   # + at c-only negatives not removed by the station correction on h,u.
   k=len((c-b)-{0,2});assert k==8-len(b&c)-(typ==2) and k<=5
   h[k]=h.get(k,0)+1
 print('cap',typ,'joint link pairs',sum(h.values()),'max positives',max(h))
print('central/full/strengthened, exclusion threshold (conditional), central one-cap invoices:',6456,219,33,7938,15144)
