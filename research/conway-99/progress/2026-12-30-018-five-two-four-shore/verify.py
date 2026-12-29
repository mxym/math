"""The 26 support cores, five-two partner packing, and four-key arithmetic."""
from collections import Counter
from itertools import combinations, product
from math import comb
from pathlib import Path
import argparse, json, subprocess, tempfile
p=argparse.ArgumentParser();p.add_argument('--regenerate',action='store_true')
args=p.parse_args();home=Path(__file__).resolve().parent
cores=json.loads((home/'cores.json').read_text())
if args.regenerate:
 with tempfile.TemporaryDirectory() as w:
  subprocess.run(['node',str(home/'catalog.cjs')],cwd=w,check=True)
  assert json.loads((Path(w)/'core18.json').read_text())==cores
def transpose(x):return [sum(((w>>j)&1)<<i for i,w in enumerate(x))for j in range(9)]
def choose9(k):return [i for i in range(512)if i.bit_count()==k]
def clique(v):
 def go(I):
  if not I:return 0
  x=I&-I;i=x.bit_length()-1
  return max(1+go((I^x)&v[i]),go(I^x))
 return go((1<<len(v))-1)
def check(x):
 assert all(w.bit_count()==4 for w in x)
 assert all((p&q).bit_count()<=2 for p,q in combinations(x,2))
 deficit={p:2-sum(p&w==p for w in x) for p in choose9(2)}
 K=[]
 for d in choose9(5):
  z=[(w&d).bit_count()for w in x]
  if sorted(z)==[2]*7+[3]*2:K.append((d,sum(1<<j for j,d0 in enumerate(z)if d0==3)))
 V=[0]*len(K)
 for i,(a,n)in enumerate(K):
  for j,(b,k)in enumerate(K[:i]):
   c=a&b;P=c.bit_count()
   M=(n&k).bit_count()+sum(t for w,t in deficit.items()if w&c==w)
   if max(P,M)>=4 and P+M>8:continue
   # no angle at all permits six same-sign agreements
   if max(P,M)>5:continue
   V[i]|=1<<j;V[j]|=1<<i
 return len(K),clique(V)
assert len(cores)==26
ab=[tuple(a+b for a,b in zip(check(x),check(transpose(x))))for x in cores]
assert sum(a for a,b in ab)==252 and max(a for a,b in ab)==20 and max(b for a,b in ab)==12
# n(d) is number of four sources neg at a particular positive-degree site.
sg={}
for d in range(1,5):
 sg[d]=[n for n in range(5)if all(d-1<=q<=d for q in range(max(0,3-(4-n)),min(3,n)+1))]
assert sg=={1:[0,1],2:[2],3:[3,4],4:[4]}
for n4 in range(3):
 for n3 in range(5):
  n2=12-3*n3-6*n4
  if n2<0:continue
  for s in range(n3+1):
   if n2+3*(n3-s)+6*s+6*n4==18:assert s==2
print('PASS 26 cores, 6552 five-keys, 252 debt-compatible, per-core count/clique caps',ab)
print('PASS four-mother exact pair-sharing sets',sg)
