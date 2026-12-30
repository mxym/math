"""Recreate complete O domains with actual outside vertices, two exact projectors, and every outside test from source."""
from pathlib import Path
from itertools import islice,product,permutations,chain
from fractions import Fraction
from math import lcm
import os,re,subprocess,sys,tempfile
import numpy as np
from parents import parents
from population import board

HERE=Path(__file__).resolve().parent
COUNTS={357:1460,405:4568,568:3429,609:664,2481:2742,2809:3739,4039:2313}
FROZEN=(357,)
def text(v): return ' '.join(map(str,v))+'\n'
def neg(a):return sum(1<<i for i,h in enumerate(a) if h<0)
def genmatrix(s,g):
 w=s[:,4:].sum(axis=1)-s[:,:4].sum(axis=1);I=np.flatnonzero(w==-2);assert list(I[:4])==list(range(4,8))and len(I)==19
 qs=np.array([1]*4+[2]*4+[1]*19);adj=s[I,:4].T
 W=7*s[I,:].T+2*qs[:8,None]
 H=9*np.block([[g,W],[W.T,21*np.eye(19,dtype=int)+2]])-11*np.outer(qs,qs)
 A=np.zeros((23,23),int);A[:4,:4]=(s[:4,:4]==-1);A[:4,4:]=(adj==-1);A[4:,:4]=A[:4,4:].T
 T=44*np.eye(23,dtype=int)+11*A-2
 def make(B):
  n=len(B);b=[[Fraction(int(x))for x in rr]+[Fraction(int(k==i))for k in range(n)]for i,rr in enumerate(B)]
  for i in range(n):
   x=b[i][i];assert x>0
   b[i]=[v/x for v in b[i]]
   for k in range(n):
    if i!=k and (q:=b[k][i]):b[k]=[u-q*v for u,v in zip(b[k],b[i])]
  inv=[rr[n:] for rr in b];D=lcm(*(v.denominator for rr in inv for v in rr));U=[[int(D*v)for v in rr]for rr in inv];DId=[[D*int(i==j)for j in range(n)]for i in range(n)]
  assert [[sum(int(B[i,k])*U[k][j]for k in range(n))for j in range(n)]for i in range(n)]==DId
  assert n<=27 and 0<D<10**10 and max(abs(v)for rr in U for v in rr)<10**9
  return text([n,n,D,*range(n),*chain.from_iterable(U),*chain.from_iterable(DId)])
 return make(H)+make(T)
def build(d):
 for n in ('third','ocorr4','roster','solver'):
  subprocess.run(['g++','-O3','-std=c++17',str(HERE/(n+'.cc')),'-o',str(d/n),*(['-lgmpxx','-lgmp']if n=='solver' else [])],check=True)
def run(d,j,rr,assert_zero):
 S,N,G=board(rr);s=np.asarray(S);n=np.asarray(N);g=np.asarray(G);l=len(n)
 def call(k,data,*args):
  return subprocess.run([str(d/k),*map(str,args)],input=data,text=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE,check=True)
 o=call('third',text([l,*g.ravel(),*np.c_[n,s].ravel()])).stdout.split();assert o[0]=='LIVE' and len(o[2])==l*(l+1)//2
 eb=np.zeros((l,l),int);eb[np.tril_indices(l)]=list(map(int,o[2]));eb+=np.tril(eb,-1).T
 sites=np.repeat(range(l),n);ss=s[sites];ww=ss[:,4:].sum(1)-ss[:,:4].sum(1);O=np.flatnonzero(ww%2);t=sum(ww[O]==1);assert len(O)==10 and t==2
 flo=text([l,*(v for k in range(l)for v in [n[k],neg(s[k,:4]),neg(s[k,4:]),0]),*eb[np.ix_(sites,sites)].ravel()])
 reg=d/f'i-{j}.txt';reg.write_text(call('roster',flo,1).stdout);ext=d/f'o-{j}.txt';ext.write_text(call('roster',flo,0).stdout);inv=d/f'inv-{j}.txt';inv.write_text(genmatrix(ss,g))
 ix=sites[O];tdata=text([*(v for k in O for v in [neg(ss[k,:4]),0,ww[k],neg(ss[k,4:])]),*eb[np.ix_(ix,ix)].ravel()])
 out=call('ocorr4',tdata);ps={k for k,i in enumerate(O)if ww[i]==1};pairs=[(i,k)for i in range(10)for k in range(i)];eq={};[eq.setdefault(a,[]).append(k)for k,a in enumerate(ix)]
 maps=[dict(zip(sum(eq.values(),[]),sum((list(a)for a in p),[])))for p in product(*[permutations(t)for t in eq.values()])]
 pre=[[pairs.index(tuple(sorted((p[a],p[b]),reverse=True)))for a,b in pairs]for p in maps];words=[]
 for line in out.stdout.splitlines():
  _,wd=map(int,line.split());es=[k for k in range(45)if wd>>k&1];e=len(es);cr=sum((pairs[k][0] in ps)!=(pairs[k][1] in ps)for k in es)
  if 4*t-10+e//2-cr:continue
  if wd==min(sum(1<<pm[k]for k in es) for pm in pre):words.append(wd)
 assert len(set(words))==len(words)==COUNTS[j];print(j,'O domain',len(words),flush=True)
 sol=call('solver',flo+text([len(words),*sorted(words)]),reg,1000000,ext,inv)
 print(j,sol.stderr.strip(),flush=True)
 if sol.stdout:print(j,'unresolved rows or budgets',len(sol.stdout.splitlines()),sol.stdout[:250],flush=True)
 m=re.search(r'(\d+) exact impossible / (\d+) extends / (\d+) budget',sol.stderr);assert m;z=tuple(map(int,m.groups()));assert sum(z)==len(words)
 if assert_zero:assert z==(len(words),0,0)and not sol.stdout
 return z
def main():
 args=list(map(int,sys.argv[1:])) or list(FROZEN);assert all(j in COUNTS for j in args)
 PP={j:r for j,r in enumerate(islice(parents(2),max(args)+1))if j in args};assert set(args)==set(PP)
 with tempfile.TemporaryDirectory() as tmp:
  d=Path(tmp);build(d);tot=[0]*3
  for j in args:
   res=run(d,j,PP[j],j in FROZEN);tot=[a+b for a,b in zip(tot,res)]
  print('END',*args,'O:',*tot,flush=True)
if __name__=='__main__':main()
