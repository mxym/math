"""The 107 optional blocks at one endpoint of the (10,2,8) edge.
Zhang, Yongxian. All masks use bit j for tip j.
"""
from itertools import combinations
def bits(b):
    return [i for i in range(14) if b>>i&1]
def sub(b,k):
    return [sum(1<<i for i in t) for t in combinations(bits(b),k)]
def matching(R):
    if not R:return 0
    return max(1+matching([p for p in R[1:] if not p&R[0]]), matching(R[1:]))
def model(V,F):
    New=sorted({p for v in V for p in sub(v,2)}-set(F))
    X=[(v,j) for v in sorted(V) for j in sub(v,2) if j not in F]
    A=[];b=[]
    def add(D,z):
        A.append(D);b.append(z)
    add({i:-1 for i in range(len(X))},-10)
    Y={p:len(X)+i for i,p in enumerate(New)}
    add({i:1 for i in Y.values()},14)
    for p in New:
        add({Y[p]:1,**{i:1 for i,(v,t) in enumerate(X) if t==p}},1)
        inside=[i for i,(v,t) in enumerate(X) if (v&p)==p and p!=t]
        a=min(5,matching([v^p for v in sorted(V) if v&p==p]))
        add({Y[p]:-a,**{i:1 for i in inside}},0)
        for c in range(13):
            if not p>>c&1 and any(X[i][0]>>c&1 for i in inside):
                add({Y[p]:-1,**{i:1 for i in inside if X[i][0]>>c&1}},0)
    for p in sub(8191,3):
        T={i:1 for i,(v,t) in enumerate(X) if v&p==p}
        if T:add(T,1)
    return len(X),len(Y),A,b
