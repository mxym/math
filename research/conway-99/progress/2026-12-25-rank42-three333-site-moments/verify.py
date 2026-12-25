from itertools import product,combinations_with_replacement,permutations
from functools import cache
from collections import Counter
from pathlib import Path
import json
D=Path(__file__).parent;V=[(a,b)for a,b in product(range(7),repeat=2)if (a*a+b*b)%7==1];S=(3,4,5,6,9,10,11,12,13,16,17,18,19,20)
allowed={(i,j):[k for k in S if (k-11-sum(a*b for a,b in zip(i,j)))%7==0]for i in V for j in V}
pat=list(product((0,1),repeat=3));wt=[(a,b,c)for a,b,c in product(range(-3,4),repeat=3)if(a,b,c)>(0,0,0)]
forbidden={(0,14),(0,16),(0,18),(0,20),(0,24),(1,21),(1,25),(1,27),(2,22),(2,24),(2,26),(3,35),(3,37),(4,44)}
def fold(a,t):
 e=(a+4)//9;return a-9*e,t-22*a*e+99*e*e,e
def basic(a,t):return t>=11*abs(a)and (abs(a),t)not in forbidden and (a!=0 or t==0 or t>=22)
def cellok(a,t,j):
 if not basic(a,t):return False
 if not a:return (abs(j)<=1 if t in (22,26,30,32) else abs(j)<=2 if t==28 else j==0 if t==0 else True)
 j=j if a>0 else -j;a=abs(a)
 if(a,t)==(1,23):return j in(-1,0,1,3)
 if(a,t)in[(2,28),(2,30)]:return abs(j)<=1
 if(a,t)==(3,33):return j in(-1,0)
 if(a,t)==(3,39):return j in(-2,-1,0,1)
 if(a,t)==(4,46):return j in(-2,-1,0,1)
 return True
@cache
def rowreq(a,t,j):
 if not cellok(a,t,j):return False
 for l in (-2,-1,1,2):
  aa,tt,sh=fold(a+l,t+23*l*l+2*l*(7*j+2*a));jj=j+3*l+sh
  if not cellok(aa,tt,jj):return False
 return True
def inside(k,h):
 a,b,c=k
 return [a+b+c-h,33-b-c+h,33-a-c+h,c-h,33-a-b+h,b-h,a-h,h]
def screen(k,h):
 n=inside(k,h)
 if min(n)<0:return False
 for w in wt:
  a0=3*sum(w);t0=33*sum(i*i for i in w)+2*sum(k0*w[i]*w[j]for k0,(i,j)in zip(k,((0,1),(0,2),(1,2))))
  a,t,e=fold(a0,t0)
  if not basic(a,t):return False
  if t>105:continue
  xs=[e-sum(wi*pi for wi,pi in zip(w,p))for p in pat]
  for nn,x in zip(n,xs):
   if nn and not rowreq(a,t,x):return False
  if abs(a)==3 and t==33:
   sg=1 if a>0 else -1
   for j in range(3):
    k0=-sum(n0*sg*x*p[j]for p,x,n0 in zip(pat,xs,n))
    if k0 not in (*S,33):return False
  if (abs(a),t)==(0,28) and sum(nn for nn,x in zip(n,xs)if abs(x)==2)>1:return False
  if (abs(a),t)==(3,39) and sum(nn for nn,x in zip(n,xs)if x*(1 if a>0 else -1)==-2)>1:return False
 return True
from itertools import combinations_with_replacement as cr
from math import comb
pairs=((0,1),(0,2),(1,2))
emax={3:3,4:0,5:0,6:2,9:3,10:3,11:4,12:5,13:5,16:7,17:8,18:8,19:9,20:10}
wm={3:3,4:0,5:0,6:0,9:1,10:2,11:2,12:2,13:3,16:3,17:4,18:5,19:5,20:6}
def make():
 rows=[]
 for w,p in enumerate(pat):
  b=[6-4*x for x in p]
  for o in range(min(b)+1):
   for ab in range(min(b[0],b[1])-o+1):
    for ac in range(min(b[0]-o-ab,b[2]-o)+1):
     for bc in range(min(b[1]-o-ab,b[2]-o-ac)+1):
      v=[0,b[2]-o-ac-bc,b[1]-o-ab-bc,bc,b[0]-o-ab-ac,ac,ab,o];v[0]=14-sum(v)
      if min(v)<0:continue
      assert sum(v)==14 and all(sum(v[i]*pat[i][j] for i in range(8))==b[j]for j in range(3))
      q=tuple(sum(n for n,pp in zip(v,pat) if pp[i]and pp[j])if p[i]and p[j]else 0 for i,j in pairs)
      cap=tuple(x+int(i==w)for i,x in enumerate(v))
      coeff=[int(i==w)for i in range(8)]+[(i==w)*v[j]-(j==w)*v[i]for i,j in cr(range(8),2)if i!=j]+[2*v[i]*v[j]+(i==w)*v[j]+(j==w)*v[i]for i,j in cr(range(8),2)]+[a for x in q for a in(x,comb(x,2))]
      assert len(coeff)==78
      rows.append((w,cap,q,coeff))
 return rows
ks={tuple(sorted(k))for i,j,l in cr(V,3)for k in product(allowed[i,j],allowed[i,l],allowed[j,l])}
raw={(k,h)for k in ks for h in range(min(k)+1)if min(inside(k,h))>=0}
physical={(k,h)for k,h in raw if screen(k,h)}
assert (len(V),len(ks),len(raw),len(physical))==(8,154,1130,1101)
data=json.loads((D/'prices.json').read_text());elim=set();Checked=0;rows=make()
for k,h,co in data:
 k=tuple(k);assert(k,h)in physical and(k,h)not in elim;elim.add((k,h))
 n=inside(k,h); assert sum(n)==99
 rhs=n+[0]*28+[24*n[i]*(i==j)+4*n[i]*n[j]for i,j in cr(range(8),2)]+[s for x in k for s in(2*emax[x],wm[x])]
 assert len(co)==len(rhs)==78 and all(type(x)is int for x in co) and min(co[-6:])>=0 and sum(x*y for x,y in zip(co,rhs))<0
 nz=[(i,y)for i,y in enumerate(co)if y]
 for w,cap,q,col in rows:
  if not n[w]or any(t>nn for t,nn in zip(cap,n))or any(kk in (4,5,6)and x>int(kk==6)for kk,x in zip(k,q)):continue
  assert sum(col[i]*y for i,y in nz)>=0,(k,h,w,cap)
  Checked+=1
surv=physical-elim
assert (len(elim),len(surv),len({k for k,h in surv}))==(230,871,148)
print('PASS: 154 signed-order signatures; 1130 nonnegative rooted cells -> 1101 short-field cells -> 871 cells on 148 signatures.')
print('Exact integer prices:',len(data),'complete individually rooted legal histogram columns:',Checked)
for k in [(12,20,20),(11,20,20),(5,17,17),(4,4,12)]:
 print(k,sorted(h for kk,h in surv if kk==k))
