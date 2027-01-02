"""Exact finite C8 coverage plus graphwide inventory. Run in this folder. Zhang, Yongxian."""
import base64,subprocess,itertools,json,zlib,os,tempfile,runpy,shutil
from pathlib import Path
from collections import Counter
import numpy as np
home=Path(__file__).resolve().parent
def small():
 ed=list(itertools.combinations(range(6),2))
 idx={p:i for i,p in enumerate(ed)};frames=[]
 for i,p in enumerate(ed):
  for j,q in enumerate(ed[:i]):
   if set(p)&set(q):continue
   bits=1<<i|1<<j;bad=sum(1<<idx[tuple(sorted((u,v)))]for u in p for v in q);frames.append((bits,bad))
 hist=Counter();sharp=Counter()
 for g in range(1<<15):
  valid=[p for p,d in frames if (g&p)==p and g&d==0];best=0
  def rec(i,used,n):
   nonlocal best
   best=max(best,n)
   for j in range(i,len(valid)):
    if not used&valid[j]:rec(j+1,used|valid[j],n+1)
  rec(0,0,0);hist[best]+=1
  if best==3:
   deg=[sum((g>>idx[tuple(sorted((u,v)))]&1)for u in range(6)if u!=v)for v in range(6)]
   assert deg==[2]*6
   triangles=sum(all(g>>idx[e]&1 for e in itertools.combinations(t,2))for t in itertools.combinations(range(6),3));sharp[triangles]+=1
 assert hist=={0:19258,1:11940,2:1500,3:70} and sharp=={0:60,2:10}
 return list(sorted(hist.items()))
def branch(tw,ix,src,r,mo,caps,prep,prices):
 i,j=r;m=mo['core'](tw,src[i][1:],src[j][1:])
 z=np.array([1]*8+[-1]*8+[1]*6+[-1]*6)
 res=caps(m,z)
 if any(v[0]=='cannot' for v in res):return 'common cap',0,0,0
 if len(set(v[1]for v in res))==4:
  assert len(res)==4
  # Explicit cap swap, opposite edges alternate, all 8 folds are distinct forced independent-positive 339s of type g3.
  pools={};folds=set()
  for _,t,S,s in res:
   *root,a=S;pools.setdefault(s,[]).append((a,t,set(root)))
   for edge in (root[:2],root[2:]):
    E=np.zeros(28,dtype=np.int64);E[edge]=1;y=3*E-m@E-s*z;P=(y==1).astype(int);assert sum(P)==7
    G=3*P-m@P-2*y
    v=G.copy();v[t]-=3;v+=m[t]
    gs=(v==1)
    # Four named G-zeros in N(t) are precisely the endpoints of two disjoint positive edges in G-d_t.
    J=np.flatnonzero((G==0)&(m[t]>0));assert len(J)==4 and G[t]==1 and all(gs[J]) and all(m[np.ix_(J,J)].sum(axis=1)==1)
    # old coordinates certify distinctness even if the other G positives lie outside the 28.
    folds.add(tuple(G))
  assert len(folds)==8
  for s,rr in pools.items():
   assert len(rr)==2 and rr[0][0]==rr[1][1] and rr[0][1]==rr[1][0] and not(rr[0][2]&rr[1][2])
   for a,t,R in rr:
    ed=sorted(u//2%4 for u in R if u%2==0);assert (ed[1]-ed[0])%4==2
  for a,t,R in pools[1]:
   for c,d,T in pools[-1]:
    S=sorted(R|T|{a,c});assert len(S)==10 and m[np.ix_(S,S)].sum()==32
  return 'four reciprocal pivots',0,0,0
 key='%d:%d'%(tw,ix);price=prices.pop(key);res=prep(tw,i,j,src)
 if res is None:assert price==['direct'];return 'physical fold',0,0,0
 A,B=res;typ,cols,gap,terms=price
 assert typ=='sep' and cols==A.shape[1] and list(sorted({k for k,c in terms}))==[k for k,c in terms]
 Y=np.zeros(len(B),dtype=np.int64)
 for k,c in terms:assert c and abs(c)<100000 and 0<=k<len(B);Y[k]=c
 assert np.max(abs(A))<=1 and np.max(abs(B))<100 and len(Y)<1000 # all dot products < 10^10
 assert (Y@A).max(initial=0)<=0 and int(Y@B)==gap and gap>=1
 return 'integer separator',cols,len(terms),gap
def main():
 smallhist=small();prices=json.loads(zlib.decompress(base64.b64decode((home/'prices.b64').read_text())))
 total=Counter();col=term=0;gap=10**9
 with tempfile.TemporaryDirectory() as tmp:
  os.chdir(tmp)
  for n in ('decks.cpp','columns.py','orbits.py','caps.py'):shutil.copy(home/n,n)
  subprocess.run(['g++','-O2','-std=c++17','decks.cpp','-o','decks'],check=True)
  mo=runpy.run_path('orbits.py');prep=runpy.run_path('columns.py')['prep'];cap=runpy.run_path('caps.py')['tests']
  for tw in (0,1):
   proc=subprocess.run(['./decks',str(tw),'list'],capture_output=True,text=True,check=True)
   assert list(map(int,proc.stderr.split()))==([1,0,12,16,66]if not tw else [0,0,8,0,74])
   Path('decks4%d'%tw).write_text(proc.stdout)
   src,rr,grp=mo['universe'](tw);assert len(rr)==(428 if not tw else 380)
   for ix,r in enumerate(sorted(rr)):
    typ,cc,ct,d=branch(tw,ix,src,r,mo,cap,prep,prices);total[typ]+=1;col+=cc;term+=ct
    if d:gap=min(gap,d)
   print('twist',tw,'orbits',len(rr),flush=True)
  os.chdir(home)
 assert not prices and total['common cap']==686 and total['four reciprocal pivots']==14 and sum(total.values())==808
 print('PASS',dict(total),'columns',col,'terms',term,'gap',gap,'graphs',smallhist,flush=True)
if __name__=='__main__':main()

