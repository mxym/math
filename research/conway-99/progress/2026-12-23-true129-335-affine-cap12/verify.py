"""Universal 335 inverse cap 12. Integer, standalone Python >=3.10."""
from itertools import combinations
def check(t,d,physical):
    basis=[0,*(1<<i for i in range(d))]
    other=sorted(set(range(1<<d))-set(basis))
    indexed=list(combinations(range(t),2))
    pop=int.bit_count
    top=(1<<t)-1
    counts=[0,0,0,0,0]
    coarsemax=0
    for extra in combinations(other,t-d-1):
        S=basis+list(extra);counts[0]+=1
        # Differences of separate affine points are nonzero directions.
        a=[0]*(1<<d)
        for i,j in indexed:a[S[i]^S[j]]+=1
        bound=sum((0,0,1,2,4,0,0)[n] for n in a);coarsemax=max(coarsemax,bound)
        if bound<39:continue
        counts[1]+=1
        if physical:
            # Four odd near-negative masks, no coordinate can be in all four.
            common=top
            for lam in range(1<<d):
                z=sum(((pop(lam&p)&1)<<i) for i,p in enumerate(S))
                for m in (z,top^z):
                    if pop(m) in (1,3):common &= m
            if common:continue
        counts[2]+=1
        # Lift labels, normalized to zero on the chosen affine basis.
        dirs=[[] for _ in a]
        for i,j in indexed:dirs[S[i]^S[j]].append(((1<<i)|(1<<j))>>(d+1))
        dirs=[h for h in dirs if len(h)>=2]
        for label in range(1,1<<(t-d-1)):
            counts[3]+=1
            h3=0
            for h in dirs:
                n=sum(pop(label&pair)&1 for pair in h);m=len(h)-n
                if n and m and (max(m,n)>3 or m*n>m+n):break
                h3+=m*n
            else:
                assert h3%3==0
                counts[4]+=int(h3>=39)
    return counts,coarsemax
a=check(10,4,False);b=check(12,5,True)
print('t10,d4:',a,'t12,d5:',b)
assert a==([462,0,0,0,0],33)
assert b==([230230,32997,2160,136080,0],50)
print('PASS: no 13 four-edge inverses')
