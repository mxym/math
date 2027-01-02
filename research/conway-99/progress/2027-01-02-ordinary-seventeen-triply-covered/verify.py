"""Zhang, Yongxian. Integer audit of the seventeen-field cut and majority ledger."""
from pathlib import Path
import sys,json
D=Path(__file__).resolve().parent;sys.path.insert(0,str(D))
from geometry import *
W=(5,2,0,0,0,1,3)
def main():
 tables=json.loads((D/'marks.json').read_text());bs=[(1,k)for k in range(3,28,4)]+[(3,k)for k in range(7,24,4)]+[(5,k)for k in range(15,24,4)]+[(7,23)]
 assert [tuple(b)for b,st,p,s in tables]==bs
 rem=prices=flags_=0;lower=[]
 for b,st,p,ss in tables:
  b=tuple(b);S,flags=data(b);S=set(S);T=total(b)
  for gone in st:
   used=set()
   for x,v in gone:
    x=tuple(x);assert x in S and x not in used;used.add(x)
    target=tuple(a-c for a,c in zip(T,glob(x)))+tar(b,x)
    assert dot(v,target)<0
    for y in S:
     for h,l in flags(x,y):assert dot(v,glob(y)+row(x,y,h,l))>=0;flags_+=1
   S-=used;rem+=len(used)
  if p:
   assert dot(p,T)<0 and all(dot(p,glob(x))>=0 for x in S)and not ss;lower.append(None);continue
  assert S==set(map(tuple,ss))and len(S)==len(ss)and all(x[0]<=6 for x in S)
  goal,mode,sc,P=json.loads((D/('%d-%d.json'%b)).read_text());assert sc>0 and all(type(v)is int for v in P)
  S=sorted(S)
  group=lambda x:x if mode else (x[0],x[2])
  groups=sorted({group(x)for x in S});n=len(T);k=n+12
  assert len(P)==n+len(groups)*k and mode in(0,1)
  def block(x):s=n+k*groups.index(group(x));return P[s:s+k]
  for x in S:
   r=tuple(a-c for a,c in zip(T,glob(x)))+tar(b,x)
   assert dot(P[:n],glob(x))-dot(block(x),r)<=sc*W[x[0]]
  nflags=0
  for i,x in enumerate(S):
   for y in S[:i+1]:
    for h,l in flags(x,y):
     assert dot(block(x),glob(y)+row(x,y,h,l))+dot(block(y),glob(x)+row(y,x,h,l))<=0
     nflags+=1
  val=dot(P[:n],T);assert (goal-1)*sc<val<=goal*sc;prices+=1;flags_+=nflags;lower.append(goal)
  print('cut',b,'global lower',goal,'price',val,'/',sc,'physical pair columns',nflags)
 assert lower==[None,19,11,7,4,2,4,None,12,7,4,2,None,6,4,8]
 print('PASS cut budgets',len(bs),'root removals',rem,'reciprocal prices',prices,'columns',flags_,'majority >=51')
if __name__=='__main__':main()
