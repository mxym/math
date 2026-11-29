from collections import Counter
from itertools import product

# Exact pair contraction in the lemma: include steps greater than the radix.
triangles=plateaux=0
for b in range(2,23):
    target=(3*b*b+3)//4
    for qk in range(1,b+5):
        counts=Counter(a+qk*c for a,c in product(range(b),repeat=2))
        lo,hi=min(counts),max(counts)
        peak=max(sum(counts[i] for i in range(x,x+b)) for x in range(lo-b,hi+2))
        assert peak<=target
        if qk==1:
            assert peak==target
            plateaux+=1
        triangles+=1

polynomials=raw_panels=carry_words=0
for b,m in [(2,8),(3,6),(4,5)]:
    qs=[(2,1,0,2),(1,0,3,1),(1,1,0,2),(3,0,1),(1,0,0,1,0,2)]
    for q in qs:
        counts=Counter()
        for p in product(range(b),repeat=m):
            c=0
            od=[]
            for j in range(m+len(q)-1):
                wj=sum(p[j-i]*qi for i,qi in enumerate(q) if 0<=j-i<m)
                c,d=divmod(wj+c,b)
                od.append(c)
            while c:
                c,d=divmod(c,b)
                od.append(c)
            counts[tuple(od)]+=1
        if q[0]>=2:
            assert max(counts.values())<=((b+1)//2)**m
        else:
            k=next(i for i in range(1,len(q)) if q[i])
            f=k*(m//(2*k))+max(0,m%(2*k)-k)
            assert max(counts.values())*9**f<=b**m*7**f
        raw_panels+=b**m
        polynomials+=1
        carry_words+=len(counts)

position_panels=0
for m in range(2,101):
    for k in range(1,m+3):
        assigned=set()
        nn=0
        for a in range(0,m,2*k):
            for i in range(a,min(a+k,m-k)):
                assert set(range(i))<=assigned
                assert i not in assigned and i+k not in assigned
                assigned.update((i,i+k))
                nn+=1
            assigned.update(range(a,min(a+2*k,m)))
        assert nn==k*(m//(2*k))+max(0,m%(2*k)-k)
        if 2*k<=m:
            assert 4*nn>=m
        position_panels+=1

print("Integer overlap panels / sharp unit-step controls:",triangles,plateaux)
print("Fixed nonnegative polynomials / exact raw products / distinct prescribed carries:",
      polynomials,raw_panels,carry_words)
print("Conditional exposure order panels:",position_panels)
