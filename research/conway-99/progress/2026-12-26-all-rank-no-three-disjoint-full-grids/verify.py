from pathlib import Path
import sys,json,lzma,base64
from collections import Counter
D=Path(__file__).resolve().parent;sys.path.insert(0,str(D))
from physical import reps,matrix,prune
assert not sys.flags.optimize
def read(n):return json.loads(lzma.decompress(base64.b64decode((D/(n+'-prices.txt')).read_text())))
bp=read('base');tp=read('triangle');cs=Counter();ncol=csite=ctri=0;prices=[]
r=reps();assert len(r)==75
for i,rep in enumerate(r.values()):
 k=','.join(map(str,rep))
 if k in bp:
  s,p=bp.pop(k);b,c,tu=matrix(rep,s);Y=[0]*len(b)
  for j,d in p:assert 0<=j<len(b)and isinstance(d,int);Y[j]=d
  assert min(sum(Y[h]*v for h,v in col.items())for col in c)>=0
  w=sum(d*y for d,y in zip(b,Y));assert w<0
  cs[s]+=1;ncol+=len(c);prices.append(w);continue
 a=prune(rep)
 if a is None:assert k not in tp;cs['support']+=1;continue
 A,R,C,L,S,q,tri,loc,vs,ts=a;arr=iter(tp.pop(k));Y={}
 for x,s in enumerate(S):
  for key in [('one',x),('deg',x)]+[('spread',x,g)for g in range(3)]+[('known',x,y)for y in sorted(s)]+[('two',x,h)for h in range(27)]:
   Y[key]=next(arr);assert isinstance(Y[key],int)
 assert next(arr,None)is None
 for x in vs:
  v=Y['one',x] if x<27 else 0
  v-=7*Y['deg',x]+sum(Y['spread',x,g]for g in range(3))+sum(Y['known',x,y]for y in S[x])
  v-=sum(Y['two',x,h]*(12*int(h==x)+2-int(h in S[x])-len(S[x]&S[h]))for h in range(27))
  assert v>=0,(i,'site',x,v)
 for t in ts:
  T,cl=tri[t];v=0
  for x in T:
   v+=Y['deg',x]+sum(Y['spread',x,g]for g in range(3)if cl&(1<<g))
   for y in T:
    if y==x:continue
    if y<27:v+=Y['known',x,y]
    else:v+=sum(Y['two',x,h]for h in S[y])
  assert v>=0,(i,'triangle',t,v)
 w=sum(Y['one',x]for x in range(27));assert w<0;cs['triangle']+=1;csite+=len(vs);ctri+=len(ts);prices.append(w)
 print('named global',i,len(vs),len(ts),w,flush=True)
assert not tp and not bp and cs['support']==13 and cs['triangle']==19 and sum(cs.get(i,0)for i in range(3))==43
print('PASS',len(r),'triple geometries; bins',dict(cs),'initial columns',ncol,'actual site/triangle columns',csite,ctri,'strict min/max',min(prices),max(prices),'; no three disjoint triple-full grids.')
