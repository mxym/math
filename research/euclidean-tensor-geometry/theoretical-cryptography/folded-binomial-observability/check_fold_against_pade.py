#!/usr/bin/env python3
"""Check the folding criterion against independent exact dense Padé recovery."""
from collections import defaultdict
from random import Random


def trim(f):
    while len(f) > 1 and f[-1] == 0:
        f.pop()
    return f


def mul(f, g, p):
    h = [0]*(len(f)+len(g)-1)
    for i, x in enumerate(f):
        if x:
            for j, y in enumerate(g):
                if y:
                    h[i+j] = (h[i+j]+x*y) % p
    return trim(h)


def scale(f, b):
    g = [0]*((len(f)-1)*b+1)
    for i, x in enumerate(f):
        g[b*i] = x
    return g


def dense(es, p):
    a,b = [1],[1]
    for m, e in es:
        for _ in range(abs(e)):
            # 1 - z^m, multiplied directly, without any normalized list.
            f = a if e >= 0 else b
            g = f + [0]*m
            for j, w in enumerate(f):
                g[j+m] = (g[j+m]-w) % p
            if e >= 0:
                a = g
            else:
                b = g
    return trim(a), trim(b)


def solve(r, p, n):
    i = 0
    chosen = []
    for k in range(n):
        j = next((j for j in range(i,len(r)) if r[j][k]),None)
        if j is None:
            continue
        r[i],r[j]=r[j],r[i]
        f = pow(r[i][k],-1,p)
        r[i] = [(f*x)%p for x in r[i]]
        for j in range(len(r)):
            if j != i and r[j][k]:
                c=r[j][k]
                r[j]=[(x-c*y)%p for x,y in zip(r[j],r[i])]
        chosen.append(k)
        i+=1
    if any(x[-1] for x in r[i:]):
        return None
    ans=[0]*n
    for j,k in enumerate(chosen):
        ans[k]=r[j][-1]
    return ans


def dense_predicate(p,b,es):
    u,v=dense(es,p)
    h=(max(len(u),len(v))-1)//(b-1)
    fs=[1]+[0]*(2*h)
    for n in range(1,len(fs)):
        fs[n]=(sum(x*fs[(n-j)//b] for j,x in enumerate(u) if j<=n and (n-j)%b==0)
               -sum(x*fs[n-j] for j,x in enumerate(v[1:],1) if j<=n)) % p
    rows=[[fs[n-j] for j in range(1,h+1)]+[(-fs[n])%p] for n in range(h+1,2*h+1)]
    den=solve(rows,p,h)
    if den is None:
        return False
    den=[1]+den
    num=mul(fs,den,p)[:h+1]
    num,den=trim(num),trim(den)
    return mul(mul(u,den,p),scale(num,b),p)==mul(mul(v,num,p),scale(den,b),p)


def folded(p,b,es):
    a,c=1,b
    while c%p==0:
        c//=p
        a*=p
    E=defaultdict(int)
    for m,e in es:
        while m%p==0:
            m//=p
            e*=p
        E[m]+=e
    z={}
    if c==1:
        if any(e%(a-1) for e in E.values()):
            return None
        return sorted((m,e//(1-a)) for m,e in E.items() if e)
    for m,e in E.items():
        if e:
            h=0
            while m%c==0:
                m//=c
                h+=1
            z.setdefault(m, {})[h]=e
    out=[]
    for root,seq in z.items():
        curr=0
        for h in range(max(seq)+1):
            curr=a*curr+seq.get(h,0)
            if curr:
                out.append((root*c**h,curr))
        if curr:
            return None
    return sorted(out)


def main():
    generated=zero=valid=large=0
    rng=Random(192741)
    for p in (2,3,5,7):
        for b in (2,3,4,5,6,8,9,10,12,15):
            examples=[[(1,0)],[(1,1)],[(1,1),(b,-1)],[(2,2),(4,-1)]]
            for i in range(28):
                r=[(rng.randrange(1,8),rng.choice([-2,-1,1,2]))
                   for _ in range(rng.randrange(1,4))]
                if i%2:
                    right=[(m*b,-e) for m,e in r]
                    examples.append(r+right)
                else:
                    examples.append(r)
            for es in examples:
                r=folded(p,b,es)
                got=dense_predicate(p,b,es)
                assert got==(r is not None),(p,b,es,r,got)
                generated+=1
                if r is not None:
                    zero+=1
                    u,v=dense(es,p)
                    s,t=dense(r,p)
                    assert mul(mul(u,t,p),scale(s,b),p)==mul(mul(v,s,p),scale(t,b),p)
                    valid+=1
    for p,b in ((2,6),(3,6),(5,10),(2,16),(7,49)):
        for k in range(22,42):
            m=(1<<k)+1
            r=folded(p,b,[(m,17),(b*m,-17)])
            assert r==folded(p,b,[(m,17),(m*b,-17)]) and r is not None
            # Its returned list is the known normalized (1-z^m)^17.
            v=m
            w=17
            while v%p==0:
                v//=p
                w*=p
            assert r==[(v,w)]
            large+=1
    print("Dense Padé comparisons / rational cases / reconstructed identities / large compressed folds:",
          generated,zero,valid,large)


if __name__=="__main__":
    main()
