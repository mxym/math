from itertools import combinations_with_replacement,product
from math import comb
S=list(combinations_with_replacement(range(3),2))
E=0
for p in product(range(4),repeat=6):
    z=sum(p)
    I=sum((i+j)*x for (i,j),x in zip(S,p))
    G=sum(((i==0)+(j==0))*x for (i,j),x in zip(S,p))
    R=sum(((i==2)+(j==2))*x for (i,j),x in zip(S,p))
    O=sum(i*j*x for (i,j),x in zip(S,p))
    assert I==2*z+R-G and z<=G+O and I<=z+O+min(G,R)
    E+=1
def gaps(k,j,m,s):return comb(k,2)-j-m-s
assert [gaps(12,5,23,s)+2 for s in (36,37)]==[4,3]
assert gaps(11,4,19,32)==gaps(11,5,18,32)==0
assert [(i,j) for i,j in S if i+j>1+i*j]==[(0,2)]
print('PASS: six exact shore signatures;',E,'bounded population tests; gap examples 4/3 and 0/0')
