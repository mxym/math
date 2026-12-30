import itertools,numpy as np
from collections import Counter
cs=range(4)
profiles=[(1,(3,5,6,9,10,12)),(3,(5,6,9,10,12)),(5,(3,3,6,9,12))]
def cases():
 for pid,(g,far)in enumerate(profiles):
  nc=[g>>i&1 for i in cs]
  y=[5-sum(m>>i&1 for m in far)for i in cs]
  opts=[]
  for c,ic in enumerate(nc):
   T=[]
   for a in range(ic,5-ic):
    for bl in range(6+ic-a+1):
     br=6+ic-a-bl
     if min(5-a-bl,5-a-br)<0 or min(bl,br)<1+ic:continue
     T.append((a,bl,br))
   opts.append(T)
  for O in itertools.product(*opts):
   if any(not 3<=O[c][0]+O[(c+2)%4][0]+far.count((1<<((c+1)%4))|(1<<((c+3)%4)))<=6 for c in (0,1)):continue
   if any(abs((5+nc[c]-O[c][0]-O[c][2])-(5+nc[(c+1)%4]-O[(c+1)%4][0]-O[(c+1)%4][1]))>1 for c in cs):continue
   if any(10+nc[c]+nc[(c+1)%4]-O[c][0]-O[c][2]-O[(c+1)%4][0]-O[(c+1)%4][1]+far.count(1<<c|1<<((c+1)%4))>10 for c in cs):continue
   yield pid,O
if __name__=='__main__':print(Counter(p for p,x in cases()))
def full(pid,O):
 g,far=profiles[pid];ic=[g>>c&1 for c in cs]
 F=[]
 def put(count,bl,i,c,W,V):
  if count:F.append((count,bl,i,c,W,V))
 for c in cs:
  put(1,1<<((c+2)%4),'C',c,0,-ic[c]);put(1,15,'L',c,-2,1)
  if ic[c]:put(1,15^(1<<((c+2)%4)),'v',c,-2,1)
  a,bl,br=O[c];l=(c-1)%4;r=(c+1)%4
  put(5-a-bl,1<<c|1<<l,'v',c,-1,0);put(5-a-br,1<<c|1<<r,'v',c,-1,0);put(a-ic[c],1<<l|1<<r,'v',c,-1,0)
 for m in far:put(1,m,'f',-1,-2,1)
 for i in cs:put(5-sum(m>>i&1 for m in far),1<<i,'f',-1,-1,0)
 n=[sum(cnt for cnt,m,j,c,w,v in F if w==-2 and m>>i&1)for i in cs]
 v=[sum(cnt for cnt,m,j,c,w,v in F if w==-1 and m>>i&1)for i in cs]
 tar=[ic[(i-1)%4]+ic[(i+1)%4]-2*n[i]+2*v[i]-ic[(i+2)%4]for i in cs]
 slots=[4-3*ic[c]-ic[(c+1)%4]-ic[(c-1)%4]for c in cs]
 def rec(c,rem,H):
  if c==4:
   if any(rem):return
   B3far=22-sum(ic)-sum(slots)
   Bfar=66-4-24-sum(ic)
   add=[(B3far,0,'f',-1,0,-1),(Bfar-B3far,0,'f',-1,0,0)]
   yield tuple(F+H+add);return
  B=O[c];L=[c,(c-1)%4,(c+1)%4];k=slots[c]
  for a in range(min(B[0],k,rem[c])+1):
   for b in range(min(B[1],k-a,rem[L[1]])+1):
    d=k-a-b
    if d>B[2]or d>rem[L[2]]:continue
    rr=list(rem);ex=[]
    for ub,t,i in zip(B,[a,b,d],L):
     rr[i]-=t
     if t:ex.append((t,1<<i,'v',c,0,-1))
     if ub>t:ex.append((ub-t,1<<i,'v',c,0,0))
    yield from rec(c+1,rr,H+ex)
 yield from rec(0,tar,[])
if __name__=='__main__':
 H=Counter();S=Counter()
 for p,O in cases():
  z=sum(1 for a in full(p,O));H[p]+=z;S[p]+=z>0
 print(H,S)
