"""Conditional ternary phase-code checker for triangle-free 333 carriers. No external dependencies."""
from itertools import product
from collections import Counter
words=list(product(range(3),repeat=4))
def pack(w):
 return sum(x<<(2*j) for j,x in enumerate(w))
def wt(x):
 return sum(bool((x>>(2*j))&3) for j in range(4))
def run(second):
 base=pack(second)
 possible=[pack(w) for w in words if wt(pack(w))>=3 and wt(base^pack(w))>=3]
 tally=Counter()
 def extend(n,span,left):
  tally[n]+=1
  for j,v in enumerate(left):
   shifted={z^v for z in span}
   if any(wt(z)==1 for z in shifted):
    continue
   extend(n+1,span|shifted,[x for x in left[j+1:] if wt(x^v)>=3])
 extend(2,{0,base},possible)
 return [tally[k] for k in range(2,8)]
assert run((0,1,1,1))==[1,27,162,250,72,0]
assert run((1,1,1,1))==[1,21,84,80,6,0]
print("PASS: zero size-seven phase sets, in both normal forms.")
