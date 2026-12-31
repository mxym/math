"""Rebuild necessary physical columns and check explicit separating prices, exact integers."""
from pathlib import Path
import sys,json
from math import comb
from fractions import Fraction as Q
from collections import Counter
if not __debug__:raise RuntimeError('assertions required')
P=Path(__file__).resolve().parent;sys.path.insert(0,str(P))
from model import model
from moments import strong
def double():
 for j,k,z,f,p in json.loads((P/'twoprices.json').read_text()):
  assert (j,k,z,f) in ((2,[8],0,37),(2,[1],0,36))
  l,b,cs,n=(model if k[0]==8 else strong)(j,k,z,f);v=Counter()
  for r,x in p[0]:v[tuple(r)]+=x
  assert set(v)<=set(l) and all(v[('bound',i)]==0 for i in range(4))
  h=[v[r]for r in l];V=lambda c:sum(x*y for x,y in zip(h,c))
  assert min(map(V,zip(*cs)))>=0 and V(b)<0
  print('Two anchors:',k,'F',f,'stars',n,'columns',len(cs[0]),'strict gap',-V(b))
def many(j,f,g,aux):
 V=Counter(g);V.update({tuple(k):y for k,y in aux})
 assert set(g)<={'pop','cs','maxc','minc','dK','t','w','rt','T2','WT','W2','fp','budget','square','light','R'}
 assert not any(V[k] for k in ['minc','dK','square','light','R'])
 p=comb(f,2);upper=(3*f+Q((8-j)*f*f,9+2*j)).__floor__()
 B={'pop':99,'cs':22*j,'maxc':8*comb(j,2),'t':14*f,'w':15*f,'rt':2*f*j,'T2':14*f,'WT':0,'W2':15*f,'fp':p,'budget':upper}
 val=lambda d:sum(k*V[r]for r,k in d.items())
 assert V['maxc']>=0 and V['budget']>=0 and val(B)<0
 for k,(s,h,y,e)in enumerate([(2,6,6,1),(4,4,4,2),(8,0,0,4),(8,4,10,0)]):
  assert val({'T2':-s,'WT':-h,'W2':-y,'fp':1,'budget':e})>=0
 n=0;checks=0
 for m in range(j+1):
  q=4*(j-m)
  for t in range(8):
   for w in range(1 if m else f-t+1):
    n+=1
    base=val({'pop':1,'cs':m,'maxc':comb(m,2),'t':t,'w':w,'rt':m*t,'T2':t*t,'WT':t*w,'W2':w*w,('At',m):-(2*f+2*t-2*w),('Aw',m):-3*(f-t-w)})
    def cost(i):return t*V['At',i]+w*V['Aw',i]+(V['edge',m,i] if m<i else -V['edge',i,m] if i<m else 0)
    for a in range(j-m+1):
     if 14*a>q:break
     for b in range(a,j-m+1):
      if 14*b<q:continue
      checks+=1
      if a==b:assert base+14*cost(a)>=0
      else:assert (b-a)*base+(14*b-q)*cost(a)+(q-14*a)*cost(b)>=0
 return n,checks,-val(B)
D=[(4,36),(5,33),(6,30),(7,27),(8,26),(9,25),(10,24),(11,23),(12,22),(13,21),(14,18),(15,17)]
if __name__=='__main__':
 double()
 prices=json.loads((P/'many-prices.json').read_text());assert len(prices)==len(D)
 for (j,f),r in zip(D,prices):
  assert r[:2]==[j,f]
  print('selected J and excluded F',j,f, 'states/checks/gap',many(*r))
 print('PASS.')
