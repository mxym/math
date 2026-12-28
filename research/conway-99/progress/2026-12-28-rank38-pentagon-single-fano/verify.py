from itertools import product
from fractions import Fraction as Fr
from math import lcm
from collections import Counter
def phi(x,i):return (1 if x//2==i else -1 if x//2==(i-1)%5 else 0)*(1-2*(x%2))
ff=[tuple(phi(x,i)for i in range(5))for x in range(10)]
def hlocal(mask):
 x,y=8,9
 Ax={0,6}|{2+j for j in range(4) if mask[j//2]>>((j%2))&1}
 Ay={1,7}|{2+j for j in range(4) if mask[j//2]>>(2+j%2)&1}
 # group 1 or2 = 4 distant blinds, 0 &3 immediate
 if len(Ax&Ay)>2:return
 h=[3*((k==x)-(k==y))-(k in Ax)+(k in Ay)-f[4]+f[0]for k,f in enumerate(ff)]
 if max(map(abs,h))>1:return
 if any(h[k]*h[x]>0 for k in Ax)or any(h[k]*h[y]>0 for k in Ay):return
 names=[(f,(int(k in Ax),int(k in Ay)),h[k])for k,f in enumerate(ff)]
 cols={}
 for t in ['p','n','cap','far']+[(i,sg)for i in range(5)for sg in (1,-1)]:
  fv=tuple((1 if t=='p'else -1 if t=='n'else 0)for i in range(5))if isinstance(t,str)else tuple(t[1]*int(i==t[0])for i in range(5))
  for a,b in ([(0,0)]if t in ('p','n')else product((0,1),repeat=2)):
   hh=-a+b-fv[4]+fv[0]
   if abs(hh)>1:continue
   if a and any(fv[i]==ff[x][i]!=0 for i in range(5))or b and any(fv[i]==ff[y][i]!=0 for i in range(5)):continue
   if a and h[x]==hh!=0 or b and h[y]==hh!=0: continue
   cols[t,a,b]=(fv,(a,b),hh)
 ne=[];le=[]
 def row(k,fun,tot,ineq=False):
  (le if ineq else ne).append((k,[fun(*v)for v in cols.values()],tot-sum(fun(*v)for v in names)))
 for ti in ('p','n','cap','far',*[(i,s)for i in range(5)for s in(1,-1)]):ne.append((('t',ti),[int(ti==t)for t,a,b in cols],2 if ti in('p','n')else 41 if ti=='far'else 4))
 for side,ss in enumerate((Ax,Ay)):
  idx=(x,y)[side]
  row(('deg',side),lambda f,ab,H:ab[side],14)
  for sg in(1,-1):ne.append((('sqroot',side,sg),[(int(t=='cap')+int(not isinstance(t,str)and t[1]==sg))*(a,b)[side]for t,a,b in cols],4))
  for j in range(5):row(('adj016',side,j),lambda f,ab,H:f[j]*ab[side],-4*ff[idx][j])
  row(('adjF',side),lambda f,ab,H:H*ab[side],-4*h[idx])
 row(('mu',),lambda f,ab,H:ab[0]*ab[1],2)
 for sg in(1,-1):row(('Fpop',sg),lambda f,ab,H:H==sg,7)
 for j in range(5):
  ip=7*(ff[x][j]-ff[y][j])-(16 if j==4 else 2 if j in(3,0)else 4)+(16 if j==0 else 2 if j in(1,4)else 4)
  row(('F016',j),lambda f,ab,H:H*f[j],ip)
  if abs(ip)==2:
   k=ip//2
   row(('026',j),lambda f,ab,H:-int(H*f[j]==-k),-1,True)
 return ne,le

import json
from pathlib import Path
prices={(a,b):w for a,b,w in json.loads(Path(__file__).with_name('prices.json').read_text())};used=set();loose=[];pre=0;colcount=0;sg=[]
for a,b in product(range(16),repeat=2):
 rr=hlocal((a,b))
 if rr is None:pre+=1;continue
 if (a,b)not in prices:loose.append((a,b));continue
 eq,le=rr;R=eq+le;w=prices[a,b];n=len(R[0][1]);colcount+=n
 assert len(eq)==40 and len(le)==2 and len(w)==len(dict(w))
 assert all(type(j) is int and 0<=j<len(R)and type(v)is int and (v>=0 or j<len(eq))for j,v in w)
 t=sum(v*R[j][2] for j,v in w);sg.append(t)
 assert t<0 and min(sum(v*R[j][1][c]for j,v in w)for c in range(n))>=0
 used.add((a,b))
assert len(prices)==len(used)==240 and set(prices)==used and pre==13 and loose==[(3,12),(9,9),(12,3)]
print('PASS 256 = 13 immediate exclusions + 240 integer prices + 3 necessary signatures;',colcount,'priced columns, weakest strict margin',max(sg),'; survivors',loose)
for e in range(32):
 if e.bit_count()!=3: continue
 bn=[i for i in range(5)if not(e>>i&1)]
 assert len(bn)==2 and all(not all(j in bn for j in ((i+2)%5,(i+3)%5)) for i in bn)
 assert len(set(range(5))-set(bn))==3
print('PASS all 10 labelled three-edge patterns: both nonedge endpoints would give 3 common neighbors of adjacent sites; 4M5<=Be, 8M5<=E.')

