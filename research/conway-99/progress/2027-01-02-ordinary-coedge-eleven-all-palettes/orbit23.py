"""Check explicit simultaneous matching permutations on exceptional parent 23, no imports outside standard library."""
from pathlib import Path
from itertools import combinations_with_replacement as cr
def checkorbit(data,grams,cfg):
 S=list(map(int,data.splitlines()[int(grams.splitlines()[23].split()[0])].split()))
 g=grams.splitlines()[23].split()[1];G=[[16*(i==j)for i in range(12)]for j in range(12)]
 for i in range(12):
  for j in range(i):G[i][j]=G[j][i]=g[i*(i-1)//2+j]-48
 def mats(s):
  if not s:yield ();return
  a=min(s)
  for b in sorted(s-{a}):
   if not any((t>>a)&(t>>b)&1 for t in S):
    for c in mats(s-{a,b}):yield ((a,b),)+c
 M=list(mats(set(range(12))));nums={r:i for i,r in enumerate(M)}
 U=list(cr(range(len(M)),2));iu={r:i for i,r in enumerate(U)}
 maps=[]
 for op in cfg['perms']:
  v,p=op[:12],op[12:]
  assert sorted(p)==sorted(v)==list(range(12))
  assert all(sum(1<<p[j] for j in range(12) if S[i]>>j&1)==S[v[i]] and all(G[i][k]==G[v[i]][v[k]] for k in range(12))for i in range(12))
  I=[nums[tuple(sorted(tuple(sorted((p[a],p[b])))for a,b in m))]for m in M]
  maps.append([iu[tuple(sorted((I[a],I[b])))]for a,b in U])
 assert len(maps)==3 and maps[0]==list(range(len(U))) and all(maps[1][maps[1][k]]==maps[2][k] and maps[2][maps[1][k]]==k for k in range(len(U)))
 assert len(U)==9045
 rows=cfg['rows'];assert len(rows)==3039 and len({min(m[i]for m in maps)for i,h in rows})==3039 and {j for i,h in rows for m in maps for j in [m[i]]}==set(range(9045))
 assert all(h in {*range(12),20} and 0<=i<9045 for i,h in rows)
 return dict(rows)
