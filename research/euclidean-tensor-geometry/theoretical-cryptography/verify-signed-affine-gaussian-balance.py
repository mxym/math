#!/usr/bin/env python3
"""Exact finite replay for signed affine forward balance (standard library)."""
from collections import Counter
from itertools import product
from math import comb
from random import Random

D = 32

def bit(x):
    return x.bit_count() & 1

def tidy(a):
    return {k:v for k,v in a.items() if v}

def walsh(table):
    # Bit positions are in little-endian order.
    H = len(table)
    assert H and not H & (H - 1) and D % H == 0
    coeffs = [D // H * sum(y * (-1)**bit(x & a)
             for x,y in enumerate(table)) for a in range(H)]
    b = sum(abs(x) for x in coeffs[1:]) - coeffs[0]
    coords = [(0,1)] * max(0,-b)
    for a,v in enumerate(coeffs[1:],1):
        coords.extend([(a,int(v>0))]*(2*abs(v)))
    return coords,max(b,0)

def weight(coords, x):
    return sum((bit(mask&x)^c)*m for (mask,c),m in coords.items())

def clause(C, x):
    return int(any(((x >> (abs(lit)-1)) & 1) == (lit > 0) for lit in C))

def count(F,n):
    return sum(all(clause(C,x) for C in F) for x in range(1<<n))

def spec(n,F,G,split):
    # A condition is (scope, predicate on its local integer).
    conditions = []
    v = n+1 if not split else 1
    sel = n if not split else 0
    occurring = [[] for _ in range(n)]
    selectors = [sel]
    for b,formula in enumerate((F,G)):
        for C in formula:
            orig = sorted(set(abs(lit)-1 for lit in C))
            if split:
                indices = list(range(v,v+len(orig)))
                for o,i in zip(orig,indices):
                    occurring[o].append(i)
                ss = v+len(orig)
                selectors.append(ss)
                v = ss+1
            else:
                indices,ss = orig,sel
            lcl = tuple((1 if l>0 else -1)*(orig.index(abs(l)-1)+1) for l in C)
            def rule(x,lcl=lcl,b=b,r=len(orig)):
                return int(((x>>r)&1) != b or clause(lcl,x))
            conditions.append((indices+[ss],rule))
    if split:
        for o in range(n):
            if not occurring[o]:
                occurring[o].append(v)
                v += 1
        for path in [selectors]+occurring:
            for a,b in zip(path,path[1:]):
                conditions.append(([a,b],lambda x: int(x in (0,3))))
    return conditions,v,sel

def instance(n,F,G,split):
    scopes,v,sel = spec(n,F,G,split)
    out = Counter()
    locals_ = []
    B = len(scopes)+v
    for j,(S,p) in enumerate(scopes):
        H = 1 << len(S)
        local,add = walsh([t*p(x) for t in (0,1) for x in range(H)])
        T = S+[v+j]
        lifted = Counter((sum(1<<T[i] for i in range(len(T)) if mask>>i&1),c)
                         for mask,c in local)
        out.update(lifted)
        locals_.append(lifted)
        B += add
    k = v+len(scopes)
    for i in range(k):
        out[(1<<i,0)] += 1
        out[(1<<i,1)] += 1
    sign = (1<<sel) | (((1<<k)-1)^((1<<v)-1))
    gap = count(F,n)-count(G,n)
    rhs = tidy({B+D*i:gap*(-1)**i*comb(len(scopes),i)
                for i in range(len(scopes)+1)})
    return out,k,sign,rhs,locals_,v,sel

def eval_stats(n,F,G):
    C,k,s,rhs,_,_,_ = instance(n,F,G,False)
    p = Counter()
    # Enumerate the original affine words, then construct the homogenized
    # linear codes independently by explicit sets of binary words.
    physical = list(C.elements())
    bvec = sum(c<<i for i,(m,c) in enumerate(physical))
    def linear(x):
        return sum(bit(m&x)<<i for i,(m,c) in enumerate(physical))
    H = {linear(x) for x in range(1<<k) if not bit(s&x)}
    assert len(H) == 1<<(k-1)
    z = s & -s
    foot = 1<<len(physical)
    W = []
    for b in (0,1):
        added = {foot ^ bvec ^ (linear(z) if b else 0) ^ y for y in H}
        code = H|added
        assert len(code)==1<<k
        W.append(Counter(c.bit_count() for c in code))
    for x in range(1<<k):
        a = weight(C,x)
        assert a == (linear(x)^bvec).bit_count()
        p[a] += (-1)**bit(s&x)
    assert tidy(p) == rhs
    assert tidy({j:W[0][j]-W[1][j] for j in W[0].keys()|W[1].keys()}) == {
         j+1:a for j,a in rhs.items()}

