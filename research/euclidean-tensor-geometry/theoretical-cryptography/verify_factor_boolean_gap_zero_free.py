"""Exact subset/connected-log checks for the Boolean incidence partition."""
from itertools import combinations, product
from collections import Counter
from fractions import Fraction as F
from random import Random

if not __debug__:
    raise RuntimeError("Use ordinary Python, not -O.")

R=Random(7741609)


def subset_z(E):
    m=len(E)
    z=[F(0)]*(m+1)
    for j in range(m+1):
        for S in combinations(E,j):
            u=set().union(*S)
            z[j]+=F((-2)**j,2**len(u))
    return z


def truth(n,E):
    B=[sum(1<<v for v in e) for e in E]
    return sum((-1)**sum((i&x)==i for i in B) for x in range(1<<n))


def incidence(E):
    """Use independent incidence bits and delete partially selected edges."""
    occ={}
    mark=[]
    ctr=0
    for e in E:
        ids=[]
        for v in sorted(e):
            occ.setdefault(v,[]).append(ctr)
            ids.append(ctr)
            ctr+=1
        mark.append(sum(1<<i for i in ids))
    dic={0:1}
    for ids in occ.values():
        d={}
        for it in range(1<<len(ids)):
            app=sum(1<<v for j,v in enumerate(ids) if it>>j&1)
            d[app]=1<<max(0,it.bit_count()-1)
        dic={a|b:c*w for a,c in dic.items() for b,w in d.items()}
    for m in mark:
        dic={a:c for a,c in dic.items() if (a&m) in (0,m)}
    assert len(dic)==1<<len(E)
    out=[F(0)]*(len(E)+1)
    for a,c in dic.items():
        sel=[j for j,m in enumerate(mark) if (a&m)==m]
        expect=1
        for j in sel:
            expect*=(-F(2,2**len(E[j])))
        out[len(sel)]+=c*expect
    return out


def flog(z,k):
    assert z[0]==1
    q=[F(0)]*k
    for i in range(k):
        q[i]=((i+1)*z[i+1] if i+1<len(z) else 0)-sum(
            q[j]*z[i-j] for j in range(i) if i-j<len(z))
    return [F(0)]+[v/(j+1) for j,v in enumerate(q)]


def conn(n,ar,k):
    sets=set()
    memo=set()
    def go(w,j,S,sz):
        key=w,j,frozenset(S),sz
        if key in memo:
            return
        memo.add(key)
        if not j:
            if len(S)==sz:
                sets.add(tuple(sorted(S)))
            return
        for v in ar[w]:
            U=S|{v}
            if len(U)<=sz:
                go(v,j-1,U,sz)
    for s in range(1,min(n,k)+1):
        for x in range(n):
            go(x,2*(s-1),{x},s)
    return sets


def dfs_check(E,k):
    ar=[{j for j,w in enumerate(E) if i!=j and e&w} for i,e in enumerate(E)]
    sets=conn(len(E),ar,k)
    N=len(sets)
    z=[F(0)]*(k+1)
    for S in sets:
        u=tuple(E[i] for i in S)
        for j in range(1,len(u)+1):
            for t in combinations(u,j):
                q=flog(subset_z(t),k)
                s=(-1)**(len(u)-j)
                z=[a+s*b for a,b in zip(z,q)]
    assert z==flog(subset_z(E),k)
    return N


def ratios(E):
    deg=Counter(x for t in E for x in t)
    if max(deg.values(),default=1)>3:
        return None
    sq_sin={1:F(1),2:F(1,2),3:F(1,4)}
    q=F(0)
    for t in E:
        p=F(1)
        for v in t:
            p*=sq_sin[deg[v]]
        q=max(q,F(4,4**len(t))/p)
    return q


def main():
    yes=non=inc=logs=0
    E3=[frozenset(t) for t in combinations(range(9),3)
        if sum(t)%3==0 and sum(x//3 for x in t)%3==0]
    assert truth(9,E3)==-16
    E=[frozenset(t) for t in combinations(range(3),2)]
    assert ratios(E)==1 and truth(3,E)==0
    L=[(3,E)]
    for n in range(3,10):
        M=[frozenset(x) for j in (2,3,4) for x in combinations(range(n),j)]
        for j in range(8):
            E=[]; c=Counter()
            R.shuffle(M)
            for a in M:
                if any(c[x]>=(2+j%2) for x in a) or j<4 and len(a)<3:
                    continue
                E.append(a); c.update(a)
                if len(E)==j+1:
                    break
            if E:
                L.append((n,E))
    # Explicit strict and critical examples of a cubic having a degree-3 vertex.
    L += [(10,[frozenset(x) for x in [(0,1,2),(0,3,4),(0,5,6),(1,7,8)]]),
          (12,[frozenset(x) for x in [(0,1,2),(0,3,4),(0,5,6),(1,7,8),(2,9,10)]])]
    for n,E in L:
        z=subset_z(E)
        g=truth(n,E)
        assert sum(z)*2**n==g
        if sum(map(len,E))<=16:
            assert z==incidence(E)
            inc+=1
        q=ratios(E)
        if q is not None and q<1:
            assert g>0
            yes+=1
        elif q==1:
            assert g>=0
            non+=1
        logs+=dfs_check(E,min(len(E),5))
    assert yes and non and inc and logs
    print(len(L),yes,non,inc,logs,"Boolean gap subset/zero-free instances PASS")


if __name__=="__main__":
    main()
