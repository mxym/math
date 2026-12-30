from itertools import combinations
from fractions import Fraction
from collections import Counter
from pathlib import Path
import runpy
def trial(m,ms,es):
 pop=int.bit_count
 masks=[sum(1<<i for i in ij)for ij in combinations(range(17),11)]
 assert len(masks)==12376
 a=[0]*23
 def link(i,j):a[i]|=1<<j;a[j]|=1<<i
 if m:link(0,3)
 for j,z in enumerate(ms):
  for i in range(6):
   if z>>i&1:link(i,j+6)
 for i,j in es:link(i+6,j+6)
 assert all(pop(a[i]&a[j])<=2-(a[i]>>j&1)for i in range(23)for j in range(i))
 H=[[22 if i==j else -5 if i//4!=j//4 else 4 for j in range(8)]+[7 if i//4==k//3 and k<6 else -2 for k in range(23)]for i in range(8)]
 H+=[[H[j][i+8]for j in range(8)]+[28 if i==j else 1-9*(a[i]>>j&1)for j in range(23)]for i in range(23)]
 # Strictly positive principal part consisting of the eight sets plus these 22 sites.
 # In the event of extra dependence, select a smaller exact positive minor.
 Q=[row[:]for row in H];ind=list(range(31));prev=1;r=0
 for i in range(31):
  assert all(Q[j][j]>=0 for j in range(i,31))
  j=next((j for j in range(i,31)if Q[j][j]),None)
  if j is None:
   assert all(Q[k][l]==0 for k in range(i,31)for l in range(i,31));break
  Q[i],Q[j]=Q[j],Q[i]
  for row in Q:row[i],row[j]=row[j],row[i]
  ind[i],ind[j]=ind[j],ind[i]
  p=Q[i][i]
  for k in range(i+1,31):
   for l in range(i+1,31):
    val=Q[k][l]*p-Q[k][i]*Q[i][l];assert val%prev==0;Q[k][l]=val//prev
  prev=p;r+=1
 I=ind[:r]
 W=[[H[i][j] for j in I]+[int(i==j)for j in I]for i in I]
 d=1
 for j in range(r):
  p=W[j][j];assert p>0
  for i in range(r):
   if i==j:continue
   b=W[i][j]
   for k in range(2*r):
    if j!=k:
     v=W[i][k]*p-b*W[j][k];assert v%d==0;W[i][k]=v//d
   W[i][j]=0
  d=p
 inv=[row[r:]for row in W];c0=0;best=None
 for z in masks:
  zz=z<<6
  if any(pop(p&zz)>(0 if zz>>j&1 else 4)for j,p in enumerate(a)):continue
  c0+=1;site=[9*(zz>>j&1)-2 for j in range(23)]
  for u in range(3):
   v=2-u;x=[4]*u+[-5]*(4-u)+[4]*v+[-5]*(4-v)+site
   y=[x[i]for i in I];e=sum(i*sum(k*j for k,j in zip(row,y))for i,row in zip(y,inv));gap=Fraction(e,d)-22
   if best is None or gap<best:best=gap
   assert gap>0, (m,ms,es,z,u,gap)
 return c0,r,best
def zero():
 ms=[3,25,42]
 for i in range(3):
  for j in range(3,6):
   v=1<<i|1<<j;ms+=[v]*(2-sum(z&v==v for z in ms[:3]))
 return ms,((1,2),)
if __name__=='__main__':
 canon=runpy.run_path(str(Path(__file__).with_name('orbits.py')))['canon']
 cases=list(canon());assert len(cases)==21
 n=0;gs=[]
 for i,(m,(s,e))in enumerate([(0,zero())]+[(1,x)for x in cases]):
  c,r,g=trial(m,s,e);n+=c*3
  if g is not None:gs.append(g)
  print(i,m,c,r,g,flush=True)
 assert n==6249 and min(gs)==Fraction(27,17)
 print('PASS',len(cases)+1,n,min(gs))

