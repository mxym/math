from itertools import *
from functools import cache
from math import comb
@cache
def stars(sizes,sg,rows,e20,tt,imask):
 # classes K=0,+1,+2,+3, negative subset1..7 from 4..10, 00 at11. signs vector 3 entries
 i=imask;n=sizes; yi=sg[i];out=[]
 for k in range(4):
  if k and i not in (10,11):continue
  for a in product(range(5),repeat=3):
   if any(k+a[j]>(1 if yi[j]==1 else 4 if yi[j]==-1 else 3) for j in range(3)):continue
   z=tuple(k+a[j]+4*yi[j]+2 for j in range(3))
   if min(z)<0:continue
   for g in range(min(*z,n[10]-(i==10))+1):
    u,v,w=(h-g for h in z)
    for ab in range(min(n[6]-(i==6),u,v)+1):
     for ac in range(min(n[8]-(i==8),u-ab,w)+1):
      for bc in range(min(n[9]-(i==9),v-ab,w-ac)+1):
       dd=[k,*a,u-ab-ac,v-ab-bc,ab,w-ac-bc,ac,bc,g]
       if sum(dd)>14:continue
       d=dd+[14-sum(dd)]
       if any(x>n[j]-int(i==j) for j,x in enumerate(d)):continue
       if i==0 and not (d[10]==6 and d[11]==8):continue
       ok=True
       for j,(v0,v1,v2) in enumerate(rows):
        fe=v0[i];h=sum(d[l] for l in v1);o=sum(d[l] for l in v2);cap=e20[j]
        if fe==0 and h>(2 if tt[j]==8 else 3 if tt[j]==9 else 4):ok=False;break
        if fe and (h if fe>0 else o)>cap:ok=False;break
       if ok:out.append(tuple(d))
 return tuple(out)
def data3(c,tt,r,ee):
 # vals in order (01,02,12)
 def b(x):return tuple((x>>v)&1 for v in range(3))
 f4=18-c
 ov=tuple(22-c-y for y in tt)
 mask=[0]*8;mask[7]=r;mask[3]=ov[0]-r;mask[5]=ov[1]-r;mask[6]=ov[2]-r
 for j in range(3):mask[1<<j]=f4-sum(mask[k] for k in (3,5,6,7) if k>>j&1)
 if min(mask)<0:return
 mask[7]+=c
 n=(3,4,4,4,*mask[1:],99-15-sum(mask))
 sg=((1,1,1),b(1),b(2),b(4),*(tuple(-v for v in b(k)) for k in range(1,8)),(0,0,0))
 pp=( (0,1),(0,2),(1,2) )
 ff=[tuple(y[i]-y[j] for y in sg) for i,j in pp]
 rows=tuple((f,tuple(i for i in range(12) if f[i]==1),tuple(i for i in range(12) if f[i]==-1)) for f in ff)
 jj=[j for j,h in enumerate(n) if h]; ij=list(combinations(jj,2));li=[];cols=[]
 for i in jj:
  for d in stars(n,sg,rows,ee,tt,i):
   z=[int(x==i) for x in jj]+[int(x==i)*d[y]-int(y==i)*d[x] for x,y in ij]
   z += [d[x]*(d[x]-1)+int(i==x)*d[x] for x in jj]+[d[x]*d[y]+int(i==x)*d[y] for x,y in ij]
   for f,v1,v2 in rows:z+= [(f[i]==1)*sum(d[l] for l in v1),(f[i]==-1)*sum(d[l] for l in v2)]
   li.append((i,d));cols.append(z)
 rhs=[n[j] for j in jj]+[0]*len(ij)+[4*comb(n[j],2) for j in jj]+[2*n[x]*n[y] for x,y in ij]+[2*v for v in ee for u in (0,1)]
 return li,cols,rhs

