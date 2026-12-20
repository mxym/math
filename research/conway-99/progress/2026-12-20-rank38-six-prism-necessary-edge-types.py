import sys
from itertools import product,permutations
import json
def rs():
 return [(0,)+w for w in product(range(6),repeat=5) if all(sum(v//2==c for v in (0,)+w)==2 for c in range(3))]
def port(w):return next(2*(i-1)+v for i,v in enumerate(w) if i and v<2)
def acts(x,y,thirdport):
 for perm in permutations(range(1,6)):
  for t in (0,1):
   # signs are forced by image of x and by a potential swap
   for tgt in {x,y}:
    c=[0]+[x[j] for j in perm];cs=[0]+[int(v)%2^(tgt[i]%2) for i,v in enumerate(c[1:],1)]
    def app(w):
     ww=[0]+[w[j] for j in perm];return tuple(2*(([0,2,1][v//2] if t else v//2))+(v%2^cs[i]) for i,v in enumerate(ww))
    if {app(x),app(y)}!={x,y}:continue
    i,sign=divmod(thirdport,2);location=(perm.index(i+1))*2+(sign^cs[perm.index(i+1)+1])
    if location==thirdport:yield tuple(perm),t,tuple(cs)
def appl(w,g):
 p,tr,s=g;z=[0]+[w[j] for j in p];return tuple(2*([0,2,1][v//2] if tr else v//2)+(v%2^s[i]) for i,v in enumerate(z))
def go(x,y,W):
 pp={port(x),port(y)};choices=[]
 for third in set(range(10))-pp:
  g=list(acts(x,y,third));cand=[w for w in W if port(w)==third and all(sum(l==z for l,z in zip(w,t))<=2 for t in(x,y))];types={min(appl(w,q) for q in g) for w in cand};
  choices.append([len(types),len(cand),-len(g),third,sorted(types)])
 return min(choices)

def key(x,y):
 def encode(a,b,tr):
  f=lambda c:([0,2,1][c] if tr else c)
  return ''.join(chr(65+v) for v in sorted(2*(3*f(q//2)+f(t//2))+((q^t)&1) for q,t in zip(a[1:],b[1:])))
 return min(encode(a,b,t) for a,b in ((x,y),(y,x)) for t in (0,1))
W=rs();x=(0,0,2,2,4,4);ws=[w for w in W if all(a!=b for a,b in zip(x[1:],w[1:]))]
assert len(W)==960 and len(ws)==369 and len(set(key(x,w) for w in ws))==47
def cost(x,w):return(sum(a//2==b//2 for a,b in zip(x[1:],w[1:])),sum((a^b)%2==0 for a,b in zip(x[1:],w[1:])))
ks={key(x,y) for y in ws if cost(x,y)[0]+2*cost(x,y)[1]<=3};assert len(ks)==12
reps=['021535','041533','031435','051433','031535','051523','051533','031355','051335','014533','015533','013535']
keys=set();total=0
for rep in reps:
 y=tuple(map(int,rep));k=key(x,y);assert y in ws and k in ks and k not in keys;keys.add(k)
 n,num,ng,p,third=go(x,y,W);total+=n
 print(k,rep,*cost(x,y),'port',p,'raw',num,'stabilizer',-ng,'representatives',n)
 if len(sys.argv)>1:
  db=json.load(open(sys.argv[1]));c=next(q for q in db if q['k']==k)
  assert c['num']==n and c['port']==p and sorted(tuple(g) for g in c['third'])==third
assert keys==ks and total==482;print('369 rows; 47 orbit keys; 12 required-pool keys; 482 canonical third words')
