from itertools import combinations,product
from collections import Counter

def pairings(xs):
    if not xs:
        yield ();return
    x=xs[0]
    for j in range(1,len(xs)):
        for tail in pairings(xs[1:j]+xs[j+1:]):
            yield ((x,xs[j]),)+tail

def graph(mt):
    O=range(10);C=({0,1,2,3,4},{5,6,7,8,9});A=[set()for _ in O]
    for x,y in list(mt)+[(5*(i//5),i)for i in O if i%5]:
        A[x].add(y);A[y].add(x)
    D=[[],[]];B=[]
    for u,v in combinations(O,2):
        copies=2-int(v in A[u])-len(A[u]&A[v])
        assert copies>=0
        side=next((i for i in(0,1) if {u,v}<=C[i]),None)
        for _ in range(copies):(B if side is None else D[side]).append({u,v})
    return A,C,D,B

def tests():
    O=set(range(10));out=Counter();sigs=Counter();signed=Counter()
    for mt in pairings((1,2,3,4,6,7,8,9)):
        k=sum((u<5)!=(v<5)for u,v in mt);out[k]+=1
        A,C,D,B=graph(mt);assert len(B)==50-3*k and len(D[0])==len(D[1])==4+3*k//2
        L=[set().union(*({u,v}for u,v in mt if (u<5)!=(v<5)))&c if k else set()for c in C]
        for i in(0,1):
            base=[3+int(5*i in p)-len(p&L[i])for p in D[i]]
            sigs[k,tuple(sorted(base))]+=1
            if not k:
                assert len(set.union(*D[i]))==4 and all(len(d)==2 and 5*i not in d for d in D[i])
                pairs=[(a,b)for a,b in combinations(D[i],2)if a&b]
                assert len(pairs)==4 and set(base)=={3}
                masks=[z for z in range(16)if z.bit_count()>=3]
                assert all((v&w).bit_count()>=2 for v in masks for w in masks)
        if not k:continue
        for P in map(set,combinations(sorted(O),2)):
            j=len(P&{0,5});a=sum(len(A[v]-P)for v in P)
            if a!=4:continue                      # no I--I edge at two positives
            p,q=sorted(P);assert j==int(q in A[p]) and j<=1
            edges=[(x,y)for x,y in mt if x not in P and y not in P]
            assert len(edges)==2+j
            caps=[(x//5*5)if x//5==y//5 else -1 for x,y in edges]
            z=[h for h in caps if h>=0 and h not in P];assert len(z)==len(set(z))
            if j and not z:assert all(h<0 for h in caps)
            if j and z:assert len(z)==1 and len({x for e in edges for x in e if x not in A[z[0]]})>=2
            signed[k,j,len(z)]+=1
    assert out=={0:9,2:72,4:24}
    assert set(sigs)=={(0,(3,3,3,3)),(2,(1,2,2,2,2,3,3)),(4,(1,1,1,1,1,1,3,3,3,3))}
    mx=max(a*d+b*c for a,b,c,d in product(range(3),repeat=4)if max(a+b,c+d,a+c,b+d)<=2)
    assert mx==4
    assert 99*21==2079
    print('PASS 105 arm matchings,',dict(out),'cross counts;',sum(signed.values()),'signed placements; 4-unmarked invoice.')
    print('positive-edge endpoint profiles:',dict(sorted(signed.items())))
if __name__=='__main__':tests()
