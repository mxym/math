from itertools import combinations,permutations,product
from functools import lru_cache
from collections import Counter,defaultdict
import json
from pathlib import Path
def ids(x,n):return [j for j in range(n)if x>>j&1]
per=list(permutations(range(6)))
pm=[tuple(sum((1<<p[i])for i in ids(m,6))for m in range(64))for p in per]
@lru_cache(None)
def canon(R):
 return min(tuple(sorted(t[z]for z in R))for t in pm)
def mask(row,ns):return sum(((row>>v)&1)<<j for j,v in enumerate(ns))
G=json.load(open('core18.json'));P=json.load(open('coreparts2.json'));D=json.load(open('o22-4.json'))
BC=defaultdict(set)
for g,*r in P:
 for p,n in zip(r[::2],r[1::2]):
  R=tuple(mask(G[g][v],ids(n^511,9))for v in ids(p^511,9))
  BC[canon(R)].add((g,p,n))
def gen22():
 for line in open('dense22.out'):
  z=list(map(int,line.split()));k=z.pop(0);A,S,T=z[:11],z[11:22],z[22:]
  yield(k,A,S,T)
def comp(k,A,i):
 q,p,m,_,_=D[k];n=[sum((z>>i&1)<<j for j,z in enumerate(q))for i in range(4)]
 U=[v|(1<<i)for i,v in enumerate(q)]+p;V=[v|(1<<i)for i,v in enumerate(n)]+m
 P=ids(sum((1<<x)for x,w in enumerate(U)if not w>>i&1),11);M=ids(sum((1<<x)for x,w in enumerate(V)if not w>>i&1),11)
 # true B = f-delta : its positive residue is M (delta-negative); negative residue P (delta-positive).
 R=tuple(sum((A[v]>>u&1)<<j for j,v in enumerate(P))for u in M)
 assert len(P)==len(M)==6
 return BC.get(canon(R),set()),P,M,R
def run():
 cnt=Counter();hot=[]
 for k,A,S,T in gen22():
  dd=[len(comp(k,A,i)[0])for i in range(4)];cnt[sum(x>0 for x in dd)]+=1
  if min(dd):hot.append([k,A,S,T,dd])
 print(len(BC),'real B unmarked patterns;',sorted(cnt.items()),'with four real complement patterns',len(hot))
 json.dump(hot,open('glue22hot.json','w'),separators=(',',':'))
if __name__=='__main__':run()
