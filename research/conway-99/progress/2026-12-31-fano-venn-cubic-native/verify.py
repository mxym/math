"""Rebuild physical extremal neighboring stars and check all prices in integer arithmetic."""
import json
from pathlib import Path
from fractions import Fraction as Q
from math import comb
from collections import Counter
if not __debug__:raise ValueError('assertions required')
table=list(zip(range(4,16),(29,25,24,23,22,19,16,14,13,12,12,11)))
def check(j,f,g,aux):
 v=Counter(g);assert set(g)<={'pop','cs','maxc','t','w','rt','T2','WT','W2','fp','budget','square','lotr'}
 assert min(v[k]for k in ('maxc','budget','square','lotr'))>=0
 for k,z in aux:
  k=tuple(k);assert k not in v
  assert (k[0]in('At','Aw')and len(k)==2 and 0<=k[1]<=j)or(k[0]=='edge'and len(k)==3 and 0<=k[1]<k[2]<=j and sum(k[1:])<=j)
  v[k]=z
 def val(c):return sum(n*v[k]for k,n in c.items())
 C=comb(j,2);N=comb(j,3);bounds=[]
 for e in range(j):
  p,r=divmod(2*e,j);p2min=j*comb(p,2)+r*p
  t0=max(0,N-(j-2)*e+p2min);s=Q(j,2)+e
  B={'pop':99,'cs':22*j,'maxc':8*C-7*e,'t':14*f,'w':15*f,'rt':2*f*j,'T2':14*f,'WT':0,'W2':15*f,'fp':comb(f,2),'square':21*f,'lotr':-3*t0,'budget':(3*f+2*(4-s)*f*f/(9+4*s)).__floor__()}
  bounds.append(-val(B))
 assert min(bounds)>0
 for T,W,H,M,D in [(2,6,6,1,0),(4,4,4,2,0),(8,0,0,4,2),(8,4,10,0,2)]:
  assert val({'fp':1,'T2':-T,'WT':-W,'W2':-H,'budget':M,'square':D})>=0
 checks=0;n=0
 for m in range(j+1):
  q=4*(j-m);tops=[i for i in range(j-m+1)if 14*i>=q]
  for t in range(8):
   for w in range(1 if m else f-t+1):
    n+=1
    base=val({'pop':1,'cs':m,'maxc':comb(m,2),'lotr':-comb(m,3),'t':t,'w':w,'rt':m*t,'T2':t*t,'WT':w*t,'W2':w*w,('At',m):-(2*f+2*t-2*w),('Aw',m):-3*(f-t-w)})
    c=[t*v['At',i]+w*v['Aw',i]+(v['edge',m,i]if m<i else -v['edge',i,m]if i<m else 0)for i in range(j-m+1)]
    for a in range(q//14+1):
     for b in tops:
      checks+=1
      if a==b:assert base+14*c[a]>=0
      else:assert (b-a)*base+(14*b-q)*c[a]+(q-14*a)*c[b]>=0
 return n,checks,min(bounds)
data=json.loads(Path(__file__).with_name('prices.json').read_text());assert [(r[0],r[1]-1)for r in data]==table
ss=cc=0;gap=None
for rec in data:
 n,c,g=check(*rec);ss+=n;cc+=c;gap=min(g,gap)if gap is not None else g;print('J,f,states,extremes,min gap:',*rec[:2],n,c,g)
print('PASS',sum(j for j,_ in table),'forest-edge cases',ss,'states',cc,'extreme prices; min gap',gap)
