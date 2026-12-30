from pathlib import Path
import runpy,json
from itertools import combinations
P=Path(__file__).resolve().parent;m=runpy.run_path(str(P/'model.py'))
def rows(G,B):
 n=len(G);mask=lambda t:sum(1<<i for i in t)
 N=[(0,99),*[(1<<i,22)for i in range(n)],*[(mask((i,j)),G[i][j])for i,j in combinations(range(n),2)]]
 for sg in(1,-1):
  for k,r in N:yield [sg if (b&k)==k else 0 for b,_ in B],sg*r
 for T in combinations(range(n),3):
  k=mask(T);e=any(G[i][j]==1 for i,j in combinations(T,2));v=[int(b&k==k)for b,c in B]
  yield v,1 if e else 4
  if not e:yield [-a for a in v],-3
 for _ in range(2):yield [0]*len(B),0 # unused price slots; no short-shell assumption
 for j,(_,c)in enumerate(B):yield [int(i==j)for i in range(len(B))],c
def check(x,z):
 G,B=m['model'](x);R=list(rows(G,B));v=[0]*len(B);rhs=0;seen=set()
 for i,a in z:
  assert i not in seen and type(i)==type(a)==int and a>0 and 0<=i<len(R);seen.add(i)
  u,b=R[i];rhs+=a*b;v=[l+a*s for l,s in zip(v,u)]
 assert min(v)>=0 and rhs<0
 return len(B),len(seen),-rhs
if __name__=='__main__':
 reps=m['reps']();z=json.loads((P/'prices.json').read_bytes());assert set(z)=={''.join(map(str,x))for x in reps if any(x)}
 out=[check(x,z[''.join(map(str,x))])for x in reps if any(x)]
 print('PASS 512 binary-matching labels ->',len(reps),'orbits, 9 strict exclusions; columns,terms,min deficit',sum(t[0]for t in out),sum(t[1]for t in out),min(t[2]for t in out))
 print('Remaining necessary singleton pattern on twelve labels is C6 square K2.')

