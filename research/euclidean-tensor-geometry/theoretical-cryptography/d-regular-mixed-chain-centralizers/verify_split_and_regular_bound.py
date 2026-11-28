"""Exhaust monomial ideals; check the split optimization independently."""
from itertools import combinations_with_replacement, product
from collections import Counter


def formula(e):
    e=tuple(sorted(e,reverse=True))
    E=e[0]
    k=e.count(E)
    lower=e[k:]
    by=Counter(lower)
    U=sum((i//2)*m*m+(i%2)*(m*m//4) for i,m in by.items())
    U+=sum(i*x*y for i,x in by.items() for j,y in by.items() if i<j)
    return sum(e)+(E//2)*(k-1)**2+(E%2)*((k-2)**2//4)+(k-1)*sum(lower)+U


def score_by_diagonal(e, a):
    # One field digit per active diagonal coordinate per level. Equality
    # constraints identify two digits even when their cyclic lengths differ.
    n=len(e)
    dd=0
    for level in range(1,max(e)+1):
        active=[i for i in range(n) if e[i]>=level]
        root=list(range(n))
        def find(i):
            while root[i]!=i:
                i=root[i]
            return i
        for i,j in product(active,repeat=2):
            if a[i][j]>=level:
                root[find(j)]=find(i)
        dd+=len({find(i) for i in active})
    return dd+sum(map(sum,a))


def admissible(e,a):
    n=len(e)
    for i,j in product(range(n),repeat=2):
        if i==j:
            continue
        x=e[i]-a[i][j]
        for l in range(n):
            if j==l:
                continue
            y=e[j]-a[j][l]
            if x+y<e[i] or (i==l and x+y<e[j]):
                return False
    return True


def small_monomial():
    reports=[]
    tested=feasible=0
    cases=[(n,e) for n in range(1,4)
           for e in combinations_with_replacement(range(1,5),n)]
    cases.extend([(4,(1,1,1,1)),(4,(1,1,1,2)),(4,(1,1,2,2))])
    for n,e in cases:
        idx=[(i,j) for i,j in product(range(n),repeat=2) if i!=j]
        best=0
        for exps in product(*(range(min(e[i],e[j])+1) for i,j in idx)):
            a=[[0]*n for _ in range(n)]
            for (i,j),v in zip(idx,exps):
                a[i][j]=v
            tested+=1
            if admissible(e,a):
                feasible+=1
                best=max(best,score_by_diagonal(e,a))
        assert best==formula(e),(e,best,formula(e))
        reports.append(best)
    return len(cases),tested,feasible,sum(reports)


def split_score(e,v):
    u=[x-y for x,y in zip(e,v)]
    vals=sorted(v)[:-1]
    other=sorted(u)[:-1]
    return sum(e)+sum(min(x,y) for x in vals for y in other)


def closed_witness(e):
    E=max(e)
    v=[x//2 for x in e]
    for j in sorted(set(e)):
        inds=[i for i,x in enumerate(e) if x==j]
        if j%2:
            if j!=E:
                plus=len(inds)//2
            elif len(inds)==1:
                plus=0
            else:
                plus=1+(len(inds)-2)//2
            for i in inds[:plus]:
                v[i]+=1
    return v


def split_checks():
    types=trials=0
    for n in range(1,6):
        for e in combinations_with_replacement(range(1,6),n):
            target=formula(e)
            witness=closed_witness(e)
            assert split_score(e,witness)==target
            u=[x-y for x,y in zip(e,witness)]
            a=[[0 if i==j else min(witness[i],u[j]) for j in range(n)]
                for i in range(n)]
            assert admissible(e,a) and score_by_diagonal(e,a)==target
            best=0
            for v in product(*(range(x+1) for x in e)):
                score=split_score(e,v)
                best=max(best,score)
                trials+=1
            assert best==target
            types+=1
    large=[(1,1,3,3,4,5,9,9,9), (18,19,19,25,25,25,25,25),
           (1,)*10+(2,)*4+(21,), (1,)*20, (10,)*14+(11,)*13]
    for e in large:
        assert split_score(e,closed_witness(e))==formula(e)
    return types,trials,len(large)

def profiles(n, cap, least=1):
    if not n:
        yield ()
    if n and cap:
        for first in range(least,n+1):
            for tail in profiles(n-first,cap-1,first):
                yield (first,)+tail


def sharp(N,d):
    h,r=divmod(N,2*d)
    return N+h*(d-1)**2+max(0,r-2)**2//4


def budget_checks():
    tested=equality=global_cases=0
    for d in range(1,9):
        one=[0]
        many=[0]
        for N in range(1,34):
            best=0
            for e in profiles(N,d):
                v=formula(e)
                assert 2*d*v<=(d*d+1)*N
                is_eq=2*d*v==(d*d+1)*N
                wanted=d==1 or (len(e)==d and len(set(e))==1 and e[0]%2==0)
                assert is_eq==wanted
                tested+=1
                equality+=is_eq
                best=max(best,v)
            one.append(best)
            many.append(max(one[i]+many[N-i] for i in range(1,N+1)))
            assert best==many[-1]==sharp(N,d),(N,d,best,many[-1])
            global_cases+=1
    return tested,equality,global_cases


def actual_witnesses():
    checks=basissize=0
    for N,d in [(1,3),(3,6),(5,2),(10,3),(17,4),(16,4),(19,3)]:
        h,r=divmod(N,2*d)
        p,q=r//2,(r+1)//2
        # Put the two partial subsets at opposite ends, maximizing their
        # union so that exactly d Jordan blocks occur whenever d <= N.
        parts=[(h+int(i<p),h+int(i>=d-q)) for i in range(d)]
        parts=[(v,u) for v,u in parts if v+u]
        n=len(parts)
        assert n==min(N,d)
        e=[v+u for v,u in parts]
        starts=[sum(e[:j]) for j in range(n)]
        a=[[0 if i==j else min(parts[i][0],parts[j][1]) for j in range(n)]
             for i in range(n)]
        def block(i,j,s):
            return sum(1<<((starts[i]+s+x)*N+(starts[j]+x))
                       for x in range(min(e[i]-s,e[j]))) if s<e[i] else 0
        generators=[block(i,j,s) for i,j in product(range(n),repeat=2)
                    if i!=j for s in range(e[i]-a[i][j],e[i])]
        for l in range(1,max(e)+1):
            unseen={i for i in range(n) if e[i]>=l}
            while unseen:
                found={min(unseen)}
                while True:
                    B=found | {j for i in found for j in unseen
                               if max(a[i][j],a[j][i])>=l}
                    if B==found:
                        break
                    found=B
                generators.append(sum(block(i,i,l-1) for i in found))
                unseen-=found
        def matmul(x,y):
            rows=[(y>>(i*N))&((1<<N)-1) for i in range(N)]
            out=0
            for i in range(N):
                v=x>>(i*N)&((1<<N)-1)
                row=0
                while v:
                    b=v&-v
                    row^=rows[b.bit_length()-1]
                    v^=b
                out|=row<<(i*N)
            return out
        assert all(matmul(x,y)==matmul(y,x) for x,y in product(generators,repeat=2))
        echelon={}
        def reduce(x):
            while x and x.bit_length() in echelon:
                x^=echelon[x.bit_length()]
            return x
        for x in generators:
            x=reduce(x)
            if x:
                echelon[x.bit_length()]=x
        T=sum(block(i,i,1) for i in range(n))
        assert reduce(T)==0
        assert len(echelon)==sharp(N,d)
        checks+=1
        basissize+=len(echelon)
    return checks,basissize


if __name__=="__main__":
    print("monomial types/valuation arrays/admissible arrays/sum of maxima:",*small_monomial())
    print("split types/configurations/larger witnesses:",*split_checks())
    print("Jordan types/linear-ratio equalities/global exact bounds:",*budget_checks())
    print("actual nilpotent-containing matrix algebras/total explicit dimension:",*actual_witnesses())
