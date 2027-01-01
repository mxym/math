import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from base import *
def rank(C):
 return rk([[x%7 for x in row]for row in C])
for z,(w,r) in enumerate(root()):
 G=[[0]*6 for _ in range(6)];G[0][1]=G[1][0]=4
 for i in range(2,6):G[0][i]=G[i][0]=G[1][i]=G[i][1]=2
 for (i,j),v in zip(combinations(range(2,6),2),w):G[i][j]=G[j][i]=v
 ii=next(s for s in combinations(range(6),r)if rank([[G[i][j]for i in s]for j in s])[0]==r)
 left=[i for i in range(6)if i not in ii]
 A=[[G[i][j]%7 for j in ii]+[int(k==l)for l in range(r)]for k,i in enumerate(ii)]
 for i in range(r):
  j=next(j for j in range(i,r)if A[j][i]);A[i],A[j]=A[j],A[i];A[i]=[v*pow(A[i][i],-1,7)%7 for v in A[i]]
  for j in range(r):
   if j!=i:A[j]=[(v-A[j][i]*u)%7 for v,u in zip(A[j],A[i])]
 I=[[0]*6 for _ in range(6)]
 for i in range(r):I[i][:r]=A[i][r:]
 dt=rank([[G[i][j]for j in ii]for i in ii])[1]
 for i in range(r,6):I[i][i]=1
 if r<6 and dt not in (1,2,4):I[-1][-1]=5
 pp=[[[G[i][j]%7 for j in ii]+[0]*(6-r)for i in range(6)]]
 if r==4 and I[-1][-1]==5:
  v=next(b for b in range(7)if (1+5*b*b)%7==0)
  for a,b in [(0,1)]+[(1,k)for k in range(7)]:
   e=[p[:]for p in pp[0]];e[left[0]][4:]=[a,a*v%7];e[left[1]][4:]=[b,b*v%7];pp.append(e)
 for h,P in enumerate(pp):
  for i in range(6):
   for j in range(6):assert sum(P[i][a]*I[a][b]*P[j][b]for a in range(6)for b in range(6))%7==G[i][j]%7
  print(z,h,r,*sum(P,[]),*sum(I,[]))
