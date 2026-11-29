"""Independent constrained-flow coefficient check on entire graphs."""
from itertools import product
from math import comb, prod
from functools import lru_cache

@lru_cache(None)
def modbin(n, r, p):
    if r < 0 or r > n:
        return 0
    ans = 1
    while n or r:
        a, b = n%p, r%p
        if a < b:
            return 0
        ans = ans*comb(a,b)%p
        n, r = n//p, r//p
    return ans

def check_graph(edge, target, q, p):
    """Find coefficient by branch and incidence bounds; no cycle summation identity."""
    n, E = len(target), len(edge)
    deg = [0]*n
    pure = [0]*n
    incid = [[] for _ in range(n)]
    for j,(u,v,a) in enumerate(edge):
        deg[u] += a
        deg[v] += a
        pure[u] += a
        incid[u].append((j,-1))
        incid[v].append((j,1))
    assert all(0 <= target[i] < q and 0 <= deg[i]-target[i] < q for i in range(n)), (q, target,deg)
    rhs = [target[i]-pure[i] for i in range(n)]
    def recurse(xs):
        while True:
            changed=False
            for i,row in enumerate(incid):
                remaining = rhs[i] - sum(xs[j]*sign for j,sign in row if xs[j] >= 0)
                free = [(j,z) for j,z in row if xs[j] < 0]
                lo = -sum(edge[j][2] for j,z in free if z<0)
                hi = sum(edge[j][2] for j,z in free if z>0)
                if not lo <= remaining <= hi:
                    return (0,0)
                if free and (lo==remaining or hi==remaining or len(free)==1):
                    for j,z in free:
                        new = (remaining*z if len(free)==1 else
                               edge[j][2] if (z<0)==(lo==remaining) else 0)
                        if not modbin(edge[j][2],new,p):
                            return (0,0)
                        changed = True
                        xs[j]=new
            if not changed:
                break
        if min(xs,default=0) >= 0:
            return (prod(((-1)**(r%2))*modbin(a,r,p)
                         for (_,_,a),r in zip(edge,xs))%p,1)
        j = min((j for j in range(E) if xs[j]<0),key=lambda j:edge[j][2])
        a = edge[j][2]
        total = support = 0
        for x in range(a+1):
            if modbin(a,x,p):
                ys = xs.copy()
                ys[j] = x
                s, m = recurse(ys)
                total = (total+s)%p
                support += m
        return total,support
    return recurse([-1]*E)

def make_family(q,p,k,depth):
    Q,U=q-1,q//p
    d,r=divmod(p-1,k)
    if not r:
        s=[Q//k]*k
    else:
        s=sorted([d*U]*(k-r-1)+[(d+1)*U-1]+[(d+1)*U]*r)
    assert sum(s)==Q and all(sum(a//p**j%p for a in s)==p-1 for j in range(depth))
    ed=[]
    for i in range(k):
        L,R,C=3*i,3*i+1,3*i+2
        L2=(L+3)%(3*k)
        ed += [(L,R,Q-s[i]),(R,C,Q),(C,L2,Q)]
        if i+1<k:
            A,B,P,T=range(3*k+4*i,3*k+4*i+4)
            ed += [(A,R,s[i]),(A,B,Q-s[i+1]),(L2,B,s[i+1]),(P,A,Q),(B,T,Q)]
    target=[0]*(7*k-4)
    for u,v,a in ed:
        target[u]+=a
    assert sum(a for _,_,a in ed)==(6*k-3)*Q-max((Q+k-1)//k,U*((p+k-2)//k))
    return ed,target

panels=nodes=0
for p in (2,3,5,7,11,13,17,19,23,29,31):
    for depth in range(1,6):
        q=p**depth
        if q>300: continue
        for k in range(2,19):
            ed,target=make_family(q,p,k,depth)
            val,sup=check_graph(ed,target,q,p)
            assert val, (p,q,k,sup)
            panels += 1
            nodes += sup
print(f"full cycle-and-branches witness flows: {panels} graph/prime/depth panels; {nodes} nonzero-weight assignments")

small=domains=0
for p,e,k in ((2,1,2),(2,1,3),(2,1,4),(2,1,5),(2,1,6),(3,1,2),(3,1,3),(2,2,2),(2,2,3),(5,1,2)):
    q=p**e
    Q,U=q-1,q//p
    predicted=max((Q+k-1)//k,U*((p+k-2)//k))
    vals=[]
    for s in product(range(q),repeat=3*k):
        if sum(s)<Q or sum(a//U for a in s)<p-1:
            continue
        # No polynomial facts here: complete the side blocks by their exact best size.
        refund=sum(min(Q,s[3*i]+s[3*i+1],s[3*i+3]+s[3*i+2]) for i in range(k-1))
        vals.append(sum(s)-refund)
    assert min(vals)==predicted,(p,q,k,min(vals),predicted)
    domains+=len(vals)
    small+=1
print(f"finite upper-side relaxations: {small} full deficit boxes; {domains} eligible core assignments")

f7=weights=0
for p in (2,3,5,7,11,13,17,19,23,29,31):
    for depth in range(1,8):
        q=p**depth
        if q>1000: continue
        Q=q-1
        t=Q//2
        high=t+(p==2)
        edges=[(0,1,Q),(1,2,high),(1,3,t),(2,3,t),(2,4,Q),(3,5,Q),
               (4,6,Q),(5,7,Q),(6,7,high),(6,8,t),(7,8,t),(8,9,Q)]
        target=[Q]*9+[0]
        if p==2:
            target[3]-=1
        val,sup=check_graph(edges,target,q,p)
        assert val and sum(a for _,_,a in edges)==9*Q-(p==2),(p,q,val,sup)
        if p==2:
            assert sup==1
        weights += sup
        f7+=1
print(f"LaClair Figure 7: {f7} exact graph flows; {weights} nonzero-weight assignments; all characteristic-2 witnesses have unique surviving split")
