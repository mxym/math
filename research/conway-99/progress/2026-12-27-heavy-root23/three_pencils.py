"""No-228 actual edge with only three-square sources: two fives force the third label <=3."""
from itertools import product, combinations
from collections import Counter

P=7
def inv(A):
    n=len(A); R=[[q%P for q in a]+[int(i==j) for j in range(n)] for i,a in enumerate(A)]
    for j in range(n):
        i=next(i for i in range(j,n) if R[i][j]%P)
        R[j],R[i]=R[i],R[j]
        z=pow(R[j][j],-1,P); R[j]=[v*z%P for v in R[j]]
        for i in range(n):
            if i!=j:
                a=R[i][j];R[i]=[(v-a*w)%P for v,w in zip(R[i],R[j])]
    return [a[n:] for a in R]
G=[[16 if i==j else 4 for j in range(5)] for i in range(5)]
F=inv(G)
assert F==[[0 if i==j else 4 for j in range(5)] for i in range(5)]

def solve(c):
    V=[]; cov=[]
    for val in product((0,1,2,4), repeat=4):
        if val.count(4) not in (1,2): continue
        v=(4,)+val
        w=tuple(sum(F[i][j]*v[i] for i in range(5))%P for j in range(5))
        for t in range(P):
            if (sum(a*b for a,b in zip(v,w))+c*t*t)%P==16%P:
                V.append(v+(t,)); cov.append(w+(c*t,))
    n=len(V)
    H=[[sum(x*y for x,y in zip(v,w))%P for v in V] for w in cov]
    compat=[{j for j in range(i+1,n) if H[i][j]==4} for i in range(n)]
    panels=[]
    def rec(ids,can):
        if len(ids)==4:
            cnt=[sum(V[i][j]==4 for i in ids) for j in range(1,5)]
            if sorted(cnt)==[1,2,2,2]:panels.append(ids)
            return
        for i in can: rec(ids+(i,),can & compat[i])
    rec((),set(range(n)))
    sig=Counter(); four_four=0
    for B in panels:
        keys=[(i,j) for j,b in enumerate(B) for i in range(4) if V[b][1+i]==4]
        assert len(keys)==7
        keys += [(i,-1) for i in range(4) if sum(a==i for a,b in keys)==1]
        keys += [(-1,j) for j in range(4) if sum(b==j for a,b in keys)==1]
        assert len(keys)==9 and len(set(keys))==9
        candidates=[]
        for u in range(n):
            bb=[H[u][j] for j in B]
            if any(v not in (0,1,2,4) for v in bb):continue
            aa=[i for i in range(4) if V[u][1+i]==4]
            bb=[i for i,v in enumerate(bb) if v==4]
            for a,b in combinations(range(9),2):
                p,q=keys[a];r,s=keys[b]
                if sorted(x for x in (p,r) if x>=0)!=aa:continue
                if sorted(y for y in (q,s) if y>=0)!=bb:continue
                candidates.append((u,(1<<a)|(1<<b)))
        Q={(i,j) for i,(u,a) in enumerate(candidates) for j,(v,b) in enumerate(candidates)
           if i<j and not a&b and H[u][v]==4}
        Q3=sum((i,k) in Q and (j,k) in Q for i,j in Q for k in range(j+1,len(candidates)))
        sig[len(candidates),len(Q),Q3]+=1
        for C in panels:
            block=[[H[b][v] for v in C] for b in B]
            if any(x not in (0,1,2,4) for row in block for x in row):continue
            if sorted(v.count(4) for v in block)==[1,2,2,2] and sorted(v.count(4) for v in zip(*block))==[1,2,2,2]:
                four_four+=1
    print("complement",c,"single rows",n,"four-cliques",len(panels),"third one/two/three",dict(sig),"three-fives direct",four_four)
    return n,len(panels),dict(sig),four_four
assert solve(1)==(138,0,{},0)
assert solve(3)==(186,24,{(4,1,0):24},0)
print("PASS: all 576 ordered panel pairs tested, third label <=3, 17-fold physical edge impossible.")
