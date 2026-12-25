from pathlib import Path
from collections import Counter,defaultdict
import json
here=Path.cwd()
deck=[53,77,83,106,154,166,169,212];A=[t<<8 for t in deck]+[sum(((r>>i)&1)<<j for j,r in enumerate(deck))for i in range(8)]
charts=[list(map(int,l.split()))for l in (here/'charts.txt').read_text().splitlines()]
ixm={i:(p,n)for i,p,n in [list(map(int,s.split()))for s in (here/'splits.txt').read_text().splitlines()]}
bb=lambda p:[j for j in range(16)if p>>j&1]
def data(idx,bag):
 P,Q,*gg=charts[idx];mc=gg[:16];ext=[0]*11+list(bag)
 col=[*mc,*[(p&Q).bit_count()-(p&P).bit_count()for p in ext]]
 xp,xn=ixm[idx];x=[0]*99
 for sign,k in [(1,xp),(-1,xn)]:
  h=[i for i,v in enumerate(mc)if v==sign]+sorted([i for i in range(16,99)if col[i]==sign],key=lambda i:ext[i-16])
  assert len(h)==18
  for j,i in enumerate(h):
   if k>>j&1:x[i]=sign
 y=[u-v for u,v in zip(col,x)]
 for f in [x,y]:assert sum(t*t for t in f)==18 and sum(f)==0
 return P,Q,ext,x,y

from collections import defaultdict,Counter
from itertools import combinations,permutations,product
from functools import lru_cache
import importlib.util, sys, gzip,base64
src=Path(sys.argv[1]).resolve()/'twin.py'
spec=importlib.util.spec_from_file_location('twin018',src);tw=importlib.util.module_from_spec(spec);spec.loader.exec_module(tw)
P2=lambda X:sum(1<<x for x in X)
@lru_cache(maxsize=None)
def trans(orders,inside):return min(tuple(sum(((inside[j]>>i)&1)<<s for s,i in enumerate(o))for j in o)for o in orders)
def groups():
 rs=json.loads((here/'full.json').read_text());res={};stock=defaultdict(set);tried=Counter();mats=Counter()
 assert len(rs)==240
 for num,(idx,bag) in enumerate(rs):
  P,Q,ext,x,y=data(idx,bag);assert len(set(bb(P|Q)))==4
  assert [sum(x[j]!=0 for j in bb(z))for z in (P,Q)]==[1,1]
  h,U,out,prev,ch=tw.produce((P,Q,ext,x,y),None)
  assert len(U)==28 and len(prev)==640
  cut=sum((ext[v-16]&~(P|Q)).bit_count() for v in U[16:]);tried[cut]+=1;mats[cut]+=len(ch)
  assert cut in (8,12,16)
  # The 71 external sites must satisfy this universal lower bound; see proof.
  if cut==16:
   assert 11-5*cut//4 < cut-24;continue
  htuple=tuple(h[:16]);groupnames=sorted(set((ext[v-16],h[v])for v in U[16:]))
  gr=[[j for j in range(12) if(ext[U[16+j]-16],h[U[16+j]])==g]for g in groupnames]
  orders=tuple(sum(z,())for z in product(*(permutations(group)for group in gr)))
  desc=(P,Q,htuple,tuple((ext[U[16+j]-16],h[U[16+j]])for j in orders[0]))
  ex=tuple(sorted(q for q,n in out.items() for _ in range(n)));assert len(ex)==71
  for rr in ch:
   key=desc,trans(orders,tuple(w>>16 for w in rr[16:]))
   res.setdefault(key,(P|Q,[j for j,v in enumerate(U) if h[v]],[h[v]for v in U],rr,cut))
   stock[key].add(ex)
 assert tried=={8:112,12:62,16:66} and mats=={8:71680,12:1128,16:158}
 groups=[(v,sorted(stock[k]))for k,v in res.items()]
 assert len(groups)==648 and sum(len(g)for v,g in groups)==19048
 print('full charts',tried,'labeled 28 boards',mats,'canonical cores',len(groups),'unmerged exterior stocks',sum(len(g)for v,g in groups),flush=True)
 return groups
PAIR=list(combinations(range(28),2));pidx={e:i for i,e in enumerate(PAIR)}
def poss(rr,S0):
 cm=P2(S0[0]+S0[1]);pp=[0]+[1<<a|1<<b for a in S0[0]for b in S0[1]]
 t2=[[(j,k)for j,k in combinations(side,2)if (rr[j]&rr[k]&cm).bit_count()==1]for side in S0]
 assert all(len(els)==8 for els in t2)
 for l in t2[0]:
  for r in t2[1]:
   mm=P2(l+r)
   if all((rr[k]&mm).bit_count()<=1 for k in l+r):pp.append(mm)
 return pp
def check(one,stocks,cert):
 C,H,h,rr,cut=one
 key=sorted(set(q for s in stocks for q in s));ki={m:i for i,m in enumerate(key)}
 aa=poss(rr,[list(range(8)),list(range(8,16))])
 bb1=poss(rr,[[j for j in H if h[j]==sg]for sg in (1,-1)])
 pair=[2-(rr[a]>>b&1)-(rr[a]&rr[b]).bit_count()for a,b in PAIR];assert min(pair)>=0
 dd=[14-r.bit_count()for r in rr];base=dd+pair+[71];cols=[]
 for m in aa:
  if m not in ki:continue
  for q in bb1:
   if m&C!=q&C:continue
   z=m|q;zz=tw.B(z)
   if any((rr[j]&z).bit_count()>2-(z>>j&1)for j in range(28)):continue
   pp=[pidx[a,b]for a,b in combinations(zz,2)]
   if any(not pair[t]for t in pp):continue
   cols.append(zz+[28+j for j in pp]+[406,407+ki[m]])
 rhs=[]
 for stock in stocks:
  ss=Counter(stock);rhs.append(base+[ss[q]for q in key])
 covered=set();margins=[]
 for I,lp in cert:
  assert I and all(0<=i<len(rhs) for i in I)
  v=[0]*(407+len(key));assert len(set(i for i,b in lp))==len(lp)
  for j,t in lp:
   assert 0<=j<len(v) and type(t)is int
   v[j]=t
  assert all(sum(v[j]for j in cc)>=0 for cc in cols)
  for i in I:
   b=rhs[i];margin=-sum(a*d for a,d in zip(v,b));assert margin>0
   margins.append(margin);covered.add(i)
 assert len(covered)==len(stocks)
 return len(cols),len(cert),min(margins)
if __name__=='__main__':
 gs=groups();cs=json.loads(gzip.decompress(base64.b64decode((Path(__file__).parent/'prices.b64').read_text())))
 assert len(gs)==len(cs);total=0;nprices=0;margin=None
 for n,((g,ss),pr)in enumerate(zip(gs,cs)):
  cc,pc,m=check(g,ss,pr);total+=cc;nprices+=pc;margin=m if margin is None else min(margin,m)
  if n%80==79:print('checked',n+1,total,nprices,flush=True)
 assert nprices==710 and margin>=1
 print('PASS all green36/low-sum collisions excluded: 648 true cores, 19048 fixed exterior stocks,',nprices,'strict prices,',total,'physical columns, min margin',margin)
