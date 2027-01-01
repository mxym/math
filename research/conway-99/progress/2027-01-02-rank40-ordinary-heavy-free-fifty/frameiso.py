from pathlib import Path as P
C=[list(map(int,l.split()))for l in (P(__file__).resolve().parent/'C25.txt').read_text().splitlines()]
def iso(X,Y,one):
 out=[]
 def dfs(d,a,b):
  if not a:out.append(tuple(d[i]for i in range(25)));return 
  cand={i:[k for k in b if all(X[i][u]==Y[k][v]for u,v in d.items())]for i in a};i=min(a,key=lambda t:(len(cand[t]),t))
  for j in cand[i]:
   dfs({**d,i:j},a-{i},b-{j})
   if one and out:return
 dfs({24:24},set(range(24)),set(range(24)));return out
def same(M):
 cen=[i for i in range(25)if all(abs(j)==2 for j in M[i])];assert len(cen)==1;c=cen[0];a=[i for i in range(25)if i!=c]+[c];s=[M[c][i]//2 for i in a];X=[[M[i][j]*si*sj for j,sj in zip(a,s)]for i,si in zip(a,s)]
 return bool(iso(X,C,True))
def sym():
 G=iso(C,C,False);assert len(G)==336;P0={(i,j)for i in range(25)for j in range(25)if i!=j};reps=[]
 while P0:
  u,v=min(P0);orb={(g[u],g[v])for g in G};reps.append((u,v,len(orb)));P0-=orb
 assert reps==[(0,1,168),(0,2,168),(0,4,168),(0,7,24),(0,18,24),(0,24,24),(24,0,24)]
 return reps
