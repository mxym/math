"""Recreate complete O and I-matching domains, two exact projectors, and every outside test from source."""
from pathlib import Path
from itertools import islice,product,permutations,chain
from fractions import Fraction
from math import lcm
import os,re,subprocess,sys,tempfile
import numpy as np
from parents import parents
from population import board

HERE=Path(__file__).resolve().parent
FROZEN=(32,1043)
# e(I)=0,1,2 counts of distinct O edge/sign representatives, obtained within the replay;
# these are starting sizes only, not counts of realizable graphs.
COUNTS={
 32:(997, 1561, 368),
 37:(3378, 7263, 2350),
 90:(3378, 7263, 2350),
 268:(2743, 4209, 867),
 403:(4820, 6704, 1022),
 486:(3232, 5982, 1568),
 784:(3378, 7263, 2350),
 792:(2639, 4989, 1292),
 866:(1820, 2284, 370),
 1043:(3343, 4268, 800),
 1938:(12511, 19031, 4116),
 1940:(4791, 8121, 1947),
 1978:(7960, 14509, 4035),
 2047:(6099, 11275, 3491),
 2049:(15712, 27361, 7280),
 3837:(7573, 15717, 5251),
}
def text(v): return ' '.join(map(str,v))+'\n'
def neg(a):return sum(1<<i for i,h in enumerate(a) if h<0)
def gram(ss,g,I,edges):
 nI=len(I);A=np.zeros((nI,nI),int)
 for a,b in edges:A[4+a,4+b]=A[4+b,4+a]=1
 qs=np.array([1]*4+[2]*4+[1]*nI);V=7*ss[I,:].T+2*qs[:8,None]
 H=9*np.block([[g,V],[V.T,21*np.eye(nI,dtype=int)+2-7*A]])-11*np.outer(qs,qs)
 K=np.zeros((4+nI,4+nI),int);K[:4,:4]=(ss[:4,:4]==-1);K[:4,4:]=(ss[I,:4]==-1).T;K[4:,:4]=K[:4,4:].T;K[4:,4:]=A
 T=44*np.eye(len(K),dtype=int)+11*K-2;out=[]
 for B in (H,T):
  n=len(B);Z=[[Fraction(int(v))for v in rr] for rr in B];left=set(range(n));piv=[]
  while left:
   if any(Z[h][h]<0 or (not Z[h][h]and any(Z[h][j] for j in left)) for h in left):return None
   i=next((h for h in sorted(left) if Z[h][h]>0),None)
   if i is None:break
   piv.append(i);left.remove(i);c=[z[i]for z in Z];q=c[i]
   for j in left:
    for k in left:Z[j][k]-=c[j]*c[k]/q
  # Use only strictly positive principal directions. Ignoring any remaining null
  # equations weakens the test; the embedded generalized inverse obeys BUB=D B.
  m=len(piv);b=[[Fraction(int(B[i,j]))for j in piv]+[Fraction(int(p==k))for k in range(m)]for p,i in enumerate(piv)]
  for i in range(m):
   q=b[i][i];assert q>0;b[i]=[v/q for v in b[i]]
   for k in range(m):
    if k!=i and(v:=b[k][i]):b[k]=[u-v*w for u,w in zip(b[k],b[i])]
  D=lcm(*(z.denominator for rr in b for z in rr[m:]));U=np.zeros((n,n),dtype=object)
  for a,i in enumerate(piv):
   for c,j in enumerate(piv):U[i,j]=int(D*b[a][m+c])
  B=B.astype(object);assert np.array_equal((B@U)@B,D*B)
  assert n<=28 and 0<D<10**11 and max(map(abs,U.flat))<10**10
  out.append(text([n,n,D,*range(n),*U.ravel(),*[D*int(i==j) for i in range(n)for j in range(n)]]))
 return ''.join(out)
def matchings(ss,sites,I,eb):
 from itertools import combinations
 from collections import Counter
 II=I[4:];C=[neg(ss[x,:4])for x in II];M=[neg(ss[x,4:])for x in II]
 opts=[]
 for a,b in combinations(range(16),2):
  mm=M[a]&M[b]
  if not eb[sites[II[a]],sites[II[b]]]&2 or C[a]&C[b] or mm and(not C[a]or not C[b]or ((C[a]|C[b])&mm)):continue
  opts.append((a,b))
 mats={}
 for edges in chain([()],((p,)for p in opts),combinations(opts,2)):
  if len(set(chain.from_iterable(edges)))!=2*len(edges):continue
  key=tuple(sorted(tuple(sorted((sites[II[a]],sites[II[b]])))for a,b in edges));mats.setdefault(key,edges)
 return list(mats.values())
