from boards import *
def boards():
 for k in (5,6):
  for row in raw(k):
   for P in ex(*row):
    N=mother(*row,P)
    if cgood(N):yield k,row,P,N
def columns(k,row,P,N):
 c,d,a,b,Z=row;m=len(Z);n=len(N);v=tuple(range(n));K=range(16)
 pairs=list(combinations(v,2));ids={p:i+n+1 for i,p in enumerate(pairs)};caps={(i,j):2-(N[i]>>j&1)-pc(N[i]&N[j])for i,j in pairs}
 # zero-cap incompatible sites cannot co-occur in the unknown neighborhood.
 no=[bits(j for j in v if i!=j and caps[tuple(sorted((i,j)))]==0)for i in v];tot=[]
 def ok(s):return not any(s&no[i]for i in inds(s))
 heights=[[0],[1<<i for i in range(8)],EX];heights2=[[0],[1<<i for i in range(8)],EY]
 for h in range(3):
  for x,y in product(heights[h],heights2[h]):
   for zz in range(1<<m):
    s=x|(y<<8)|(zz<<16)
    if not ok(s):continue
    np=2+pc(zz)+pc(y&d)-pc(x&(255^c))
    np2=2+pc(zz)+pc(x&c)-pc(y&(255^d))
    assert np2==np
    pp=[i for i in range(16+m,n)if not s&no[i]]
    if not 0<=np<=len(pp):continue
    for q in combinations(pp,np):
     s1=s|bits(q)
     if ok(s1) and all(pc(b&s1)<=2-((s1>>i)&1) for i,b in enumerate(N)):tot.append(s1)
 B=[99-n]+[14-pc(w)for w in N]+[caps[i,j]for i,j in pairs]
 C=[[0]+[i+1 for i in inds(s)]+[ids[p]for p in combinations(inds(s),2)]for s in tot]
 return C,B
