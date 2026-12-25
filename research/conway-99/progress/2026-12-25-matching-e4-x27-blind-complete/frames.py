from itertools import combinations_with_replacement,permutations,product,combinations
from collections import Counter,deque
import json,time
R=range(4);perm=list(permutations(R)); seenp=set(); reps=[]
for x in combinations_with_replacement(range(16),5):
    if x in seenp or max(Counter(x).values())>2:continue
    orbit={tuple(sorted(4*a[t//4]+b[t%4]for t in x))for a in perm for b in perm}
    seenp.update(orbit);reps.append(x)
def rowmat(h,ht,ft):
    H={c:ht>>c&1 for c in range(16)}
    X=[0]*8;Y=[0]*8
    for i,j,k in product(R,R,(0,1)):
        c=4*i+j
        if h[c]==2 or (h[c]==1 and k==ft>>c&1):continue
        a=2*i+k;b=2*j+(k^H[c]);X[a]|=1<<b;Y[b]|=1<<a
    return X,Y
def valid(X):
    for i in range(8):
        for j in range(i):
            if (X[i]&X[j]).bit_count()>2:return False
    return True
def visit(rep):
    h=Counter(rep); good=[c for c in range(16)if h[c]!=2]; part=[c for c in range(16)if h[c]==1]
    group=[(pr,pc) for pr in perm for pc in perm if tuple(sorted(4*pr[c//4]+pc[c%4]for c in rep))==rep]
    T=[None]*8;T[0]=0;tree=[]
    while any(v is None for v in T):
        for c in good:
            i,j=divmod(c,4);j+=4
            if (T[i] is None)!=(T[j]is None):
                parent,child=(i,j)if T[j]is None else(j,i)
                T[child]=0;tree.append((parent,child,c))
    other=sorted(set(good)-set(v[2]for v in tree));seen=set();out=[];n=0
    for hh,ff in product(range(1<<len(other)),range(1<<len(part))):
        ht=sum(((hh>>t)&1)<<c for t,c in enumerate(other));ft=sum(((ff>>t)&1)<<c for t,c in enumerate(part))
        if (ht,ft) in seen:continue
        X,Y=rowmat(h,ht,ft)
        if any(x.bit_count()<2 for x in X+Y) or sum(x.bit_count()==2 for x in X+Y) not in (0,1):continue
        if not valid(X)or not valid(Y):continue
        for pr,pc in group:
            H2=sum(((ht>>c)&1)<<(4*pr[c//4]+pc[c%4]) for c in good)
            F2=sum(((ft>>c)&1)<<(4*pr[c//4]+pc[c%4]) for c in part)
            T=[0]*8
            for pa,ch,c in tree:T[ch]=T[pa]^(H2>>c&1)
            h2=H2^sum((T[c//4]^T[4+c%4])<<c for c in good)
            f2=F2^sum(T[c//4]<<c for c in part)
            seen.add((h2,f2));seen.add((h2,f2^sum(1<<c for c in part)))
        out.append([X,Y]);n+=1
    return out
