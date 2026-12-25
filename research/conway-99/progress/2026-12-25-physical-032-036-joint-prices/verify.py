from itertools import combinations
from fractions import Fraction as F

def rank(mat):
    a=[list(map(F,row)) for row in mat];i=0
    for j in range(len(a[0]) if a else 0):
        h=next((h for h in range(i,len(a)) if a[h][j]),None)
        if h is None: continue
        a[i],a[h]=a[h],a[i]
        for k in range(i+1,len(a)):
            if a[k][j]:
                z=a[k][j]/a[i][j]
                a[k]=[x-z*y for x,y in zip(a[k],a[i])]
        i+=1
    return i

def check(n,edges):
    E={tuple(sorted(e)) for e in edges}
    G=[[16 if i==j else -5 if tuple(sorted((i,j))) in E else 2 for j in range(n)] for i in range(n)]
    null=n-rank(G)
    assert 3*null <= len(E)-bool(E)
    return null

total=0
for n in range(1,6):
    pairs=list(combinations(range(n),2))
    for m in range(1<<len(pairs)):
        check(n,[x for i,x in enumerate(pairs) if m>>i&1]);total+=1
for k in range(1,6):
    edges=[(3*t+i,3*t+j) for t in range(k) for i,j in combinations(range(3),2)]
    assert check(3*k,edges)==k-1
assert [c for c in range(3,100,2) if 14*c+2==128]==[9]
assert [(a,b) for a in range(-7,8) for b in range(-10,11) if a+b==17]==[(7,10)]
assert 19-10==9 and 7+10<18
print('PASS:', total, 'small graphs;', '5 triangle unions; 9-cycle and 036 identities')
