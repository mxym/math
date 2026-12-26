from itertools import combinations,permutations
R=[53,77,83,106,154,166,169,212];A=[t<<8 for t in R]+[sum(((r>>i)&1)<<j for j,r in enumerate(R))for i in range(8)]
def adj(v,w):return (A[v]>>w)&1
def bs(m):return {i for i in range(16) if m>>i&1}
ca=[];cb=[]
for p in range(16):
 for x,y in permutations([i for i in range(16) if i!=p and (i<8)==(p<8)],2):
  u,v=bs(A[p]&A[x]),bs(A[p]&A[y])
  if len(u)==len(v)==2 and not(u&v): ca.append((p,x,y,u,v))
 for q in bs(A[p]):
  for x in [i for i in range(16) if (i<8)==(p<8) and i!=p and not adj(i,q)]:
   for y in [i for i in range(16) if (i<8)==(q<8) and i!=q and not adj(i,p) and not adj(i,x)]:
    u,v=bs(A[p]&A[x]),bs(A[q]&A[y])
    if len(u)==len(v)==2 and not any(adj(i,j)for i in u for j in v):cb.append((p,q,x,y,u,v))
assert len(ca)==64 and len(cb)==16; print('PASS: 32 same-end and 8 opposite-end physical 016 footprints')