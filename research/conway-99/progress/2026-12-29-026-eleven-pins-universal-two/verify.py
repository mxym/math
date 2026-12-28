"""Exact, standard-library-only check of all possible three-source population cases."""
from pathlib import Path
from itertools import product,combinations
from collections import Counter
from math import comb
import json
def nsign(s,w):
 # First seven fixed intersections (singles below determined by inclusion/exclusion).
 n=[0]*12;n[0]=11;n[1:4]=[2]*3
 N=lambda m:4+m
 n[N(7)]=w
 for (i,j),r in zip(combinations(range(3),2),s):n[N(1<<i|1<<j)]=15-r-w
 for k in range(3):
  n[N(1<<k)]=13-sum(n[N(m)]for m in range(1,8) if m>>k&1 and m!=(1<<k))
 n[4]=99-sum(n)
 y=[(1,1,1), (1,0,0), (0,1,0), (0,0,1)]+[tuple(-((m>>k)&1)for k in range(3))for m in range(8)]
 return n,y
def stars(n,y,s):
 delta=29-sum(s)
 for i,sign in enumerate(y):
  if not n[i]:continue
  cap=[n[j]-(j==i)for j in range(12)]
  for t in range(cap[0]+1):
   if i==0 and t:continue
   hh=t-1+sum(sign)
   if i and hh*(hh-1)//2>delta:continue
   for p in product(*(range(cap[j]+1)for j in range(1,4))):
    if t+sum(p)>14:continue
    need=[t+p[k]+4*sign[k]for k in range(3)]
    if min(need)<0 or any(sign[k] and (t+p[k]if sign[k]>0 else need[k])>2 for k in range(3)):continue
    b=[t,*p]+[0]*8
    # Generic bounded population recursion on nonempty negative membership patterns.
    # Once overlap sizes are chosen the three singleton sizes are forced by balance.
    def rec(j,need,rem):
     if j==4:
      for k in range(3):b[4+(1<<k)]=need[k]
      b[4]=rem-sum(need)
      if not 0<=b[4]<=cap[4] or any(not 0<=need[k]<=cap[4+(1<<k)]for k in range(3)):return
      for (k,l),r in zip(combinations(range(3),2),s):
       z=sign[k]-sign[l]
       if r==9 and z and any(b[j] and y[j][k]-y[j][l]==z for j in range(12)):return
      yield i,tuple(b);return
     m=(3,5,6,7)[j];ii=4+m
     hit=[k for k in range(3)if m>>k&1]
     for v in range(min(cap[ii],rem,*(need[k]for k in hit))+1):
      b[ii]=v;nn=list(need)
      for k in hit:nn[k]-=v
      yield from rec(j+1,nn,rem-v)
    yield from rec(0,need,14-t-sum(p))
def verify():
 z=json.loads(Path(__file__).with_name('prices.json').read_text());keys=set();tot=0;gaps=[]
 for s in ((9,9,10),(9,9,11),(9,10,10)):
  for w in range(14):
   n,y=nsign(s,w)
   if min(n)<0:continue
   key=''.join(map(str,s))+'-'+str(w);keys.add(key);assert key in z
   e=[0]*12;sym=[[0]*12 for _ in n];mu=[[0]*12 for _ in n]
   for k,*uv in z[key]:
    w0=uv.pop();i=uv[0]
    if k=='n':assert len(uv)==1;e[i]=w0
    elif k in ('s','mu'):
     j=uv[1];assert (0<=j<i<12 if k=='s' else 0<=j<=i<12);(sym if k=='s'else mu)[i][j]=w0
    else:raise ValueError(k)
   rhs=sum(v*g for v,g in zip(n,e))
   for i in range(12):
    for j in range(i+1):rhs+=mu[i][j]*2*n[i]*(n[j]-(i==j))
   # Same rows evaluated different way from program that discovered the prices.
   lin=[[e[i]]+[0]*12 for i in range(12)]
   for i in range(12):
    for j in range(i):
     lin[j][1+i]+=sym[i][j];lin[i][1+j]-=sym[i][j]
     lin[i][1+j]+=mu[i][j]
    lin[i][1+i]+=mu[i][i]
   cnt=0;m=10**50;qs=[(i,j,mu[i][j])for i in range(12)for j in range(i+1)if mu[i][j]]
   for i,b in stars(n,y,s):
    cost=lin[i][0]+sum(v*x for v,x in zip(lin[i][1:],b))
    cost+=sum(val*b[k]*(b[l]-(k==l))for k,l,val in qs)
    assert cost>=0,(key,i,b,cost)
    cnt+=1;m=min(m,cost)
   assert cnt and rhs<0
   print(key,'stars',cnt,'min',m,'cost',rhs,flush=True);tot+=cnt;gaps.append(-rhs)
 assert keys==set(z) and len(keys)==17
 print('PASS',len(keys),'cases,',tot,'integer star columns; minimum contradiction gap',min(gaps),flush=True)
if __name__=='__main__':verify()
