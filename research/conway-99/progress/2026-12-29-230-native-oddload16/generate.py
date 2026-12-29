from itertools import product,permutations
from collections import Counter,defaultdict
from pathlib import Path
from time import monotonic
import sys
def subs(a,caps):
 n=len(a);half=n//2;b=n.bit_length()-1
 def side(st):
  D=defaultdict(list);ids=range(st,st+half)
  for row in product(*(range(max(0,a[k]-caps[k]),min(a[k],caps[k+n])+1)for k in ids)):
   f=(sum(row),)+tuple(sum(x*((k>>i)&1)for k,x in zip(ids,row))for i in range(b));D[f].append(row)
  return D
 L=side(0);H=side(half)
 for k,rows in L.items():
  for h0,h1 in product(rows,H.get(tuple(i-j for i,j in zip((8,)+(4,)*b,k)),())):
   v=h0+h1;yield tuple(t-u for t,u in zip(a,v))+v
def all_oa(n):
 c4=[n[i]+n[i+16]for i in range(16)]
 c3=[c4[i]+c4[i+8]for i in range(8)]
 for t in range(5):
  a=[(4-t,t,4-t,t)[s.bit_count()] for s in range(8)]
  if any(v>c for v,c in zip(a,c3)):continue
  for b in subs(a,c4):
   yield from subs(b,n)
def maps(n):
 M=[]
 for p in permutations(range(5)):
  y=[sum((s>>i&1)<<p[i]for i in range(5))for s in range(32)]
  for e in range(32):
   v=[s^e for s in y]
   if all(n[i]==n[v[i]]for i in range(32)):M.append(v)
 return M
