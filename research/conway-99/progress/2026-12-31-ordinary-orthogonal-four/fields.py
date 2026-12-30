from itertools import combinations,product
from collections import Counter
from pathlib import Path
from fractions import Fraction as F
from math import lcm
import sys,re,json
def inv(M):
 n=len(M);a=[[F(x)for x in r]+[F(i==j)for j in range(n)]for i,r in enumerate(M)]
 for i in range(n):
  p=a[i][i];assert p>0
  a[i]=[u/p for u in a[i]]
  for j in range(n):
   if i!=j:
    q=a[j][i];a[j]=[u-q*v for u,v in zip(a[j],a[i])]
 return [r[n:]for r in a]
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def mv(M,b):return [dot(r,b) for r in M]
D=[list(map(int,x.split()))for x in Path('deckinput_full.txt').read_text().splitlines()[3:]];assert len(D)==243
G=[sum(1<<(j+8)for j,a in enumerate([43,86,89,101,149,172,178,202])if a>>i&1)for i in range(8)]+[43,86,89,101,149,172,178,202]
I=inv([[27*(i==j)+1-9*(G[i]>>j&1)for j in range(16)]for i in range(16)])
masks=sorted([11730,14802,7850,11670,29289,14682,30810,29259,30795])
masks=[masks[i] for i in ((0,1,4,5,8),(0,2,3,6,7))[int(sys.argv[1])]];V=[[1-2*(m>>i&1)for i in range(16)]for m in masks]; VI=[mv(I,v)for v in V]
R=inv([[56*(i==j)-63*dot(V[i],VI[j])for j in range(5)]for i in range(5)])
X={};extra=[]
for m in sorted({0}|{v for d in D for v in d}):
 b=[1-9*(m>>i&1)for i in range(16)];bound=(28-dot(b,mv(I,b)))/63;off=[dot(v,b)for v in VI]
 for z in product(*[([0,1,-1] if not m else [0,1]if m&s==m else [0,-1]if not m&s else [0]) for s in masks]):
  d=[2*v-x for v,x in zip(z,off)]
  if dot(d,mv(R,d))>bound:continue
  if m not in X:X[m]=[]
  X[m].append(z)
print('all cols',sum(map(len,X.values())),flush=True)
pc=int.bit_count
def form(ix):
 D0=D[ix];hh=D0[:8];md=Counter(D0[8:]);md[0]=11
 gg=[G[i]|sum(((h>>i)&1)<<(16+j) for j,h in enumerate(hh)) for i in range(16)]+hh
 rows=[[27*(i==j)+1-9*(gg[i]>>j&1) for j in range(24)]+[w[i] if i<16 else 0 for w in V] for i in range(24)]
 rows += [list(w)+[0]*8+[F(56,63)*(i==j)for j in range(5)]for i,w in enumerate(V)]
 # incremental exact inverse including any rationally dependent Gram columns.
 sel=[];Inv=[];dep=[];c=0
 for i,line in enumerate(rows):
  v=[line[j]for j in sel];x=mv(Inv,v);p=line[i]-dot(x,v);assert p>=0
  if not p:dep.append((i,tuple(zip(sel,x))));continue
  Fp=F(1,p)
  Inv=[[a+b*x[k]*Fp for k,a in enumerate(r)]+[-b*Fp] for r,b in zip(Inv,x)]+[[-b*Fp for b in x]+[Fp]]
  sel.append(i)
 den=lcm(*(v.denominator for r in Inv for v in r));ii=[[int(z*den)for z in r]for r in Inv]
 def quad(b,z,bs):
  w=[b[j]if j<24 else 2*z[j-24] for j in sel]
  # bs is ii*b with last5=0.
  if any((b[k] if k<24 else 2*z[k-24])!=sum(t*(b[j]if j<24 else 2*z[j-24])for j,t in rr) for k,rr in dep):return False
  return True
 c0={}
 for z in product((-1,0,1),repeat=5):
  zz=[0 if j<24 else 2*z[j-24] for j in sel];P=mv(ii,zz);c0[z]=dot(zz,P),P
 out=[]
 for m in sorted(md):
  for hm in range(256):
   cm=m|(hm<<16);b=[1-9*(cm>>i&1)for i in range(24)];bb=[b[j]if j<24 else 0 for j in sel];bs=mv(ii,bb);cost=dot(bs,bb)
   if any(pc(gg[i]&cm)+(cm>>i&1)>2 for i in range(24)):continue
   hc=pc(hm)
   # Actual 11 blind/64 H1 degree rules.
   if m==0 and hc<2:continue
   for z in X.get(m,()):
    zc,zp=c0[z]
    if cost+2*dot(zp,bb)+zc>28*den or not quad(b,z,bs):continue
    out.append((m,sum((v+1)*3**j for j,v in enumerate(z)),hm))
 p=Path('field5mask-'+sys.argv[1]+'-'+str(ix)+'.dat');p.write_text(''.join(f'{m} {z} {h}\n'for m,z,h in out));print(ix,len(sel),len(out),flush=True)

if __name__=="__main__":
 for ix in map(int,sys.argv[2:]):form(ix)
