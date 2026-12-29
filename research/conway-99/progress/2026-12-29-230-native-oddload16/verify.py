from itertools import combinations,product,combinations_with_replacement
from collections import Counter
from math import comb
import json,base64,gzip,runpy,sys
from pathlib import Path
here=Path(__file__).resolve().parent
ops=runpy.run_path(str(here/'generate.py'))
pops=("01121220211111112111111111111112","01122111211102202111111111111112","01212102210211202111022011111112")
def members(j):
 n=list(map(int,pops[j-1]));Y=set(map(bytes,ops['all_oa'](n)));M=ops['maps'](n);reps=[];total=len(Y)
 while Y:
  w=min(Y);orb={bytes(w[u]for u in m)for m in M};assert orb<=Y;Y-=orb;reps.append(w)
 assert (total,len(M),len(reps))==[(207,12,27),(84,8,18),(11,10,3)][j-1]
 return n,reps
def verify(n,c,price):
 d=[[1-2*(s>>i&1)for i in range(5)]for s in range(32)]+[[0]*5 for t in range(4)]+[[2*(1 if k<5 else -1)*int(k%5==i)for i in range(5)]for k in range(10)]
 types=[v for v in range(32)if n[v]>c[v]]+list(range(36,46))+[34]
 N={v:n[v]-c[v]for v in types if v<32};N.update({p:1 for p in range(36,46)});N[34]=47
 assert sum(N.values())==77 and sum(c)==16
 C=[u for u in range(32)if c[u]];P=[];rhs=[]
 def row(k,b):P.append(k);rhs.append(b)
 for v in types:row(('n',v),N[v])
 for a,u in enumerate(C):
  row(('deg',u),14*c[u])
  for i in range(5):row(('eig',u,i),-4*d[u][i]*c[u])
  if c[u]==2:row(('pair',u,u),2)
  for v in C[:a]:row(('pair',u,v),2*c[u]*c[v])
 start=len(P);axes=[]
 for i,j in combinations(range(5),2):
  for s,t in product((-1,1),repeat=2):
   ky=(i,j,s,t);row(('D',)+ky,1);row(('shore',)+ky,2);axes.append(ky)
 assert len({v for v,w in price})==len(price) and all(0<=v<len(P) and type(w)==int and w!=0 and (v<start or w>0)for v,w in price)
 pp=[0]*len(P)
 for i,a in price:pp[i]=a
 gap=-sum(k*v for k,v in zip(pp,rhs));assert gap>0
 pr=dict(zip(P,pp))
 cols=0;lowest=None
 for k in range(5):
  for B in combinations_with_replacement(C,k):
   b=Counter(B)
   if any(t>c[u]for u,t in b.items()):continue
   X=[sum(d[u][i]for u in B)for i in range(5)];base=0
   for u,h in b.items():base+=pr['deg',u]*h
   for a,u in enumerate(B):
    for v in B[:a]:base+=pr['pair',u,v]
   es=[sum(pr['eig',u,i]for u in B)for i in range(5)]
   ys=[sum((s*d[u][i]+t*d[u][j])//2==1 for u in B)for i,j,s,t in axes]
   for v in types:
    if v<32 and any((v^u).bit_count()<=1 for u in b):continue
    G=[3*a+h for a,h in zip(d[v],X)]
    g0,g1=sorted(map(abs,G))[-2:]
    if g0+g1>4:continue
    val=base+pr['n',v]+sum(x*y for x,y in zip(es,d[v]))
    for (i,j,s,t),e in zip(axes,ys):
     if s*G[i]+t*G[j]==4:val+=pr['D',i,j,s,t]
     if s*d[v][i]+t*d[v][j]==2:val+=e*pr['shore',i,j,s,t]
    cols+=1;lowest=val if lowest is None else min(lowest,val)
    assert val>=0,(v,B,val)
 return cols,gap,lowest
if __name__=='__main__':
 raw=b''.join(f.read_bytes() for f in sorted(here.glob('prices-*.b64')))
 P=json.loads(gzip.decompress(base64.b64decode(raw,validate=True)))
 count=0;nc=0;gap=None
 for j in (1,2,3):
  n,rs=members(j)
  for k,c in enumerate(rs):
   N,G,V=verify(n,c,P.pop(f'{j}-{k}'));count+=1;nc+=N;gap=G if gap is None else min(gap,G)
   print(j,k,N,G,V,flush=True)
 assert count==48 and not P
 print('PASS',count,'representatives; columns',nc,'minimum strict RHS gap',gap)
