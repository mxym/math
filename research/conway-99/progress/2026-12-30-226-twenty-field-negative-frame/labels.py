"""The complete 27-vertex parent assignment, up to the stated label symmetries.
No completion of the partly specified graph is asserted.
"""
from collections import Counter
from itertools import permutations,product
from math import perm
S=tuple((p,q) for p in range(4) for q in range(4) if p//2!=q//2)
K=tuple((i,j) for i in (0,1) for j in (2,3))
G=[p for p in permutations(range(4)) if all(p[i^1]==(p[i]^1) for i in range(4))]
assert len(S)==8 and len(G)==8
masks=[tuple(S.index((p[a],p[b])) for a,b in S) for p in G]
def canon(x):
 c={};r=[]
 for a in x:
  i=a>>1
  if i not in c:c[i]=(len(c),a%2)
  j,s=c[i];r.append(2*j+(s^(a%2)))
 return tuple(r)
def words(w=(),k=0):
 if len(w)==8:yield w,k;return
 for a in range(2*k+(k<5)):
  if len(w)%2 and w[-1]==a:continue
  yield from words(w+(a,),max(k,(a>>1)+1))
def board(w):
 # h=0; near1..14 (values 0..13); corners15..18; leaf remotes19..26.
 g=[0]*27
 def add(u,v):g[u]|=1<<v;g[v]|=1<<u
 for v in range(14):
  add(0,1+v)
  if v%2==0:add(1+v,1+(v^1))
 for j,(p,q) in enumerate(K):
  add(15+j,p+1);add(15+j,q+1)
 for j,(p,q) in enumerate(S):
  add(19+j,p+1);add(19+j,5+w[j]);add(19+j,15+K.index(tuple(sorted((p,q)))))
 return g
def main():
 hist=Counter(); rep=Counter(); H2=Counter(); bad=0
 for w,k in words():
  hist[k]+=1
  orbit={canon(tuple(w[j] for j in m)) for m in masks}
  if w!=min(orbit):continue
  rep[k]+=1;H2[len(orbit)]+=1
  g=board(w)
  if any((g[i]&g[j]).bit_count()>2-((g[i]>>j)&1) for i in range(27) for j in range(i)):bad+=1
 full=sum(n*2**k*perm(5,k) for k,n in hist.items())
 print('labelled',full,'external-parent words',sum(hist.values()),sorted(hist.items()))
 print('full cell automorphism orbits',sum(rep.values()),sorted(rep.items()),'orbit sizes',sorted(H2.items()),'bare board codegree fails',bad)
 assert full==90**4 and sum(hist.values())==sum(k*n for k,n in H2.items())
 assert hist=={1:8,2:2588,3:15580,4:17497,5:6336} and bad==0
if __name__=='__main__':main()
