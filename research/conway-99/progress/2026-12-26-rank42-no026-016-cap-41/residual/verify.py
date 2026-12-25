from math import isqrt,gcd
from itertools import product
from collections import defaultdict
import sys
def divisors(n):
 ds=[1];v=n;k=2
 while k*k<=v:
  if not v%k:
   ds+= [h*k for h in ds]
   while not v%k:v//=k
  k+=1
 if v>1:ds +=[h*v for h in ds]
 return sorted(ds)
def dom(m,n):
 a,b=m+7,n+7;C=126*a*b;out={}
 for s,t in product(range(-m,m+1),range(-n,n+1)):
  for h in range(abs(s)+abs(t),m+n+1,2):
   v=56*a*b-9*a*b*h+9*b*s*s+9*a*t*t
   if v<0:break
   if v>C:continue
   dd=tuple(k for k in range(abs(s),min(h-abs(t),m)+1,2)if h-k<=n)
   if dd:out[s,t,v]=dd,h
 return out,C
def clique(V,A):
 def bk(r,p,x):
  if not p:
   if not x:yield r
   return
  u=p|x;jmax=-1;dv=-1
  while u:
   bit=u&-u;u-=bit;j=bit.bit_length()-1
   if (A[j]&p).bit_count()>dv:jmax=j;dv=(A[j]&p).bit_count()
  z=p&~A[jmax]
  while z:
   bit=z&-z;z-=bit;j=bit.bit_length()-1
   yield from bk(r+[j],p&A[j],x&A[j]);p-=bit;x|=bit
 return bk([],2**len(V)-1,0)
def groups(m):
 n=42-m;a,b=m+7,n+7;d,C=dom(m,n);qs=divisors(C);low=min((0 if v==0 else 1)for x,y,v in d)
 for (S,T,u),(own,_)in d.items():
  if not u or S<0 or T<0 or (low and u*99>2*C):continue
  # If a zero diagonal is possible also permit every positive anchor.
  mp=defaultdict(lambda:defaultdict(list))
  for (s,t,v),(h1,h)in d.items():
   anchor=2*a*b+9*b*S*s+9*a*T*t;lo=isqrt(u*v);start=anchor+((-lo-anchor+9*a*b-1)//(9*a*b))*9*a*b
   for c in range(start,lo+1,9*a*b):
    dg=u*v-c*c
    for q in qs:
     if dg%q:continue
     w=isqrt(dg//q)
     if dg!=q*w*w:continue
     for z in sorted({w,-w}):mp[q][s,t,c,z].extend((1,s*s,t*t,j,h-j,c*c,z*z,s,t,c,z,s*t,s*c,s*z,t*c,t*z,c*z) for j in h1)
  for q in sorted(mp):
   arm=mp[q];V=sorted(arm);z0=(S,T,u,0);assert z0 in arm
   if C*u%q or not any(r[3]for r in V):continue
   vals=(99,m*(14+2*m),n*(14+2*n),16*m,16*n,C*u,C*u//q,0,0,0,0,0,0,0,0,0,0)
   A=[]
   for i,(s,t,c,z)in enumerate(V):
    A.append(sum(1<<j for j,(ss,tt,cc,zz)in enumerate(V)if j!=i and (c*cc+q*z*zz-u*(2*a*b+9*b*s*ss+9*a*t*tt))%(9*a*b*u)==0))
   for idx in clique(V,A):
    if V.index(z0)not in idx:continue
    G=[r for i in idx for r in arm[V[i]]]
    if any(min(z)*99>y or max(z)*99<y for z,y in zip(zip(*G),vals)):yield None,vals,(q,S,T,u);continue
    yield G,vals,(q,S,T,u)

def dot(a,b):return sum(i*j for i,j in zip(a,b))
def good(w,G,T):return dot(w,T)<0 and all(dot(w,r)>=0 for r in G)
def main():
 from pathlib import Path
 import gzip,json,base64
 root=Path(__file__).parent
 gen='--discover' in sys.argv
 if gen:
  import numpy as np
  from scipy.optimize import linprog
 else:
  frozen=json.loads(gzip.decompress(base64.b64decode((root/'prices.b64').read_bytes())))
 bank=[];ledger=[];total=0;idx=0
 for m in range(22):
  recent=[];direct=jp=0
  for G,T,tag in groups(m):
   total+=1
   if G is None:direct+=1;continue
   jp+=1
   if gen:
    att=next((ii for ii in reversed(recent[-60:])if good(bank[ii],G,T)),None)
    if att is None:
     arr=np.array(G+[tuple(-w for w in T)],dtype=float);scale=np.maximum(1,abs(arr).max(0))
     sol=linprog(np.zeros(len(T)),A_ub=-arr/scale,b_ub=[0]*len(G)+[-1],bounds=(None,None),method='highs')
     assert sol.success,(m,tag)
     for dig in (3,6,9,12,15,18,21,24,30):
      w=[round(x*10**dig)for x in (sol.x/scale)];w[0]-=min(dot(w,r)for r in G)
      if dot(w,T)<0:break
     assert good(w,G,T),(m,tag)
     div=0
     for q in w:div=gcd(div,q)
     w=[x//div for x in w]
     if w not in bank:bank.append(w)
     att=bank.index(w)
    ledger.append(att);recent.append(att)
   else:
    att=frozen['ledger'][idx];w=frozen['bank'][att];assert len(w)==len(T)and all(type(x)is int for x in w)and good(w,G,T)
   idx+=1
  print(m,direct,jp,flush=True)
 if gen: (root/'prices.b64').write_bytes(base64.b64encode(gzip.compress(json.dumps(dict(bank=bank,ledger=ledger),separators=(',',':')).encode(),mtime=0)))
 else:assert idx==len(frozen['ledger'])and set(frozen['ledger'])==set(range(len(frozen['bank'])))
 print('PASS',total,idx,len(bank)if gen else len(frozen['bank']),'signed anchored clique and integer tariff counts; rank 42 D<=82.')
if __name__=='__main__':main()
