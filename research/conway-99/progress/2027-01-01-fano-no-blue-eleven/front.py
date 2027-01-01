"""Exact 11-vertex signed finite chart census, including both degenerate lift charts."""
from pathlib import Path
import sys,subprocess,tempfile
from collections import Counter
from itertools import permutations,combinations
P=Path(__file__).resolve().parent
U=Path(sys.argv[1]).resolve();sys.path.insert(0,str(U))
import twelve
def screened(code,X):
 n=11;M=[r[:6]for r in twelve.M[:6]];G=[[14*(i==j)for j in range(n)]for i in range(n)]
 for i in range(n):
  for j in range(i):
   g=ord(code[i*(i-1)//2+j])-67;assert abs(g)in(1,4);G[i][j]=G[j][i]=g
 for f in range(n):
  if sum(abs(a)==4 for a in G[f])!=4:continue
  e=[1 if g>0 else -1 for g in G[f]];g=[[x*e[i]*e[j]for j,x in enumerate(t)] for i,t in enumerate(G)]
  strong=[i for i in range(n)if g[f][i]==4]
  if tuple(g[i][j]for i,j in combinations(strong,2))not in X:return 'trace'
  for a in permutations(strong):
   if any(g[a[i]][a[j]]!=M[i+1][j+1] for i,j in combinations(range(4),2)):continue
   for r in range(n):
    if g[f][r]==1 and all(g[r][a[i]]==M[5][i+1] for i in range(4)):return 'six'
 return 'open'
def compute():
 with tempfile.TemporaryDirectory()as out:
  w=Path(out);e=w/'emit';c=w/'collapse'
  for exe,src in ((e,U/'twelve.cpp'),(c,P/'collapse.cpp')):subprocess.run(['c++','-O3','-std=c++17',str(src),'-o',str(exe)],check=True)
  total=0;domains=[];expected=[12420,31644,51660,31644,51660,6240,65180,12420]
  for b,sz,T in twelve.orbs(5):
   for m,lab,rows,root in twelve.boards(T,11):
    z=subprocess.run([e],input=f'11 5 {m}\n'+lab+'\n'+'\n'.join(rows)+'\n',text=True,capture_output=True,check=True).stdout.splitlines()
    nodes,bad,n,misc=map(int,z.pop().split());assert n==len(z)==expected[len(domains)]and bad==misc==0 and all(len(t)==55 for t in z)
    total+=n;domains.append('\n'.join(z));print('chart',b,root,n,flush=True)
  assert total==262868 and len(domains)==8
  data=subprocess.run([c],input='\n'.join(domains)+'\n',text=True,capture_output=True,check=True).stdout.splitlines()
  assert len(data)==702 and sum(int(t.split()[1])for t in data)==total
  X=twelve.masks();by=Counter();ret=[]
  for row in data:
   s,n=row.split();k=screened(s,X);by[k]+=1
   if k=='open':ret.append((s,int(n)))
  assert by==dict(trace=410,six=11,open=281)
  return ret
if __name__=='__main__':
 r=compute();print('front PASS',len(r))