def split_stats(n,F,G):
    C,k,s,rhs,loc,v,sel = instance(n,F,G,True)
    # Contract auxiliary t variables separately using the actual compiled
    # coordinate lists, without checking the predicates inside this sum.
    p = Counter()
    for x in range(1<<v):
        q = Counter({k:(-1)**((x>>sel)&1)})
        for j,L in enumerate(loc):
            a,b = weight(L,x),weight(L,x|(1<<(v+j)))
            if a==b:
                q.clear()
                break
            child = Counter()
            for i,h in q.items():
                child[i+a] += h
                child[i+b] -= h
            q = child
        p.update(q)
    assert tidy(p)==rhs
    assert max(m.bit_count() for m,_ in C)<=5
    occurrences = [sum(t for (mask,_),t in C.items() if mask&(1<<j))
                   for j in range(k)]
    assert max(occurrences)<=6*32*31+2

def merge(f,g):
    # Join contraction on a boundary with two still-open output parities.
    out = Counter()
    for (p,i),a in f.items():
        for (q,j),b in g.items():
            out[(p^q,i+j)] += a*b
    return out

def parity_join_check():
    # Two large-degree coordinates can remain in every join bag. Each
    # variable's closed private pair contributes the same one to weight.
    R = Random(204026)
    fixtures = 0
    for n in range(1,13):
        for _ in range(8):
            masks = [R.randrange(4) for _ in range(n)]
            signs = [R.randrange(2) for _ in range(n)]
            cs = R.randrange(4)
            leaf = [Counter({(0,1):1}) for _ in range(n)]
            for i in range(n):
                leaf[i][(masks[i],1)] += (-1)**signs[i]
            while len(leaf)>1:
                front = [merge(leaf[i],leaf[i+1]) for i in range(0,len(leaf)-1,2)]
                if len(leaf)%2:
                    front.append(leaf[-1])
                leaf = front
            value = Counter()
            for (p,d),a in leaf[0].items():
                value[d+(p^cs).bit_count()] += a
            expect = Counter()
            for x in range(1<<n):
                p = cs
                sig = 0
                for i in range(n):
                    if x>>i&1:
                        p ^= masks[i]
                        sig ^= signs[i]
                expect[n+p.bit_count()] += (-1)**sig
            assert tidy(value)==tidy(expect)
            fixtures += 1
    return fixtures

def accidental_root():
    C=Counter(((2,1),(3,0),(1,0),(2,1),(3,0)))
    p=Counter()
    for x in range(4):
        p[weight(C,x)] += (-1)**(x&1)
    assert tidy(p)=={1:-1,2:2,5:-1}
    from fractions import Fraction
    assert sum(a*Fraction(1,2)**j for j,a in p.items())<0
    assert sum(a*Fraction(3,4)**j for j,a in p.items())>0

def from_truth(z):
    # Integer monomial masks in the algebraic normal form of a
    # Boolean function of the two formula variables.
    b=[(z>>i)&1 for i in range(4)]
    return [i for i in range(4) if bit(sum(b[j]<<j for j in range(4) if j&i==j))]

