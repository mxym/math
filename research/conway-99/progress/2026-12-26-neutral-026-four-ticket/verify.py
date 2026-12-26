"""Independent integer edge-flow obstructions. This verifier imports no numerical package."""
from itertools import combinations_with_replacement, combinations
from collections import Counter
from pathlib import Path
import json
def beta(v,n):
 if n<=0:return 0 if v==0 else 10**8
 t,j=divmod(v,n);return n*t*(t-1)//2+j*t
def finite():
 for r in range(1,24):
  for s in range(r,24):
   for a in range((s-r)//2+1):
    for b in range((s+11)//2+1):
     for t in range(r+1): # no more than r graph edges by max root degree 2
      if beta(4*r-2*t,s-2*a-r)+beta(2*t,r)+beta(10*r,s+11-2*b)>r*(r-1)-t:continue
      assert r<=6
      if r==6:assert(s,a,b,t)==(23,0,0,3)
      if r==5 and not t:assert(s,a,b)in((22,0,0),(23,0,0),(23,0,1),(23,1,0))
def hist(n,v):
 def rec(k,left,rest,slack,w):
  if k==1:
   if 0<=rest<=left:yield (left-rest,rest,*reversed(w))
   return
  for z in range(1+min(left,rest//k,slack//(k*(k-1)//2))):
   yield from rec(k-1,left-z,rest-k*z,slack-z*k*(k-1)//2,w+[z])
 yield from rec(5,n,v,20,[])
def coarse(m,A,B,hp,hn,r,d):
 n=[(v,h,z)for v,hh in ((1,hp),(-1,hn))for h,z in enumerate(hh)if z]
 n+= [(v,0,z)for v,z in ((-2,B),(2,A),(0,99-2*m-11+A+B))if z]
 n.sort()
 be=[];co=[]
 for i,(v,h,z) in enumerate(n):
  for deg,b in [(lambda x:1,14-h),(lambda x:x[0],-4*v-2-h),(lambda x:x[1],2*r-(1+d)*h)]:
   co.append({tuple(sorted([i,j])):deg(x)for j,x in enumerate(n)});be.append(z*b)
 return be,co
def labelled(m,A,B,hp,hn,kind):
 # The only final histograms have two positive pair-cells, no higher cells.
 assert hp[2]==2 and sum(hp[3:])+sum(hn[3:])==0 and hn[2]==18
 pairs=list(combinations(range(5),2))
 pos=[(0,1),(0,1) if kind==0 else (0,2) if kind==1 else (2,3)]
 cc=Counter()
 for p in pairs:
  if pos.count(p):cc[p,1]=pos.count(p)
  if 2-pos.count(p):cc[p,-1]=2-pos.count(p)
 for a in range(5):
  for v,c in [(1,4),(-1,10)]:
   z=c-sum(n for(q,w),n in cc.items()if len(q)==2 and w==v and a in q)
   if z:cc[(a,),v]=z
 if hp[0]:cc[(),1]=hp[0]
 if hn[0]:cc[(),-1]=hn[0]
 if A:cc[(),2]=A
 if B:cc[(),-2]=B
 cc[(),0]=99-2*m-11+A+B
 tab=sorted(cc,key=str);rhs=[];mat=[]
 for i,(q,v) in enumerate(tab):
  z=cc[q,v]
  for fun,b in [(lambda x:1,14-len(q)),(lambda x:x[1],-4*v-2-len(q))]+[(lambda x,p=p:int(p in x[0]),2-int(p in q))for p in range(5)]:
   row={}
   for j,(t,w) in enumerate(tab):
    meet=set(q)&set(t)
    if (i==j and z==1)or len(meet)>=2 or(meet and v>0 and w>0):continue
    row[tuple(sorted([i,j]))]=fun((t,w))
   mat.append(row);rhs.append(b*z)
 return rhs,mat
def systems():
 for m,A,B in [(22,0,0),(23,0,0),(23,0,1),(23,1,0)]:
  for hp in hist(m-2*A-5,20):
   for hn in hist(m+11-2*B,50):
    if sum(t*(t-1)//2*(x+y)for t,(x,y)in enumerate(zip(hp,hn)))!=20:continue
    key=f'{m},{A},{B},{hp},{hn}'
    if hp[2]==2 and hn[2]==18:
     for k in range(3):yield key+':'+str(k),labelled(m,A,B,hp,hn,k)
    else:yield key,coarse(m,A,B,hp,hn,5,0)
 yield 'six',coarse(23,0,0,(0,16,1),(0,8,26),6,1)
def check():
 finite();cert=json.loads(Path(__file__).with_name('cert.json').read_text());keys=set()
 for key,(rhs,mat) in systems():
  w=cert[key];keys.add(key);v=Counter()
  assert len(w)==len(rhs) and all(type(z)==int for z in w)
  for i,row in enumerate(mat):
   for j,a in row.items():v[j]+=a*w[i]
  pr=sum(x*y for x,y in zip(w,rhs));assert pr<0 and min(v.values())>=0,(key,pr,min(v.values()))
  print('PASS',key,'matrix',len(rhs),len(v),'signed price',pr)
 assert len(keys)==len(cert)and keys==cert.keys()
if __name__=='__main__':check()
