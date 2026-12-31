"""Exhaust all unpruned twelve-word labelled six-subsets. Standard Python only."""
from itertools import combinations
from collections import Counter
import sys,hashlib,importlib.util
from pathlib import Path
path=Path(sys.argv[1]).resolve()/'atlas.py'
s=importlib.util.spec_from_file_location('sealed_atlas',path);a=importlib.util.module_from_spec(s);s.loader.exec_module(a)
def bits(m):return [i for i in range(12)if m>>i&1]
masks=[sum(1<<i for i in p)for p in combinations(range(12),6)];hist=Counter();twos={}
G=list(a.enum());assert len(G)==392
for i,(e,_,_,_,A)in enumerate(G):
 S=[]
 for m in masks:
  x=sum((A[j]&~m).bit_count()for j in bits(m));z,r=divmod(24+e-2*x,4);assert r==0;hist[z]+=1
  if z==2:
   assert e==x==16 and all(v.bit_count()in(2,4)for v in A)
   assert sorted(A[j].bit_count()for j in bits(m))==[2,2,2,2,4,4]
   assert sorted(A[j].bit_count()for j in bits(4095^m))==[2,2,2,2,4,4]
   S.append(m)
 if S:assert len(S)==2 and S[0]^S[1]==4095;twos[i]=S
assert hist=={2:12,3:1342,4:29052,5:126094,6:147970,7:52564,8:5058,9:116}
assert set(twos)=={72,129,132,252,261,290}
print('all',len(G)*len(masks),'completion hist',sorted(hist.items()),'minimum masks',sorted(twos.items()))
