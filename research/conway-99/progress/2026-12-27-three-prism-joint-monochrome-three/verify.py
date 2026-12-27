#!/usr/bin/env python3
"""Exact complete incidence-column check, not a solver. Run beside prices.json."""
import itertools as it,json
from pathlib import Path
from functools import lru_cache
SIG=(0,3,5,6,7,4,2,1)
POP=(6,3,3,6)+(1,2,1,2)*4+(9,)*4
@lru_cache(None)
def comps(n,l):
 if l==1:return ((n,),)
 return tuple((i,)+q for i in range(n+1)for q in comps(n-i,l-1))
@lru_cache(None)
def Hrows(i):
 return tuple(q for q in comps(8,8)if all(sum(x for j,x in enumerate(q)if ((SIG[i]^SIG[j])>>c)&1==0)==3 for c in range(3)))
def field(a,i,k,g):
 if i>=4:return 0
 if int(i>=a)==g:return 1 if k<2 else -1
 return -1 if k in (0,3)else 1
def fano(s,p,m):
 if s>0:return (p,m)==(0,4)
 if s<0:return (p,m)==(4,0)
 return p==m and p in (0,1)
def make(a):
 gr=[int(j>=a)for j in range(4)]
 coords=[(i,k)for i in range(4) for k in range(4)]+[(i,4)for i in range(4,8)]
 X,Y=([field(a,i,k,g)for i,k in coords]for g in (0,1))
 F=[(x-y)//2 for x,y in zip(X,Y)]
 # unselected wing station of footprint type w = membership(IX)+2 membership(IY)
 for w in range(4):
  T=[int(bool(w&(1<<g)))for g in gr]
  fw=(0,-1,1,0)[w]
  for ds in comps(3,4):
   if fw and ds[w]:continue
   wd=[sum(ds[j]for j in range(4)if j&(1<<g))for g in (0,1)]
   for U in it.product(range(4),repeat=4):
    small=[t+u for t,u in zip(T,U)];s=sum(small)
    if s not in (1,3,5,7,9):continue
    h=(5-s)//2;big=tuple(t+h for t in small)
    if min(big)<0:continue
    opt=[[(b,t-b,e,u-e)for b in range(t+1)for e in range(min(1,u)+1)if u-e<=2]for t,u in zip(T,U)]
    for parts in it.product(*opt):
     v=sum(parts,())+big
     p=ds[2]+sum(x for x,f in zip(v,F)if f==1);m=ds[1]+sum(x for x,f in zip(v,F)if f==-1)
     if not fano(fw,p,m):continue
     if any(h!=6-4*int(bool(w&(1<<g)))-wd[g]-sum(x for x,y in zip(v,signs)if y==-1)for g,signs in enumerate((X,Y))):continue
     yield w,ds+v
 # remote station. Index own is local to 20 remote types
 for own,(i,k) in enumerate(coords):
  for q in Hrows(i):
   if i<4 and k<2 and q!=tuple(2 if j==i else 1 if j<4 else 3 if j==i+4 else 0 for j in range(8)):continue
   opts=[]
   for j in range(4):
    if i==j: mt=2 if k<2 else 0
    elif i>=4:mt=int(i==4+j)
    else:mt=int(field(a,i,k,gr[j])<0)
    tmp=[]
    for p in range(min(1,mt)+1):
     if i==j and k<2 and p!=int(k==1):continue
     if i!=j and k==0 and i<4 and p!=int(gr[i]!=gr[j]):continue
     for e in range(max(0,min(1,q[j]-mt)+1)):
      v=(p,mt-p,e,q[j]-mt-e)
      if any(nb<0 or nb>POP[4+4*j+l]-int(i==j and k==l)for l,nb in enumerate(v)):continue
      if i==j and k<2 and (v[2] or v[3]):continue
      tmp.append(v)
    opts.append(tmp)
   for parts in it.product(*opts):
    v=sum(parts,())+q[4:]; pp=sum(x for x,f in zip(v,F)if f==1);mm=sum(x for x,f in zip(v,F)if f==-1)
    kval=[4*sg[own]+sum(x*y for x,y in zip(v,sg))+3 for sg in (X,Y)]
    if any(c not in (0,2,4,6)for c in kval):continue
    ix,iy=(c//2 for c in kval)
    if i<4 and k<2 and (ix,iy)[gr[i]]!=3:continue
    for e in range(max(0,ix+iy-3),min(ix,iy)+1):
     d=(3-ix-iy+e,ix-e,iy-e,e)
     if fano(F[own],pp+d[2],mm+d[1]):yield 4+own,d+v
def outside(a,mask):
 # Explicit incidences of the omitted 3 root and 18 prism stations into all 24 groups
 O=[[0]*24 for _ in range(21)]
 for p in range(3):O[p][:4]=[2,1,1,2]
 bit=0
 for axis in range(3):
  for sign in (0,1):
   i,j=[z for z in range(4)if (SIG[z]>>axis)&1==sign]
   cross=(i<a)!=(j<a)
   if cross:pv=(0,0);ex=(1,1);s=(1,3,2)
   else:
    h=(mask>>bit)&1;bit+=1;pv=(0,1);ex=(h,1-h);s=(2,2,2)
   for letter in range(3):
    r=O[3+6*axis+3*sign+letter]
    for o,z in enumerate((i,j)):
     b=int(pv[o]==letter);c=int(ex[o]==letter)
     r[4+4*z:8+4*z]=[b,1-b,c,((0,1,1)[letter] if cross else 1-c)]
    for z in range(4):
     if (SIG[4+z]>>axis)&1==sign:r[20+z]=5-s[letter]
 return O,bit
def check(a,price):
 count=[0]*24;mins=10**30
 for own,q in make(a):
  assert len(q)==24
  # row m(i,j) uses the oriented cross term 1_own=i * q_j
  val=0
  for row in price:
   tag,i=row[:2];coef=row[-1]
   if tag=='n':z=int(own==i)
   else:
    j=row[2]
    if tag=='e':z=(own==i)*q[j]-(own==j)*q[i]
    else:
     assert tag=='m' and i<=j
     z=q[i]*q[j]+(own==i)*q[j]
   val+=z*coef
  mins=min(mins,val);count[own]+=1
 assert mins>=0 and all(count)
 rhs=[]
 exp=3 if a==1 else 2
 for mask in range(1<<exp):
  O,c=outside(a,mask);assert c==exp
  val=0
  for row in price:
   tag,i=row[:2];coef=row[-1]
   if tag=='n':z=POP[i]
   elif tag=='e':z=0
   else:
    j=row[2];z=2*POP[i]*POP[j]+12*POP[i]*(i==j)-sum(o[i]*o[j]for o in O)
   val+=coef*z
  assert val<0;rhs.append(val)
 print('group',a,4-a,'all columns',sum(count),'by type',count,'min',mins,'labeled targets',rhs)
 assert sum(count)==(2121 if a==1 else 2108) and rhs==([-9835]*8 if a==1 else [-9778]*4)
if __name__=='__main__':
 prices=json.loads(Path(__file__).with_name('prices.json').read_text())
 for a in (1,2):check(a,prices[str(a)])
 print('PASS: four joint-monochrome triangles cannot occur. Arbitrary rank.')
