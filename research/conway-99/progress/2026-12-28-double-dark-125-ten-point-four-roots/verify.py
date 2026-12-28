from pathlib import Path
from itertools import permutations
from functools import lru_cache
from collections import Counter
import runpy,argparse
D=Path(__file__).resolve().parent
def dig(H,p,q,sw):
 A=range(5,10)if sw else range(5);B=range(5)if sw else range(5,10);a,b=(q,p)if sw else(p,q);ans=(32,32,32,32,32)
 for perm in permutations([v for v in A if v!=a]):
  seq=(a,)+perm;col=lambda j:sum((H[u]>>j&1)<<i for i,u in enumerate(seq))
  code=(col(b),*sorted(col(v)for v in B if v!=b))
  ans=min(ans,code)
 return ans
@lru_cache(None)
def label(H,p,q):
 return min(dig(H,p,q,False),dig(H,p,q,True))
def run(native):
 G=runpy.run_path(str(native));S=runpy.run_path(str(D/'four_darks.py'));S['init'](G);X=runpy.run_path(str(D/'four_tips.py'));X['init'](G);A=G['A'];sg=[1]*8+[-1]*8;keys=set()
 for p,q in G['orbs']:
  for b in G['boards'](p,q,(1,)):
   dk=[i for i,t in enumerate(b)if t in(7,8)]
   if len(dk)==2 and sorted(sg[j]for j in dk)==[-1,1] and all(G['zz'][b[j]]==2*sg[j]for j in dk) and A[dk[0]]>>dk[1]&1:keys.add(''.join(map(str,b)))
 assert sorted(keys)==['0659796918394399','0697959638193499','0967599639381499'];allH=set();n=n0=0;table={}
 for k in sorted(keys):
  b=list(map(int,k));p,q=b.index(0),b.index(1);base=S['dark'](b,3);assert len(base)==len(set(tuple(H)for H,B in base))==36
  loc=0
  for H,B in base:
   assert tuple(B)==tuple(b)+(7,7,8,8)
   _,_,points=X['one'](k,H);n0+=1
   for h in points:
    bt=tuple(B)+(3,3,6,6);sc=X['scores'](bt,h);u=[p]+[i for i,(_,d,e)in enumerate(sc)if i!=p and d==1 and e==-1];v=[q]+[i for i,(_,d,e)in enumerate(sc)if i!=q and d==-1 and e==1];assert len(u)==len(v)==5
    seq=u+v;g=tuple(sum((h[o]>>t&1)<<j for j,t in enumerate(seq))for o in seq)
    assert all(not(m&31)for m in g[:5])and all(not(m>>5)for m in g[5:]);allH.add(g);n+=1;loc+=1
  table[k]=loc;print(k,len(base),loc,flush=True)
 roots={label(H,0,5)for H in allH};dist=Counter()
 for H in allH:
  opts=[(i,j)for i in range(5)for j in range(5,10)if H[i]>>j&1 and (H[i]>>5).bit_count()==(H[j]&31).bit_count()==3 and label(H,i,j)in roots]
  assert(0,5)in opts;dist[len(opts)]+=1
 assert (n0,n,len(allH),len(roots))==(108,726,64,20) and dist=={1:30,2:25,3:6,4:3};print('PASS e7=1, actual 125 pair has at most four original paid edges;',dict(sorted(dist.items())))
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--native',type=Path,default=D.parent/'2026-12-28-single121-occupied-dark-026-125-invoice'/'native.py');run(p.parse_args().native)
