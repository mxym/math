import json
from itertools import permutations
from collections import defaultdict,Counter
G=json.load(open('core18.json'));R=json.load(open('coreparts2.json'))
F=lambda t:[(x,y)for x,y in zip(t[1::2],t[2::2])]
def tup(j,s):
 return (j,*sum(([x,y]for x,y in sorted(s)),[]))
index={tup(t[0],F(t)):i for i,t in enumerate(R)}
def perm(m,p):return sum(1<<p[i]for i in range(9)if m>>i&1)
def autos(j):
 row=G[j];col=[sum(((z>>v)&1)<<u for u,z in enumerate(row))for v in range(9)]
 from functools import lru_cache
 def find(U,V):
  # Permute rows; their pairwise common-neighbor multiplicities must be preserved.
  def rec(A,S):
   if len(A)==9:
    D={perm(k,A):l for l,k in enumerate(U[1])}
    if set(D)==set(V[1]):yield tuple(A),tuple(V[1].index(perm(k,A))for k in U[1])
    return
   u=len(A)
   for v in S:
    if all((U[0][u]&U[0][k]).bit_count()==(V[0][v]&V[0][a]).bit_count()for k,a in enumerate(A)):
     yield from rec(A+[v],S-{v})
  yield from rec([],set(range(9)))
 for sw in (0,1):
  for ps,ms in find((row,col),(col,row)if sw else(row,col)):yield sw,ps,ms

def main():
 out=[]
 for j in range(26):
  keys=[i for i,t in enumerate(R)if t[0]==j]
  if not keys:continue
  group=[]
  for sw,mp,mn in autos(j):
   motions={}
   for i in keys:
    b=[(perm(x,mp),perm(y,mn))for x,y in F(R[i])]
    if sw:b=[(y,x)for x,y in b]
    motions[i]=index[tup(j,b)]
   assert set(motions.values())==set(keys)
   group.append(motions)
  remaining=set(keys)
  while remaining:
   t=min(remaining);orbit={m[t]for m in group};assert orbit<=remaining
   remaining-=orbit;out.append((j,(t,),len(orbit)))
 assert len(out)==116 and sum(x[-1]for x in out)==561
 json.dump(out,open('smaller1.json','w'),separators=(',',':'))
 print('PASS complete single-pencil front 26 supports, 116 representatives of 561 rooted partitions')
if __name__=='__main__':main()
