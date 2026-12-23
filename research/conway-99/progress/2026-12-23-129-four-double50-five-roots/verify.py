"""Five closed blind stars sharing an ordinary four-double cost-50 direction.
No dependencies, graph data, or optimizer. Supersets of physical row patterns allowed.
Print the full last template after a permutation of the five named roots.
"""
from itertools import combinations, permutations, product
from collections import Counter
from math import comb

V=range(5)
pairs=list(combinations(V,2))
perms=list(permutations(V))
def canonical(a):
    for pi in perms:
        b=tuple(sum(((a[pi[i]]>>pi[j])&1)<<j for j in V) for i in V)
        if b<a:return False
    return True
def bit(m,j):return m>>j&1
def test(a,y):
    for i,j in pairs:
        ks=[k for k in V if bit(a[k],i) and bit(a[k],j)]
        m=2-len(ks)
        if m<0:return False
        si=2-bit(a[i],j)-sum(bit(y[k],i) for k in ks)
        sj=2-bit(a[j],i)-sum(bit(y[k],j) for k in ks)
        if not(0<=si<=m and 0<=sj<=m):return False
        r0=sum(bit(y[k],i)*bit(y[k],j) for k in ks)
        x,b=bit(y[i],j),bit(y[j],i)
        if not any(r+x+b<=1 or (r==0 and x==b==1)
                   for r in range(r0+max(0,si+sj-m),r0+min(si,sj)+1)):return False
    return True
n=0;out=[]
for v in product(range(3),repeat=10):
    n+=1
    a=[0]*5
    for (i,j),u in zip(pairs,v):
        if u!=1:a[i]|=1<<j
        if u!=0:a[j]|=1<<i
    a=tuple(a)
    if sum(comb(d-1,2) for m in a if (d:=m.bit_count())>=3)>6:continue
    if not canonical(a):continue
    J=[(i,j) for i in V for j in V if bit(a[i],j) and bit(a[j],i)]
    for bits in product(range(2),repeat=len(J)):
        y=[0]*5
        for (i,j),b in zip(J,bits):y[i]|=b<<j
        y=tuple(y)
        if test(a,y):out.append((a,y))
assert n==59049
assert out==[((14,21,25,22,11),(6,17,9,20,10))]
a,y=out[0]
mut=[(i,j) for i,j in pairs if bit(a[i],j) and bit(a[j],i)]
assert len(mut)==5 and all(sum(i in e for e in mut)==2 for i in V)
for i in V:
    assert a[i].bit_count()==3 and y[i].bit_count()==2
    assert sum(bit(a[k],i) for k in V)==3
    assert sum(bit(y[k],i) for k in V)==2
    assert all(bit(a[i],j) or bit(a[i],k) for j,k in mut)
for i,j in pairs:
    f=[l for l in V if bit(a[l],i) and bit(a[l],j)]
    if (i,j) in mut:
        assert len(f)==1
        # The y-parent is selected at exactly one endpoint.
        assert bit(y[f[0]],i)+bit(y[f[0]],j)==1
    else:
        assert len(f)==2
print('59049 labelled arrow patterns; exactly one root-canonical template with physical y selections:',out[0],'; five- versus ten-edge contradiction (proof in README)')

