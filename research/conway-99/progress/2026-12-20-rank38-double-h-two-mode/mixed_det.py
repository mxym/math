"""H with each of the other rank-38-eligible 18-site wing classes."""
import sys
from collections import Counter
from itertools import permutations
sys.path.insert(0,sys.argv[1])
from det import read,build,split
classes=read();H=next(c for c in classes if c[6]=='3');counts=Counter()
for c in classes:
 d=int(c[6]);M=build(H[8:],c[8:]);rk0,det0,cls0=split(M)
 assert rk0==32-d
 for p in permutations(range(3)):
  X=M.copy();X[:3,21:]=M[list(p),21:];X[21:,:3]=X[:3,21:].T
  assert split(X)[0::2]==(rk0,cls0)
 print(d,*c[:4],rk0,det0,cls0);counts[(d,cls0)]+=1
assert counts=={(0,'+'):226,(0,'-'):159,(1,'+'):30,(1,'-'):56,(2,'+'):1,(2,'-'):13,(3,'+'):1}
print(sorted(counts.items()))
