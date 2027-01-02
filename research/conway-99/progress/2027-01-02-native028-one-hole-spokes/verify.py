"""Exhaust the remaining regular non-grid four-matching class, without an LP solver."""
from pathlib import Path
import os,tempfile,subprocess,runpy,hashlib,json,shutil,itertools
import numpy as np
from collections import Counter
here=Path(__file__).resolve().parent
up=next(p for p in (here.parent/'2027-01-02-native028-four-pivot-cycles',here.parent/'ready-028-c8-four-pivots') if p.is_dir()) if not os.environ.get('UPSTREAM') else Path(os.environ['UPSTREAM']).resolve()
sha={'orbits.py':'56d5cf9efd0313267e3c87b3910fffdd220048dd0453f889f9c4b913b6feda44','columns.py':'f2cca5f35af6a6f95f875ea063ccc0047101fca09ff8b0c886b67e72a4a65f3f','decks.cpp':'08425a390cf26c1cedf91495ad2f6e30d19dbbd0055d9e80a61bf75ca8f2c73a','caps.py':'622b202b3a96ca77f71f573bc87f8636fcf443306b6be9f3ebe0639f7acac50e'}
def blocks():
 P=list(itertools.permutations(range(4)));c=Counter()
 for total in (16,18):
  rs=[r for r in itertools.product(range(3),repeat=4)if 1<=r.count(0)<=2 and (sum(r)==4 if total==16 else 1 not in r and sum(r) in(4,6))]
  out=set()
  for L in itertools.combinations_with_replacement(rs,4):
   if sum(map(sum,L))!=total or sum(r.count(0)==2 for r in L)<3:continue
   C=list(zip(*L))
   if any(r not in rs for r in C):continue
   out.add(min(tuple(sorted(tuple(r[k]for k in p) for r in L))for p in P))
  for L in sorted(out):
   A=[{4+j for j in range(4)if not r[j]}for r in L]+[{i for i in range(4)if not L[i][j]}for j in range(4)]
   v=set(range(8));parts=[]
   while v:
    q={v.pop()};vis=set(q)
    while q:q=(set.union(*(A[x]for x in q))&v)-vis;vis|=q
    v-=vis;parts.append((len(vis),sum(len(A[x])for x in vis)//2))
   c[(total,tuple(sorted(parts)))]+=1
 assert len(c)==5 and all(n==1 for n in c.values())
 return dict(c)
def main():
 b=blocks();stats=Counter();cc=ct=0;mg=10**6
 prices=json.loads((here/'prices.json').read_text())
 with tempfile.TemporaryDirectory()as tmp:
  os.chdir(tmp)
  for n,h in sha.items():
   assert hashlib.sha256((up/n).read_bytes()).hexdigest()==h;shutil.copyfile(up/n,n)
  subprocess.run(['g++','-std=c++17','-O2','decks.cpp','-o','decks'],check=True)
  O=runpy.run_path('orbits.py');P=runpy.run_path('columns.py')['prep'];C=runpy.run_path('caps.py')['tests']
  z=np.array([1]*8+[-1]*8+[1]*6+[-1]*6)
  for tw,nr in enumerate((28,0)):
   run=subprocess.run(['./decks',str(tw),'list'],text=True,capture_output=True,check=True)
   Path('decks4'+str(tw)).write_text(run.stdout)
   src,_,T=O['universe'](tw)
   rr=sorted({min((p[i],q[j])for p,q in T)for i,x in enumerate(src)if x[0]==3 for j,y in enumerate(src)if y[0]in(2,3)})
   assert len(rr)==nr
   for ix,(i,j) in enumerate(rr):
    m=O['core'](tw,src[i][1:],src[j][1:]);r=prices[ix]
    if any(t[0]=='cannot'for t in C(m,z)):assert r==['commoncap'];stats['cap']+=1;continue
    v=P(tw,i,j,src)
    if v is None:assert r==['fold'];stats['fold']+=1;continue
    assert r[0]=='sep';A,B=v;y=np.zeros(len(B),dtype=np.int64)
    assert len(B)<1000 and np.max(abs(B))<100 and np.max(abs(A))<=1
    for k,c in r[1]:assert 0<=k<len(B) and y[k]==0 and 0<abs(c)<100000;y[k]=c
    assert np.max(y@A,initial=0)<=0 and y@B>0
    cc+=A.shape[1];ct+=len(r[1]);mg=min(mg,int(y@B));stats['integer']+=1
  os.chdir(here)
 assert len(prices)==28 and stats=={'fold':24,'integer':4}
 print('PASS five macrographs:',b,'C8 extension:',dict(stats),'external columns',cc,'price terms',ct,'min gap',mg)
if __name__=='__main__':main()
