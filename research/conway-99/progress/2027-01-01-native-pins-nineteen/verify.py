"""Integer endpoint laws on open pin paths and a separate closed hexagon."""
from pathlib import Path
from fractions import Fraction as F
from itertools import product,combinations
from collections import defaultdict
from math import lcm
from tempfile import TemporaryDirectory
import sys,subprocess
U=Path(sys.argv[1]).resolve();sys.path.insert(0,str(U))
from tables import stages,rk,states,vals
P=Path(__file__).resolve().parent
R=[(10,6,6,3),(6,10,3,6),(6,3,10,6),(3,6,6,10),(5,4,4,5),(4,5,5,4),(9,7,7,9),(7,9,9,7)]
def endpoint(n,word,cyc=False):
 T=[[0]*(2*n) for _ in range(2*n)]
 for i in range(n):
  for p,q in product(range(2),repeat=2):T[2*i+p][2*i+q]=(22 if p==q else 15)
 for (j,i),v in zip(((j,i)for j in range(n)for i in range(j)),word):
  for p,q in product(range(2),repeat=2):
   T[2*i+p][2*j+q]=T[2*j+q][2*i+p]=R[int(v)][2*p+q]
 pin=[(i+p)%(n if cyc else n+1)for i in range(n)for p in range(2)]
 return [[3*u-17-7*(pin[i]==pin[j])for j,u in enumerate(row)]for i,row in enumerate(T)]
def psd(M):
 # exact symmetric fraction-free elimination, including singular leading pivots
 z=1
 while M:
  d=M[0][0];x=M[0][1:];M=[r[1:]for r in M[1:]]
  if d<0 or d==0 and any(x):return False
  if d==0:continue
  K=[[d*v-x[i]*x[j]for j,v in enumerate(row)]for i,row in enumerate(M)]
  assert all(v%z==0 for row in K for v in row)
  M=[[v//z for v in row]for row in K];z=d
 return True
def inverse(M):
 n=len(M);a=[[F(x)for x in row]+[F(i==j)for j in range(n)]for i,row in enumerate(M)]
 for i in range(n):
  p=a[i][i];assert p>0;a[i]=[x/p for x in a[i]]
  for j in range(n):
   if j!=i:
    c=a[j][i];a[j]=[y-c*x for y,x in zip(a[j],a[i])]
 return [r[n:] for r in a]
def cross(tt):
 return [[3*R[t][2*p+q]-17 for q in range(2)]for t in tt for p in range(2)]
def good(base,tt):
 Q,f=base;X=cross(tt);V=list(zip(*X))
 Y=[[sum(x*y for x,y in zip(row,v))for v in V]for row in Q]
 return psd([[f*w-sum(V[i][k]*Y[k][j]for k in range(len(Q)))for j,w in enumerate(row)]for i,row in enumerate(endpoint(1,''))])
def main():
 with TemporaryDirectory()as td:
  exe=Path(td)/'p';subprocess.run(['c++','-std=c++17','-O3',P/'path.cpp','-o',exe],check=True)
  def templates(n,cyc=False):
   O=subprocess.check_output([exe,str(n)]+(['c']if cyc else []),text=True)
   return [s[2:]for s in O.splitlines()if s.startswith('M 'if cyc else 'W ')]
  T=templates(8);assert len(T)==333 and not any(psd(endpoint(8,s))for s in T)
  O=templates(8,True);assert len(O)==4 and not any(psd(endpoint(8,s,True))for s in O)
  f=templates(6,True);assert len(f)==1;word=f[0];G=stages(6,word)
  I=(0,1,2,3);H=[[G[i][j]for j in I]for i in I]
  IH={tuple(sum(x*y for x,y in zip(h,c))%7 for h in H):c for c in product(range(7),repeat=4)}
  assert len(IH)==2401
  _,S=states(6,word);assert len(S)==22752
  Z=inverse(endpoint(6,word,True));f=lcm(*(x.denominator for row in Z for x in row));Q=[[int(x*f)for x in row]for row in Z]
  U=set();ct=0
  for V in {s[3:7]for s in S}:
   row=[sum(x*G[j][i]for x,i in zip(IH[V],I))%7 for j in range(6)]
   for tt in product(*[[j for j,(v,_)in enumerate(vals)if v%7==y]for y in row]):
    if not good((Q,f),tt):continue
    pairs=[vals[t][1]for t in tt];ct+=1
    B=sum((pairs[i][0]-pairs[i-1][2])%3*3**i for i in range(6));E=sum((pairs[i][1]-pairs[i-1][3]+2)%3*3**i for i in range(6))
    U.add((B,E,*V))
  S=[s for s in S if (s[0],s[1],*s[3:7])in U]
  assert (ct,len(U),len(S))==(472,470,3704)
  D=defaultdict(list)
  for s in S:D[s[0]].append(s)
  # All five selected axes are interior to the putative seven-edge path, so each has at most one further strong relation.
  # Using the edge list for a truncated five-edge *actual* path can include extra candidates at its free ends, not exclude any.
  W=templates(5);assert len(W)>=9
  result=[]
  for w in W:
   A=stages(5,w)
   def dfs(path,mask):
    t=len(path)
    if t==5:return 1
    tot=0
    for st in (S if not path else D[path[-1][1]]):
     if (st[2]&mask) or any(sum(x*y for x,y in zip(st[3:9],u[9:]))%7!=A[t][i]for i,u in enumerate(path)):continue
     tot+=dfs(path+[st],mask|st[2])
    return tot
   result.append(dfs([],0))
  assert not any(result)
  print('PASS 333 open octuples and 4 octagons PSD-excluded; hexagon exterior 22752 -> 3704;',len(W),'five-edge path templates -> 0; F<=19')
if __name__=='__main__':main()
