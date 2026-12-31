import sys,itertools as it
from collections import Counter,defaultdict
import pathlib
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent))
import core
def vertices(i):return [v for v in range(i.bit_length())if i>>v&1]
def mark(S):return sum(1<<i for i in S)
def allsq(G,p,n):
 return [(mark([a,b]),G[a]&G[b]&n)for a,b in it.combinations(vertices(p),2)]
F=core.base(1);P=3|(31<<4);N=12|(31<<9)
SQ=allsq(F,P,N);fx=(3,12)
def name(G,s,t):
 # six cells (f-only, intersection, g-only) on each sign, at most2, compress by their induced permutation orbit
 A,B=s;C,D=t
 cls=[vertices(A&~C),vertices(A&C),vertices(C&~A),vertices(B&~D),vertices(B&D),vertices(D&~B)]
 # no same-colour edge in physical h
 for V in [A|C,B|D]:
  if any(G[i]&V for i in vertices(V)):return None
 p=[tuple(it.permutations(x))for x in cls];return (A&C).bit_count(),(B&D).bit_count(),min(sum(((G[i]>>j)&1)<<(5*r+k) for r,i in enumerate(a+b+c)for k,j in enumerate(d+e+f))for a,b,c,d,e,f in it.product(*p))
T={name(F,fx,s)for s in SQ if s!=fx};assert None not in T
def cand(G):
 P0=3|(31<<4);N0=12|(31<<9);P1=3|(31<<14);N1=12|(31<<19);S0=allsq(G,P0,N0);S1=allsq(G,P1,N1);H=[]
 for (A,B),(C,D) in it.product(S0,S1):
  if (A^C)&3 or(B^D)&12 or (A|B)==15:continue
  if name(G,(A,B),(C,D))not in T:continue
  p=A|C;n=B|D
  if any(max((p&g).bit_count(),(n&g).bit_count())>1 for i,g in enumerate(G)if not ((p|n)>>i)&1):continue
  H.append((p,n,A|B,C|D))
 return H
