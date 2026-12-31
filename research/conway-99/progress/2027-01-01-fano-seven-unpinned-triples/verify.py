"""Exact seven-axis signed atlas and high-site cover. Standard library only."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from signed import seven,poss,cb,Counter
from itertools import permutations
def pc(x):return x.bit_count()
def bits(x):
 while x:
  a=x&-x;yield a;x-=a
def ids(x):return (a.bit_length()-1 for a in bits(x))
def packed(g):
 n=len(g);V=[];S=[];P=[]
 for k in range(3,min(4,n)+1):
  for I in cb(range(n),k):
   if any(g[i][j]*g[i][a]*g[j][a]<0 for i,j,a in cb(I,3)):continue
   m=sum(1<<i for i in I)
   if k==3:P.append(m)
   for e in(-1,1):
    v=[0]*n;v[I[0]]=e
    for i in I[1:]:v[i]=e*g[I[0]][i]
    V.append(v);S.append(m)
 own={p:sum(1<<i for i,s in enumerate(S)if s&p==p)for p in P}
 ban=[]
 for s,v in zip(S,V):
  ban.append(sum(1<<i for i,(h,w)in enumerate(zip(S,V))if pc(s&h)>=3 or pc(s&h)==2 and any(v[k]==w[k]for k in ids(s&h))))
 return V,S,P,own,ban,(1<<len(S))-1
def cover(ask,ban,allmask,jobs=False):
 # Branch on the first selected site in the least-supported outstanding requirement.
 req=tuple(sorted(set(ask)));picked=[];nodes=0
 def recurse(active,rest,cur):
  nonlocal nodes
  nodes+=1
  if not active:
   if not jobs:return True
   if not rest:picked.append(cur);return False
   v=rest&-rest;recurse((),rest^v,cur);recurse((),rest&~ban[v.bit_length()-1],cur|v);return False
  best=min((r&rest for r in active),key=pc)
  for v in bits(best):
   if recurse([r for r in active if not v&r],rest&~ban[v.bit_length()-1],cur|v):return True
   rest^=v
  return False
 status=recurse(req,allmask,0)
 return picked if jobs else status

def orbit_ownership(V,R,g):
 n=len(g);vlookup={tuple(v):i for i,v in enumerate(V)};group=[]
 for pi in permutations(range(n)):
  a=[1]+[g[0][i]*g[pi[0]][pi[i]] for i in range(1,n)]
  if any(g[i][j]!=a[i]*a[j]*g[pi[i]][pi[j]]for i,j in cb(range(n),2)):continue
  for s in(-1,1):
   u=[]
   for v in V:
    x=[0]*n
    for i in range(n):x[pi[i]]=s*a[i]*v[i]
    u.append(vlookup[tuple(x)])
   group.append(u)
 w=Counter()
 while R:
  v=min(R);O={sum(1<<pi[i]for i in ids(v)) for pi in group};assert O<=R; R-=O;w[len(O)]+=1
 return w
def main():
 assert __debug__; seen={}; mass=orbits=0
 expected={1:(21,30,True),659:(1260,20,True),1781:(1260,15,False),5871:(21,5,True)}
 for mask,mul,g in seven(7):
  mass+=mul;orbits+=1
  if not poss(g):continue
  V,S,P,W,B,U=packed(g)
  # Fewer than 3 gaps would leave every positive triple outside some 2-set pinned.
  for omit in cb(P,2):
   assert not cover([W[x]for x in P if x not in omit],B,U)
  d=[W[x]|W[y]for x,y in cb(P,2)if pc(x&y)==2];cap1=cover(d,B,U)
  seen[mask]=(mul,len(P),not cap1)
  if cap1:
   assert mask==1781
   R=set(cover(d,B,U,True));assert len(R)==48
   gap=Counter(sum(not W[y]&v for y in P)for v in R)
   shape=Counter((sum(pc(S[j])==3 for j in ids(v)),sum(pc(S[j])==4 for j in ids(v))) for v in R)
   assert gap=={3:8,4:20,5:20} and shape=={(6,1):20,(7,1):20,(8,1):8}
   orb=orbit_ownership(V,R.copy(),g);assert orb=={4:10,8:1}
   print('exceptional signed high-site records=48; named trace orbits=11; gaps=',sorted(gap.items()))
 assert orbits==54 and mass==32768 and seen==expected
 print('PASS 32,768 -> 54 -> 4; 3/4 signatures force common-base repeat; all 4 force at least 3 unpinned positive triples.')
if __name__=='__main__':main()
