from itertools import product,combinations,combinations_with_replacement
from math import comb,ceil
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
from importlib.util import spec_from_file_location,module_from_spec
import sys
assert __debug__
p=Path(sys.argv[2]);assert sha256(p.read_bytes()).hexdigest()=='a96d6084f96c19b316099faa9bc84c0d745a3bbff5e3190b347e8110272db628';s=spec_from_file_location('fiber',p);fb=module_from_spec(s);s.loader.exec_module(fb);pr=fb.pr;T=pr.Tu

def cases4(m,cap):
 for ds in range(m-3):
  for d in pr.fd(ds,4):
   b=sum(x*(x-1)for x in d)
   for p in range(m-3-ds):
    for c in range(m-3-ds-p):
     h=m-4-ds-p-c;occ=[ds,p,c,h];base=p+2*ds+2*c+3*h
     w=[b,comb(p,2)-p//2,T(c,4),T(h,4),p*d[0],c*sum(d[:2]),3*h*d[0],p*c,0,0];keys=[(i,i)for i in range(4)]+list(combinations(range(4),2));v=sum(w)
     for mask in range(1,16):
      v=max(v,T(sum(y for i,y in enumerate(occ)if mask>>i&1),4)+sum(y for y,(i,j)in zip(w,keys)if not(mask>>i&1 and mask>>j&1)))
     # The predecessor's other full-outsider and no-P induced Turan rows, reserving all disjoint costs.
     n=m-4;v=max(v,T(n,4),b+T(n-ds,4)+p*d[0]+c*sum(d[:2])+3*h*d[0],T(n-p,4)+comb(p,2)-p//2+p*d[0]+p*c)
     if v+base<=cap:yield d,p,c,h

def four_rows(d,p,h):
 # All retained m=18 rows have no cost-two outsiders.
 b=44-sum(x*(x+1)for x in d);base=[1+d[0],3+3*d[0]];q=[p,h]
 def out(p,h):return max(T(p+h,4),comb(p,2)-p//2+T(h,4))
 V=[]
 for a in product(range(7),repeat=6):
  if sum(x*x for x in a)%7!=4:continue
  t=sum(a[:4]);nz=[i for i,x in enumerate(a[:4])if x]
  if t not in (1,) and t<3:continue
  cl=int(t>1);cost=sum(x*(1+y)for x,y in zip(a,d))
  if not q[cl] or cost+sum(x*y for x,y in zip(q,base))-base[cl]+out(p,h)>b:continue
  V.append((cl,cost,a,18 if len(nz)!=1 else d[nz[0]]+1))
 V.sort();N=len(V);dw=[[4*sum(x*y for x,y in zip(a[2],aa[2]))%7 for aa in V]for a in V];bad=[[not dw[i][j] and sum(not(a or z) for a,z in zip(V[i][2][:4],V[j][2][:4]))>=3 for j in range(N)]for i in range(N)];co=[v[1]for v in V];count=[0]*N;hist=[];nodes=0
 def go(st,q,bb):
  nonlocal nodes
  nodes+=1
  if sum(q)==0:return True
  ids=[i for i in range(st,N)if q[V[i][0]] and count[i]<V[i][3] and co[i]<=bb and not any(bad[i][j]for j in hist)]
  m=[min((co[i]for i in ids if V[i][0]==k),default=10**6)for k in range(2)]
  if sum(x*y for x,y in zip(m,q))+out(*q)>bb:return False
  val=0
  for k,z in enumerate(q):
   ss=sorted(co[i]+2*t for i in ids if V[i][0]==k for t in range(min(V[i][3]-count[i],z)))
   if len(ss)<z:return False
   val+=sum(ss[:z])
  if val>bb:return False
  for i in ids:
   k=V[i][0];q[k]-=1;price=co[i]
   if price+sum(x*y for x,y in zip(q,m))+out(*q)<=bb:
    count[i]+=1;hist.append(i)
    for j in range(i,N):co[j]+=dw[i][j]
    ok=go(i,q,bb-price)
    for j in range(i,N):co[j]-=dw[i][j]
    hist.pop();count[i]-=1
    if ok:return True
   q[k]+=1
  return False
 assert not go(0,q,b);return nodes

def signs(n):return product(*(range(j//2+1)for j in n))

def classify():
 c4=list(cases4(18,44));assert len(c4)==11 and all(c==0 for d,p,c,h in c4);print('four real-anchor boxes',len(c4),sum(four_rows(d,p,h)for d,p,c,h in c4),flush=True)
 c5=list(fb.cases(18,44));assert len(c5)==37;print('five real-anchor boxes',len(c5),sum(fb.enumeration(18,44,*r)for r in c5),flush=True)
 assert T(18,3)>44;all18=fb.six(18,44);assert len(all18)==11 and max(h for n,h,b in all18)==1
 assert pr.L(20)+7*4==58;all20=[(n,h,b)for n,h,b in fb.six(20,58)if h<=3];assert set(h for n,h,b in all20)=={0,1}
 survivors=[];s1=[]
 for n,h,b in all20:
  for sign in signs(n):
   if b+3*sum(t*(a-t)for t,a in zip(sign,n))>58:continue
   if sum(sign)<2-h:continue
   if h==0:survivors.append((n,sign))
   else:s1.append((n,sign,b))
 assert survivors==[((2,2,4,4,4,4),(1,1,0,0,0,0))];assert s1==[((2,3,3,3,4,4),(1,0,0,0,0,0),55)]
 n,sg,old=s1[0];b=sum(t*(t-1)for t in n)+3
 vals=[]
 for a in product(range(7),repeat=6):
  if sum(x*x for x in a)%7!=4 or sum(x!=0 for x in a)<2:continue
  # Orient the majority on each line; all 7^6 digit choices are covered.
  vals.append(b+sum((u-t)*x+t*((-x)%7) for u,t,x in zip(n,sg,a)))
 assert min(vals)>58;print('one outsider: exact W >=',min(vals),'ceiling 58')
 assert sum(u*(u-1)for u in (1,1,4,4,4,4))==48>pr.L(18)
 for m in range(70):
  N=max(0,m-18+int(m>=20),ceil(F(7*m-137,6)),ceil(F(m*(m-1),64))if m>=32 else 0);assert 12*N>=13*m-235
 assert 12*70*69>64*(13*70-235)and 12*140>=64*13
 print('PASS N_m>=m-17 for m>=20, 12N_m>=13m-235 all sizes. Total N bounds',*[ceil(F(13*b-235*4158,12))for b in (89493,96443,97054)])
if __name__=='__main__':classify()
