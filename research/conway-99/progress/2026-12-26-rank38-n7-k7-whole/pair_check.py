from itertools import product
from functools import lru_cache
from math import comb
from fractions import Fraction as F
import base64,zlib,json
from pathlib import Path
ty=list(product(range(3),repeat=2))
sym=[(i,j) for i in range(9) for j in range(i)]
two=[(i,j) for i in range(9) for j in range(i+1)]
wings=[[(0,6,8)],[(2,0,12),(3,1,10)],[(h,h+2,12-2*h)for h in (0,1,2)]]
@lru_cache(None)
def zh(r,c):
 a,b,c0=r;d,e,f=c
 out=[]
 for x in range(min(a,d)+1):
  for y in range(min(a-x,e)+1):
   z=a-x-y
   if z>f:continue
   for u in range(min(b,d-x)+1):
    for v in range(min(b-u,e-y)+1):
     ww=b-u-v
     if ww<=f-z:out.append((x,y,z,u,v,ww,d-u-x,e-y-v,f-z-ww))
 return out
def cfg(t):
 out=[]
 for a,b,c,d in product(range(7),range(7),range(7),range(18)):
  if b>c or a+b>6 or a+c>6 or c+d>17 or b+d>17 or a+d-b-c!=t:continue
  if (t==9 and b+c)or(t==2 and a>2):continue
  q=[a,b,6-a-b,c,d,17-c-d,6-a-c,17-b-d,53+a+b+c+d]
  assert sum(q)==99
  out.append((a+b+c+d,q))
 return sorted(out,reverse=True)



def verify(records):
 den=1000000; used=set();counts=[]
 for t in (-5,2,9):
  cap={-5:100,2:129,9:131}[t];passed=holes=0
  for _,q in cfg(t):
   data=[]
   for l,c in enumerate(q):
    if not c:continue
    a,b=ty[l]; masks=[j for j,(r,s) in enumerate(ty) if ((r==2)!=(a==2)) and ((s==2)!=(b==2))]
    opts=[v for rr in wings[a]for cc in wings[b]for v in zh(rr,cc)
          if all(x<=q[j]-(j==l)for j,x in enumerate(v))]
    if not opts:break
    data.append((l,masks,opts))
   else:
    key=','.join(map(str,[t,q[0],q[1],q[3],q[4]]))
    w=records[key];assert key not in used and len(w)==90 and all(type(x)is int for x in w);used.add(key)
    # Bound the constant column rounding loss by 99 times the maximum over every allowed column.
    gap=0
    for l,masks,opts in data:
     edge=[0]*9
     for ix,(i,j)in enumerate(sym):
      if l==i:edge[j]+=w[9+ix]
      if l==j:edge[i]-=w[9+ix]
     for ix,(i,j)in enumerate(two):
      if l==i:edge[j]+=w[45+ix]
     for v in opts:
      price=w[l]+sum(x*h for x,h in zip(v,edge))+sum(w[45+ix]*v[i]*v[j]for ix,(i,j)in enumerate(two))
      gap=max(gap,den*sum(v[j]for j in masks)-price)
    rhs=q+[0]*36+[2*q[i]*q[j]+12*(i==j)*q[i]for i,j in two]
    ub=sum(x*y for x,y in zip(w,rhs))+99*gap
    assert ub < 2*(cap+1)*den
    passed+=1;continue
   holes+=1
  counts.append((passed,holes));print('PASS product',t,'certified',passed,'empty',holes,'intersection at most',cap)
 assert counts==[(19,11),(53,8),(7,0)]and used==set(records)
 U=-(-(8*7*248-2*comb(7,2)*131)//20);assert U==420
 gml=F(-104988707,4872);d=404
 err=448*d+F(60*d*d,43)+32*(1386-U-gml)-F((16*d)**2,37)
 assert err<0;print('PASS seven cuts union',U,'D=404 variance upper',err)
if __name__=='__main__':verify(json.loads(zlib.decompress(base64.b64decode((Path(__file__).resolve().parent/'pair-duals.b64').read_text()))))