def phase_fixture(r,A,B):
    q = r//2
    const,coords = 0,Counter()
    selector,f,g,out=4,8,16,32
    polys = [from_truth(A)+[f],from_truth(B)+[g],
             [out,f,selector|f,selector|g],[out,0]]
    for j,P in enumerate(polys):
        marker=1<<(6+j)
        for v in P:
            S=v|marker
            k=S.bit_count()
            mul=q//(1<<(k-1))
            assert q%(1<<(k-1))==0 and 1<=k<=3
            a=S
            while a:
                positive=(a.bit_count()%2==1)
                coords[(a,int(not positive))] += mul
                const += mul*(not positive)
                a=(a-1)&S
    for j in range(10):
        coords[(1<<j,0)] += 1
        coords[(1<<j,1)] += 1
        const += 1
    lhs=Counter()
    # Reduce in Z[Y]/(Y^q+1), the primitive 2q-th cyclotomic ring.
    for x in range(1024):
        h=weight(coords,x)
        lhs[h%q] += (-1)**(bool(selector&x)+h//q)
    rhs=(A.bit_count()-B.bit_count())*(1<<len(polys))*(-1)**(const//q)
    assert tidy(lhs)==({const%q:rhs} if rhs else {})

def cmul(a,b):
    return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]

I=((1,0),(0,1),(-1,0),(0,-1))

def gauss(Q,vars):
    s=(1,0)
    P=Counter(Q)
    while vars:
        odd=next((x for x in vars if P[x]%2),0)
        if odd:
            a=P.pop(odd)%4
            S=[y for y in vars if y!=odd and P[odd|y]%4]
            for y in S:
                assert P.pop(odd|y)%4==2
                P[y]-=a
            for i,x in enumerate(S):
                for y in S[:i]:
                    P[x|y]+=2*a
            s=cmul(s,(1,I[a][1]))
            vars.remove(odd)
        else:
            pair=next(((x,y) for x in vars for y in vars if x<y and P[x|y]%4),None)
            if pair is None:
                return (0,0) if any(P[x]%4 for x in vars) else cmul(
                       s,cmul((1<<len(vars),0),I[P[0]%4]))
            x,y=pair
            assert P.pop(x|y)%4==2
            rem=[z for z in vars if z!=x and z!=y]
            a,b=[0] if P.pop(x,0)%4 else [],[0] if P.pop(y,0)%4 else []
            for z in rem:
                if P.pop(x|z,0)%4:
                    a.append(z)
                if P.pop(y|z,0)%4:
                    b.append(z)
            for u in a:
                for v in b:
                    P[u|v]+=2
            s=cmul(s,(2,0))
            vars=rem
    return cmul(s,I[P[0]%4])

def gauss_cases():
    R=Random(1729)
    total=0
    for n in range(1,9):
        for _ in range(36):
            cs=Counter((R.randrange(1<<n),R.randrange(2)) for i in range(15))
            vars=[1<<j for j in range(n)]
            p=Counter()
            for (mask,c),m in cs.items():
                p[0]+=m*c
                S=[x for x in vars if mask&x]
                for i,x in enumerate(S):
                    p[x]+=m*(1-2*c)
                    for y in S[:i]:
                        p[x|y]-=2*m*(1-2*c)
            for x in range(1<<n):
                assert sum(h for m,h in p.items() if m&x==m)%4 == weight(cs,x)%4
            e=[I[weight(cs,x)%4] for x in range(1<<n)]
            assert gauss(p,vars)==tuple(map(sum,zip(*e)))
            total+=1
    return total

def main():
    tables=0
    for r in range(4):
        for table in product((0,1),repeat=1<<r):
            c,B=walsh(table)
            assert [weight(Counter(c),x) for x in range(len(table))] == [
               B+D*f for f in table]
            tables+=1
    localrows=0
    for n in range(1,4):
        for s in (0,1):
            for ll in range(1,4):
                for C in product([l for l in range(-n,n+1) if l],repeat=ll):
                    coords,B=walsh([t*int(u!=s or clause(C,x))
                         for t in (0,1) for u in (0,1) for x in range(1<<n)])
                    for t,u,x in product((0,1),(0,1),range(1<<n)):
                        assert weight(Counter(coords),x|(u<<n)|(t<<(n+1))) == (
                           B+D*t*int(u!=s or clause(C,x)))
                        localrows += 1
    exhaustive = [
        (1,(),()),
        (1,((1,),),((-1,),)),
        (1,((1,),(-1,)),()),
        (2,((1,2),),((1,-2),)),
        (2,((1,),(-1,)),((2,),(-2,))),
        (2,((1,),),((1,),(-2,))),
        (2,((1,1),),((1,1),)),
    ]
    R = Random(2601128)
    for _ in range(240):
        n = R.randrange(1,4)
        ff = []
        li = [v for v in range(-n,n+1) if v]
        for j in range(2):
            ff.append(tuple(tuple(R.choice(li) for _ in range(R.randrange(1,4)))
                            for _ in range(R.randrange(3))))
        exhaustive.append((n,*ff))
    for x in exhaustive:
        eval_stats(*x)
    for x in exhaustive[:87]:
        split_stats(*x)
    joins=parity_join_check()
    accidental_root()
    orders=0
    for r in (8,16,32):
        for a,b in [(0,0),(0,15),(15,0),(3,5),(4,3),(9,10),(8,8),(7,15),(3,2),(14,0)]:
            phase_fixture(r,a,b)
            orders+=1
    phases=gauss_cases()
    print("PASS: Walsh tables, local evaluations, exhaustive affine/homogeneous cases, copy paths, parity joins, cyclotomic pairs, Gauss sums:",
          tables,localrows,len(exhaustive),87,joins,orders,phases)

if __name__ == "__main__":
    main()