def data4():
 # groups K 0; Ai 1..4; Xi (private single negative) 5..8; B12, B34 9,10; N 11; OO 12.
 n=(3,4,4,4,4,4,4,4,4,1,1,13,49);assert sum(n)==99
 sg=((1,)*4,*(tuple(int(i==j) for j in range(4)) for i in range(4)),*(tuple(-int(i==j) for j in range(4)) for i in range(4)),(-1,-1,0,0),(0,0,-1,-1),(-1,)*4,(0,)*4)
 ij=list(combinations(range(13),2));dd=list(combinations(range(4),2))
 ff=[tuple(y[i]-y[j] for y in sg) for i,j in dd]
 rows=[(f,tuple(i for i in range(13) if f[i]==1),tuple(i for i in range(13) if f[i]==-1),2 if (h,k) in [(0,1),(2,3)] else 3) for f,(h,k) in zip(ff,dd)]
 L=[];C=[]
 for i,yi in enumerate(sg):
  for k in range(4):
   if k and i not in (11,12):continue
   for a in product(range(5),repeat=4):
    if any(k+a[j]>(1 if yi[j]==1 else 4 if yi[j]==-1 else 3) for j in range(4)):continue
    z=tuple(k+a[j]+4*yi[j]+2 for j in range(4))
    if min(z)<0:continue
    for v in range(min(z)+1):
     for ab,cd in product(range(2),repeat=2):
      x=[z[j]-v-(ab if j<2 else cd) for j in range(4)]
      if min(x)<0:continue
      d=[k,*a,*x,ab,cd,v];d.append(14-sum(d))
      if min(d)<0 or any(q>n[j]-int(i==j) for j,q in enumerate(d)):continue
      if i==0 and not (d[11]==6 and d[12]==8):continue
      if any( (sum(d[j] for j in (v1 if f[i]==1 else v2)) if f[i] else (sum(d[j] for j in v1)>cap)) for f,v1,v2,cap in rows):continue
      # stronger <=11 same-mother 4+4 half if link present? New signed classes force.
      col=[int(i==j) for j in range(13)]+[int(i==j)*d[l]-int(i==l)*d[j] for j,l in ij]
      col += [d[j]*(d[j]-1)+int(i==j)*d[j] for j in range(13)]+[d[j]*d[l]+int(i==j)*d[l] for j,l in ij]
      L.append((i,tuple(d)));C.append(col)
 b= [*n]+[0]*len(ij)+[4*comb(x,2) for x in n]+[2*n[j]*n[l] for j,l in ij]
 return L,C,b

import json
from pathlib import Path
P=Path(__file__).parent
banks=json.loads((P/'work_key3prices.json').read_text())
prices={(tuple(t),r,tuple(e)):(n,y)for t,r,e,n,y in banks}
assert len(prices)==len(banks)==21
def check(cols,b,y):
 assert len(y)==len(b) and all(type(z)==int for z in y)
 assert all(len(c)==len(b) for c in cols)
 mm=min(sum(v*z for v,z in zip(c,y))for c in cols)
 goal=sum(a*z for a,z in zip(b,y));assert mm>=0>goal
 return goal
expected=set();total=0;worst=None
for tt in combinations_with_replacement((8,9,10),3):
 if tt.count(8)>1 or tt==(9,9,9):continue
 for r in range(min(10-t for t in tt)+1):
  for ee in product(*[(0,1) if t==10 else (0,) for t in tt]):
   v=data3(12,tt,r,ee)
   if v is None:continue
   l,cols,b=v
   if (tt,r)==((8,9,9),1):
    assert len(cols)==254;continue
   key=(tt,r,ee);expected.add(key);n,y=prices[key];assert len(cols)==n
   g=check(cols,b,y);total+=n;worst=max(worst or g,g)
assert expected==set(prices) and total==9277 and worst==-9995803
q0=data3(12,(8,9,9),1,(0,0,0));q1=data3(13,(8,9,9),0,(0,0,0))
assert q0==q1
l,C,b=data4();y=json.loads((P/'work_key4price.json').read_text());assert len(C)==622 and len(b)==182
assert check(C,b,y)==-9999441
print('PASS: triple 21 integer prices / 9277 possible columns / worst goal -9995803; surviving assignments 254 identical over either marked-negative union.')
print('PASS: quartet 622 physical columns by 182 rows, exact price -9999441; triple-key multiplicity <=3 and <=2 without 016 or without 018.')
