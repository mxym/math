"""Build the pencil and the rational physical projections without numerical libraries."""
from fractions import Fraction as F
from itertools import combinations,permutations,product
from math import lcm
from pathlib import Path
import sys
P=Path(__file__).resolve().parent
M=[[14,4,4,4,4,1,1,1,1],[4,14,-1,1,-1,1,-1,4,1],[4,-1,14,-1,1,-4,-1,1,-1],[4,1,-1,14,-1,-1,1,-1,-1],[4,-1,1,-1,14,-1,-4,-1,4],[1,1,-4,-1,-1,14,-1,4,1],[1,-1,-1,1,-4,-1,14,1,-1],[1,4,1,-1,-1,4,1,14,-1],[1,1,-1,-1,4,1,-1,-1,14]]
def invert(A):
 n=len(A);B=[[F(x) for x in row]+[F(i==j) for j in range(n)]for i,row in enumerate(A)]
 for j in range(n):
  k=next((k for k in range(j,n)if B[k][j]),None)
  if k is None:return
  B[k],B[j]=B[j],B[k];p=B[j][j];B[j]=[x/p for x in B[j]]
  for i in range(n):
   if i!=j and B[i][j]:
    a=B[i][j];B[i]=[x-a*y for x,y in zip(B[i],B[j])]
 return [row[n:]for row in B]
def inputdata():
 V=range(14);E=range(7);H=range(7,14);A=[[int((i<7)!=(j<7)and ((i%7+1)&(j%7+1)).bit_count()%2)for j in V]for i in V]
 sq=[{a,b,c,d}for (a,b),(c,d)in product(combinations(E,2),combinations(H,2))if all(A[i][j]for i in (a,b)for j in (c,d))];units=[]
 for s in sq:
  bl=[{i,j}for i,j in product(E,H)if not {i,j}&s and all(not A[v][w]for v in (i,j)for w in s|{i,j})];assert len(bl)==1;units.append((s,bl[0]))
 ex=[({p},set(x))for p in V for x in combinations([i for i in V if i!=p and (i<7)==(p<7)],3)];assert(len(sq),len(ex))==(21,280)
 def rd(t,u,v):
  s,w=units[t];h,b=units[u];x={1 if p<7 else -1 for p in s&(h|b)};y={1 if p<7 else -1 for p in h&(s|w)}
  return len(s&h)<=1 and (not s&h or v==1) and any(x<={a} and y<={a*v}for a in (1,-1))
 eligible=[X for X in permutations(range(21),4)if all(rd(X[i],X[j],M[1+i][1+j]) for i,j in combinations(range(4),2))]
 group=[]
 for a,b,c in permutations(range(1,8),3):
  p=[(a if j&1 else 0)^(b if j&2 else 0)^(c if j&4 else 0)for j in range(1,8)]
  if min(p)==0:continue
  assert len(set(p))==7
  p=[v-1 for v in p];du=[next(j for j in H if all(A[i][t]==A[p[i]][j]for i in E))for t in H]
  for sw in (0,7):
   f=[(v+sw)%14 for v in p+du];assert all(A[i][j]==A[f[i]][f[j]]for i in V for j in V)
   group.append([sq.index({f[v]for v in s})for s in sq])
 keep=sorted({min(tuple(g[x]for x in k)for g in group) for k in eligible});print('four ordered charts',len(eligible),len(keep),keep,flush=True)
 assert len(group)==336 and len(eligible)==168 and len(keep)==1
 kernel=[[27*int(i==j)+1-9*A[i][j] for j in V]for i in V];pl=[[693*int(i==j)-7-11*kernel[i][j]for j in V]for i in V]
 def metric(mm,scale):
  ix=[]
  for j in V:
   xx=ix+[j]
   if invert([[mm[i][k]for k in xx]for i in xx])is not None:ix=xx
  mat=invert([[mm[i][k]for k in ix]for i in ix]);vals=[[next((scale*mat[ii][jj] for ii,u in enumerate(ix)for jj,v in enumerate(ix)if (u,v)==(i,j)),F(0))for j in V]for i in V];den=lcm(*(x.denominator for t in vals for x in t))
  return [den]+[int(x*den)for t in vals for x in t]
 data=[len(M)-1]+[x for row in M[1:]for x in row[1:]]+[len(units)]+[len(units)+len(ex)]+[p for s,w in units+ex for p in [sum(1<<i for i in s),sum(1<<i for i in w)]]+metric(kernel,63)+metric(pl,693)+[len(keep)]+[i for x in keep for i in x]
 return ' '.join(map(str,data))+'\n'
if __name__=='__main__':
 inp=inputdata()
 if len(sys.argv)>1:Path(sys.argv[1]).write_text(inp);sys.exit(0)
 sys.path.insert(0,str(P))
 from exact import run
 run(inp)
