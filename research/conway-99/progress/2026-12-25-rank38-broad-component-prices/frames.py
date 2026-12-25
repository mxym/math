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

def four_rows(m,cap,d,p,h):
 # All retained m=18 rows have no cost-two outsiders.
 b=cap-sum(x*(x+1)for x in d);base=[1+d[0],3+3*d[0]];q=[p,h]
 def out(p,h):return max(T(p+h,4),comb(p,2)-p//2+T(h,4))
 V=[]
 for a in product(range(7),repeat=6):
  if sum(x*x for x in a)%7!=4:continue
  t=sum(a[:4]);nz=[i for i,x in enumerate(a[:4])if x]
  if t not in (1,) and t<3:continue
  cl=int(t>1);cost=sum(x*(1+y)for x,y in zip(a,d))
  if not q[cl] or cost+sum(x*y for x,y in zip(q,base))-base[cl]+out(p,h)>b:continue
  V.append((cl,cost,a,m if len(nz)!=1 else d[nz[0]]+1))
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


def go(mode):
 from subprocess import run
 t,S,L,mus={7:(17,7,203,38),8:(17,6,203,38),10:(17,6,203,35),16:(16,9,212,31),89:(16,2,131,32),33:(16,0,132,33)}[mode]
 # The only seven-marker case here is mode 16, where at most one seven remains across the switching groups.
 assert mus==(L-S*({16:10,89:0}.get(mode,mode))+(3 if mode==16 else 0))//4
 assert T(t,3)>mus
 four=list(cases4(t,mus));assert not any(c for d,p,c,h in four);n4=sum(four_rows(t,mus,d,p,h)for d,p,c,h in four)
 five=list(fb.cases(t,mus));n5=sum(fb.enumeration(t,mus,*r)for r in five)
 natives=fb.six(t,mus);assert max(h for n,h,c in natives)<=1;frames=set();vs=[v for v in product(range(7),repeat=6)if sum(x*x for x in v)%7==4 and sum(x>0 for x in v)>1]
 for n,h,c in natives:
  for neg in product(*(range(z//2+1)for z in n)):
   cost=sum(z*(z-1)+3*j*(z-j)for z,j in zip(n,neg))
   if cost>mus:continue
   if any(n[i]==n[i+1]and neg[i]<neg[i+1]for i in range(5)):continue
   for y in vs if h else [(0,)*6]:
    if cost+sum((z-j)*x+j*(-x%7)for z,j,x in zip(n,neg,y))>mus:continue
    rec=tuple(sorted((z-j,j,min(x,(-x)%7)if z==2*j else x)for z,j,x in zip(n,neg,y)));frames.add((h,rec))
 rows=[' '.join(map(str,(mode,t,S,L,mus,pr.L(t),len(frames))))]+[' '.join(map(str,(h,*(v for rr in rec for v in rr))))for h,rec in sorted(frames)]
 if mode==33:
  heights=[]
  for h,rec in frames:
   w=sum((pos+neg)*(pos+neg-1)+3*pos*neg+pos*x+neg*(-x%7) for pos,neg,x in rec)
   if w==33:heights.append((h,tuple(sorted(a+b for a,b,x in rec))))
   if w<=32:assert not h
  assert set(heights)=={(0,(2,2,2,3,3,4)),(1,(2,2,2,3,3,3))}
  print('PASS at most one chart outsider at weight 33 and all six axes have multiplicity >=2; at weight <=32 every type is on-axis.')
  return
 print('mode',mode,'anchor4/5 candidate boxes/nodes',len(four),n4,len(five),n5,'six-frames',len(frames),flush=True)
 run([sys.argv[3]],input='\n'.join(rows)+'\n',text=True,check=True)
if __name__=='__main__':
 for md in [7,8,10,16,89,33]:go(md)
