"""Complete marked finite pencils in the no-020 case. Standard Python."""
from collections import Counter
from itertools import product,combinations
EXP={
1: [[1],[42,56],[189,1008,504],[112,1344,3360,1568],[0,0,3360,1680,0,336],[0,0,0,672]],
2: [[1],[6,6],[3,0,18],[0,0,0,8]],
3: [[1],[2],[1]]
}
def check(k):
    wt=(1,)*(4-k)+(3,)
    def dot(v,w):return sum(a*x*y for a,x,y in zip(wt,v,w))%7
    P=[v for v in product(range(7),repeat=len(wt)) if dot(v,v)==1 and next(x for x in v if x)<=3]
    assert len(P)==(175,28,3)[k-1]
    anchor=(1,)+(0,)*(len(wt)-1)
    L=[[23]];count=Counter()
    def walk(selected,options,edges):
        n=len(selected)
        count[n,len(edges)]+=1
        for t,v in enumerate(options):
            residues=[2*dot(v,u)%7 for u in selected]
            reds=[i for i,r in enumerate(residues) if r==0]
            nexts=[u for u in options[t+1:] if 2*dot(v,u)%7 in (0,1,6)]
            for signs in product((-1,1),repeat=len(reds)):
                row=[1 if r==1 else -1 for r in residues]
                for i,s in zip(reds,signs):row[i]=7*s
                for r,z in zip(L,row):r.append(z)
                L.append(row+[23])
                ee=edges+[(i,n,s) for i,s in zip(reds,signs)]
                ok=all(abs(L[i][l]-s*L[j][l])!=14 for i,j,s in ee for l in range(n+1))
                ok=ok and all(abs(L[i][a]-s*L[j][a]-u*L[i][b]+s*u*L[j][b]) in (0,2,4,8,32)
                              for (i,j,s),(a,b,u) in combinations(ee,2))
                if ok:walk(selected+[v],nexts,ee)
                L.pop()
                for r in L:r.pop()
    walk([anchor],[u for u in P if 2*dot(u,anchor)%7 in (0,1,6)],[])
    expected=Counter({(n,b):z for n,row in enumerate(EXP[k],1) for b,z in enumerate(row) if z})
    assert count==expected,(count,expected)
    print('mixed=',k,'projective points=',len(P),'signed rooted sizes=',sorted(count.items()))
    return [(n,b,k) for n,b in count]+[(0,0,k)]
a=[]
for k in range(1,4):a+=check(k)
a += [(n,b,0) for n in range(9) for b in range(7) if b<=n*(n-1)//2 and b>=2*n-12 and n*(n-1)<=5*n+4*b]
assert all(3*n+5*k<=24 and b+k<=6 and 2*n+2*k<=12+b for n,b,k in a)
assert all(n+2*k<=8+(k==3) for n,b,k in a)
# If h' consists of the same ordinary three orientations as h:
assert 26+3*16+2*3*4-6*12==26
assert 3*12-26==10
# All four would leave exactly 2 missed sites of h in a cost-24 field.
assert 26-(4*12-6*4)==2 and 4*26+4*16+2*6*4-4*4*12==24
print('PASS: all three marked layers, whole-palette mixed cap and parity arithmetic')
