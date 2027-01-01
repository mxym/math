"""Eight chosen parents, rooted at one with no thin partner. Stdlib."""
from itertools import combinations
from collections import Counter
B=(43,86,89,101,149,172,178,202)
N=[sum(((r>>i)&1)<<(8+j)for j,r in enumerate(B))for i in range(8)]+list(B)
pc=int.bit_count
Q=[(N[i]&N[j])|(1<<i)|(1<<j)for i,j in combinations(range(8),2)if pc(N[i]&N[j])==2]
assert len(Q)==20 and all(pc(q)==4 for q in Q)
cells=Counter();checked=0;maxsq=0
for t in combinations(range(16),10):
    H=sum(1<<i for i in t)
    full=[q for q in Q if q&H==q]
    maxsq=max(maxsq,len(full))
    for k in range(4,min(7,len(full))+1):
        for chosen in combinations(full,k):
            # A square used twice may meet each other chosen square in at most one point.
            can=[u for u in chosen if all(pc(u&v)<=1 for v in chosen if u!=v)]
            for repeat in combinations(can,7-k):
                checked+=1
                freq=tuple(sorted(1+sum((q>>i)&1 for q in chosen+repeat)for i in t))
                gap=sum((r-3)*(r-4)//2 for r in freq)
                if gap<=4:cells[gap,freq,k]+=1
assert maxsq==7
assert cells=={(4,(2,2,4,4,4,4,4,4,5,5),7):16}
def beta(x,n):
    a,r=divmod(x,n)
    return n*a*(a-1)//2+r*a
caps=[min(m*(m-1)//2,(4*(m*(m-1)//2)-beta(10*m,22))//2)for m in range(1,9)]
assert caps==[0,1,2,3,3,3,3,2]
print('PASS: 8008 ten-site restrictions of the ordinary core,',len(Q),'squares,',checked,'seven-neighbour choices;',dict(cells))
print('total marked mixed splits <= 7; thin pairs at multiplicity 1..7:',caps[:-1])