def build(d):
 for n in ('third','ocorr4','roster','solver'):
  subprocess.run(['g++','-O3','-std=c++17',str(HERE/(n+'.cc')),'-o',str(d/n),*(['-lgmpxx','-lgmp']if n=='solver' else [])],check=True)
def run(d,j,rr,assert_zero):
 S,N,G=board(rr);s=np.asarray(S);n=np.asarray(N);g=np.asarray(G);l=len(n)
 def call(k,data,*args):
  return subprocess.run([str(d/k),*map(str,args)],input=data,text=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE,check=True)
 o=call('third',text([l,*g.ravel(),*np.c_[n,s].ravel()])).stdout.split();assert o[0]=='LIVE' and len(o[2])==l*(l+1)//2
 eb=np.zeros((l,l),int);eb[np.tril_indices(l)]=list(map(int,o[2]));eb+=np.tril(eb,-1).T
 sites=np.repeat(range(l),n);ss=s[sites];ww=ss[:,4:].sum(1)-ss[:,:4].sum(1);O=np.flatnonzero(ww%2);t=sum(ww[O]==1);assert len(O)==10 and t==3
 flo=text([l,*(v for k in range(l)for v in [n[k],neg(s[k,:4]),neg(s[k,4:]),0]),*eb[np.ix_(sites,sites)].ravel()])
 reg=d/f'i-{j}.txt';reg.write_text(call('roster',flo,1).stdout);ext=d/f'o-{j}.txt';ext.write_text(call('roster',flo,0).stdout);inv=d/f'inv-{j}.txt';I=np.flatnonzero(ww==-2);assert list(I[:4])==list(range(4,8))and len(I)==20
 ix=sites[O];tdata=text([*(v for k in O for v in [neg(ss[k,:4]),0,ww[k],neg(ss[k,4:])]),*eb[np.ix_(ix,ix)].ravel()])
 out=call('ocorr4',tdata);ps={k for k,i in enumerate(O)if ww[i]==1};pairs=[(i,k)for i in range(10)for k in range(i)];eq={};[eq.setdefault(a,[]).append(k)for k,a in enumerate(ix)]
 maps=[dict(zip(sum(eq.values(),[]),sum((list(a)for a in p),[])))for p in product(*[permutations(t)for t in eq.values()])]
 pre=[[pairs.index(tuple(sorted((p[a],p[b]),reverse=True)))for a,b in pairs]for p in maps];words=[[],[],[]]
 for line in out.stdout.splitlines():
  _,wd=map(int,line.split());es=[k for k in range(45)if wd>>k&1];e=len(es);cr=sum((pairs[k][0] in ps)!=(pairs[k][1] in ps)for k in es)
  k2=4*t-10+e//2-cr
  if k2 not in (0,2,4):continue
  if wd==min(sum(1<<pm[k]for k in es) for pm in pre):words[k2//2].append(wd)
 assert tuple(map(len,words))==COUNTS[j];assert all(len(set(x))==len(x)for x in words)
 mats=matchings(ss,sites,I,eb);tot=[0,0,0];print(j,'O domain',COUNTS[j],'I orbits',len(mats),flush=True)
 for k,edges in enumerate(mats):
  W=sorted(words[len(edges)])
  if not W:continue
  H=gram(ss,g,I,edges)
  if H is None:tot[0]+=len(W);print(j,k,edges,'fixed negative Gram',len(W),flush=True);continue
  inv.write_text(H);sol=call('solver',flo+text([len(edges),*chain.from_iterable(edges),len(W),*W]),reg,2000000,ext,inv)
  print(j,k,edges,sol.stderr.strip(),flush=True)
  if sol.stdout:print(j,k,'unresolved rows or budgets',len(sol.stdout.splitlines()),sol.stdout[:250],flush=True)
  m=re.search(r'([0-9]+) exact impossible / ([0-9]+) extends / ([0-9]+) budget',sol.stderr);assert m;z=tuple(map(int,m.groups()));assert sum(z)==len(W)
  if assert_zero:assert z==(len(W),0,0)and not sol.stdout
  tot=[a+b for a,b in zip(tot,z)]
 return tot
def main():
 args=list(map(int,sys.argv[1:])) or list(FROZEN);assert all(j in COUNTS for j in args)
 PP={j:r for j,r in enumerate(islice(parents(3),max(args)+1))if j in args};assert set(args)==set(PP)
 with tempfile.TemporaryDirectory() as tmp:
  d=Path(tmp);build(d);tot=[0]*3
  for j in args:
   res=run(d,j,PP[j],j in FROZEN);tot=[a+b for a,b in zip(tot,res)]
  print('END',*args,'O:',*tot,flush=True)
if __name__=='__main__':main()
