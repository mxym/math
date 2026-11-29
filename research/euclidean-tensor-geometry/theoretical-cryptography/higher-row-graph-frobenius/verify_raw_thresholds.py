"""Check finite thresholds by raw truncated products; check clone formula by edge enumeration."""
from functools import lru_cache
from itertools import combinations
from random import Random

def threshold(m,n,edges,p,q,weights=None):
    S=tuple((u,v,r,s) for u,v in edges for r,s in combinations(range(m),2))
    w=[1 if weights is None else weights[u,v] for u,v,r,s in S]
    B=2*q
    b=[B**i for i in range(m*n)]
    T=tuple((b[m*u+r]+b[m*v+s],b[m*u+s]+b[m*v+r],m*u+r,m*v+s,m*u+s,m*v+r) for u,v,r,s in S)
    def mul(A,e):
        out={}
        x,y,r,s,u,v=e
        for a,c in A.items():
            if a//b[r]%B+1<q and a//b[s]%B+1<q:
                out[a+x]=(out.get(a+x,0)+c)%p
            if a//b[u]%B+1<q and a//b[v]%B+1<q:
                out[a+y]=(out.get(a+y,0)-c)%p
        return {k:c for k,c in out.items() if c}
    best=0
    def visit(i,A,c):
        nonlocal best
        best=max(best,c)
        for j in range(i,len(T)):
            if w[j]<=0:
                continue
            # Each minor has q-th power zero in this Frobenius quotient.
            H=A
            for a in range(1,q):
                H=mul(H,T[j])
                if not H:
                    break
                visit(j+1,H,c+a*w[j])
    visit(0,{0:1},0)
    return best

def max_load(n,E,cap,box,weights=None):
    Ws=(1,)*len(E) if weights is None else weights
    @lru_cache(None)
    def F(j,left):
        if j==len(E):
            return 0
        u,v=E[j]
        ans=0
        for a in range(1+min(box,left[u],left[v])):
            z=list(left);z[u]-=a;z[v]-=a
            ans=max(ans,a*Ws[j]+F(j+1,tuple(z)))
        return ans
    return F(0,(cap,)*n)

def clone_defect(n,E,Q):
    def comp_size(mask):
        V={v for v in range(n) if mask>>v&1}
        sizes=[]
        while V:
            v=next(iter(V)); V.remove(v); active=[v]; z=1
            while active:
                x=active.pop()
                for a,b in E:
                    y=b if a==x else a if b==x else -1
                    if y in V:
                        V.remove(y); active.append(y); z+=1
            sizes.append(z)
        return sizes
    D=0
    for s in range(1<<n):
        R=comp_size(((1<<n)-1)^s)
        D=max(D,Q*(R.count(1)-s.bit_count())+(Q%2)*sum((a%2) for a in R if a>1))
    assert (Q*n-D)%2==0
    return (Q*n-D)//2

def main():
    raw=0
    for m,n,E,p,q in (
           (3,2,[(0,1)],2,4),
           (3,3,[(0,1),(0,2)],3,3),
           (3,4,[(0,2),(0,3),(1,2),(1,3)],2,2),
           (3,4,[(0,2),(0,3),(1,2),(1,3)],3,3),
           (3,4,[(0,2),(0,3),(1,3)],2,2),
           (4,4,[(0,2),(0,3),(1,2),(1,3)],2,2),
    ):
        assert threshold(m,n,E,p,q)==(q-1)*max_load(n,E,m,m-1)
        raw+=1
    for n,H,p,q in (
            (2,[(0,1)],2,2),
            (2,[(0,1)],3,3),
            (3,[(0,1),(1,2),(0,2)],2,2),
    ):
        E=H+[(v,n+v) for v in range(n)]
        assert threshold(3,2*n,E,p,q)==2*n*(q-1)+max_load(n,H,q-1,q-1)
        raw+=1
    weighted=0
    E=[(0,2),(0,3),(1,3)]
    for w in ((0,1,1),(-1,3,1),(2,10,4),(-3,2,-7),(2,3,1)):
        assert threshold(3,4,E,2,2,dict(zip(E,w)))==max_load(4,E,3,2,w)
        weighted+=1
    rng=Random(12243)
    clone=0
    for n in range(1,7):
        A=list(combinations(range(n),2))
        for _ in range(28):
            E=[e for e in A if rng.randrange(4)==0]
            for Q in (1,2,3,4,5,7):
                assert clone_defect(n,E,Q)==max_load(n,E,Q,Q)
                clone+=1
    print(f"raw truncated-ring optimization: {raw} ordinary thresholds and {weighted} weighted objectives")
    print(f"clone defect vs direct cap-matching enumeration: {clone} exact comparisons")

if __name__=="__main__":
    main()
