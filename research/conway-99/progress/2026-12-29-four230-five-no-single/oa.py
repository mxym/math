"""Direct integer marginal splitting, independent of the discovery Walsh generator."""
from itertools import product
from collections import defaultdict
def parity(x):return 1-2*(x.bit_count()%2)
def tables(p,k,upper):
 # split k bits into plus and minus at bit k; need all old one-bit halves of 9 inside new half
 n=len(p);u=n//2
 def half(off):
  choices=[range(max(0,p[s]-upper),min(upper,p[s])+1) for s in range(off,off+u)]
  H=defaultdict(list)
  for xs in product(*choices):
   su=sum(xs)
   if su>18:continue
   key=(su,)+tuple(sum(x for k0,x in enumerate(xs)if ((k0+off)>>i)&1)for i in range(k))
   H[key].append(xs)
  return H
 L,H=half(0),half(u);goal=(18,)+(9,)*k
 for w,ls in L.items():
  for a,b in product(ls,H.get(tuple(v-x for v,x in zip(goal,w)),())):
   x=a+b;yield x+tuple(m-r for m,r in zip(p,x))
def bases():
 S=set()
 for u in range(10): # (+++) cell, every two-bit pattern has size nine
  p=tuple(u if s.bit_count()%2==0 else 9-u for s in range(8))
  for q in tables(p,3,6):
   vals=[sum(n*parity(s&(15^(1<<i))) for s,n in enumerate(q)) for i in range(4)]
   if vals==sorted(vals) and min(vals)>0:S.add(q)
 return sorted(S)
def census():
 ss=set();M=bases();assert len(M)==15
 for p in M:
  for n in tables(p,4,3):
   assert sum(n)==36
   ss.add(''.join(map(str,n)))
 assert len(ss)==56030
 return sorted(ss)
if __name__=='__main__':
 import sys,hashlib
 s=''.join(x+'\n'for x in census())
 if len(sys.argv)>1:open(sys.argv[1],'w').write(s)
 print('PASS 15 four-bit tables; 56030 five-bit populations;',hashlib.sha256(s.encode()).hexdigest())
