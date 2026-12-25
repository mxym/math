from fcore import *
from functools import lru_cache
from collections import defaultdict


import warnings
warnings.filterwarnings('ignore')
P2=lambda S:sum(1<<j for j in S)
B=lambda a:[j for j in range(a.bit_length())if a>>j&1]
@lru_cache(maxsize=None)
def tr(o,inside):return min(tuple(sum(((inside[j]>>i)&1)<<s for s,i in enumerate(a))for j in a)for a in o)
def groups():
 cores=json.load(open('cores7.json'));resp={};stocks=defaultdict(set)
 for i,r in cores:
  ext,g,x,H,U,P,Q=build(*cases[i]);M=tuple(sorted(set((ext[j-16],x[j])for j in U[16:])))
  parts=[[j for j,z in enumerate(U[16:])if(ext[z-16],x[z])==m]for m in M]
  orders=tuple(sum(z,())for z in itertools.product(*(permutations(p)for p in parts)))
  k=P,Q,tuple(x[:16]),tuple((ext[U[j+16]-16],x[U[j+16]])for j in orders[0]),tr(orders,tuple(a>>16 for a in r[16:]))
  resp.setdefault(k,(i,r));stocks[k].add(tuple(sorted(ext[j-16]for j in range(16,99)if j not in U)))
 return [(v,sorted(stocks[k]))for k,v in resp.items()]
PAIR=list(combinations(range(26),2));pi={q:j for j,q in enumerate(PAIR)}
def cols(i,rr,stock):
 ext,g,x,H,U,P,Q=build(*cases[i]);H0=[j for j,a in enumerate(U)if x[a]];common=P2(j for j in H0 if j<16)
 bb=[0]+[1<<a|1<<b for a in H0 if x[U[a]]>0 for b in H0 if x[U[b]]<0]
 keys=sorted(set(itertools.chain.from_iterable(stock)));kidx={m:i for i,m in enumerate(keys)}
 pair=[2-(rr[a]>>b&1)-(rr[a]&rr[b]).bit_count()for a,b in PAIR];assert min(pair)>=0
 base=[14-m.bit_count()for m in rr]+pair+[73];out=[]
 for m in keys:
  for q in bb:
   if m&common!=q&common:continue
   z=m|q;zz=B(z)
   if any((rr[j]&z).bit_count()>2-(z>>j&1)for j in range(26)):continue
   pp=[pi[a,b]for a,b in combinations(zz,2)]
   if not all(pair[t]for t in pp):continue
   out.append(zz+[26+j for j in pp]+[351,352+kidx[m]])
 tar=[base+[s.count(k)for k in keys]for s in stock]
 return tar,out

if __name__=='__main__':
 gs=groups();cs=json.loads((Path(__file__).parent/'prices.json').read_text())
 assert len(gs)==len(cs)==8 and sum(len(s)for v,s in gs)==384
 assert len(json.load(open('cores7.json')))==1536
 num=0;nm=None
 for ((i,rr),stock),pc in zip(gs,cs):
  bs,columns=cols(i,rr,stock);num+=len(columns)
  assert len(pc)==1;I,p=pc[0];assert set(I)==set(range(len(bs)))
  h=[0]*len(bs[0]);assert len(set(j for j,x in p))==len(p)
  for j,x in p:
   assert 0<=j<len(h) and type(x)is int;h[j]=x
  assert all(sum(h[i]for i in c)>=0 for c in columns)
  margin=-max(sum(a*b for a,b in zip(h,r))for r in bs);assert margin>0;nm=margin if nm is None else min(nm,margin)
 print('PASS 014+022 and 016+020 disjunction: 8 exact 26-site core prices, 384 restored stocks,',num,'columns, min margin',nm)
