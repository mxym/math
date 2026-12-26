from itertools import combinations,product
from collections import Counter

def minor(M):
    # Exact no-pivot Bareiss for symmetric matrix until last pivot. Earlier
    # returned leading minors have already been required strictly positive.
    n=len(M); a=[row[:] for row in M]; prev=1; out=[]
    for k in range(n):
        u=a[k][k];out.append(u)
        if k==n-1:break
        if u<=0:raise AssertionError((k,u))
        for i in range(k+1,n):
            for j in range(k+1,n):
                y=a[i][j]*u-a[i][k]*a[k][j]
                assert y%prev==0
                a[i][j]=y//prev
        prev=u
    return out

def run():
    pairs=list(combinations(range(3),2))
    cnt=Counter()
    for rec in product(range(18),repeat=3):
        cnt["all"]+=1
        parent=list(range(9));cross=[]
        def rt(i):
            while parent[i]!=i:i=parent[i]
            return i
        for (i,j),s in zip(pairs,rec):
            p,q=divmod(s%9,3);a=3*i+p;b=3*j+q
            if s>=9:parent[rt(a)]=rt(b)
            else:cross.append((a,b))
        roots=sorted({rt(i) for i in range(9)})
        if any(sum(rt(i)==r for i in range(9))>2 for r in roots):continue
        v=[roots.index(rt(i)) for i in range(9)];n=len(roots)
        tri=[set(v[3*i:3*i+3]) for i in range(3)]
        if any(len(t)!=3 for t in tri):continue
        adj=[set() for _ in roots]
        def join(a,b):
            assert a!=b
            adj[a].add(b);adj[b].add(a)
        for a,b in cross:join(v[a],v[b])
        for t in tri:
            for a,b in combinations(t,2):join(a,b)
        valid=True
        for i,j in pairs:
            s=len(tri[i]&tri[j])
            links=sum(b in adj[a] for a in tri[i] for b in tri[j])
            if s>1 or links!=(4 if s==1 else 1):valid=False
        if not valid:continue
        if any(len(adj[a]&adj[b])>2-(b in adj[a]) for a,b in combinations(range(n),2)):continue
        cnt["physical-relaxation"]+=1
        M=[[3*(i==j)-(j in adj[i]) for j in range(n)] for i in range(n)]
        lead=minor(M)
        if lead[-1]>0:
            cnt["strict"]+=1
            continue
        assert lead[-1]==0 and n==9 and all(s<9 for s in rec)
        h=[i for i in range(9) if len(adj[i])==4]
        assert len(h)==3 and all(len(set(h)&t)==1 for t in tri)
        assert all(b in adj[a] for a,b in combinations(h,2))
        w=[1+(i in h) for i in range(n)]
        assert all(sum(w[j] for j in adj[i])==3*w[i] for i in range(n))
        cnt["critical"]+=1
    assert cnt=={"all":5832,"physical-relaxation":1944,"strict":1917,"critical":27},cnt
    print("PASS:",dict(cnt),"all critical supports are three disjoint triangles with one hub each and a hub triangle.")
if __name__=="__main__":run()
