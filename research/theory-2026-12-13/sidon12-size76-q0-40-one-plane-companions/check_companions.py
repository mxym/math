"""Signed cuts D = 6 and 10 when one 12-cell contains three planes."""
from itertools import combinations
from collections import Counter
from functools import reduce
from operator import xor

B=[x for x in range(4)]+[64+(x<<2) for x in range(4)]+[128+(x<<4) for x in range(4)]
templates=[[1,4,16,96],[1,4,16,10],[1,4,16,42],
           [5,10,64,16],[1,2,4,16],[1,4,16,64]]

def bit(x,t):
    return (x&t).bit_count()%2

def span(basis):
    v=[0]
    for x in basis: v+=[x^y for y in v]
    assert len(set(v))==len(v)
    return v

def fw(g):
    f=g[:]
    a=1
    while a<len(g):
        for j in range(len(g)):
            if (j&a)==0:f[j],f[j+a]=f[j]+f[j+a],f[j]-f[j+a]
        a*=2
    return f



def rank(L):
    v={0}
    for x in L:
        if x not in v:v|={x^y for y in v}
    return len(v).bit_length()-1
def usable(F,g):
    return [i for i in range(1,256) if F[i]==0 and not g[i]]
def decomp1(F,g):
    U=usable(F,g)
    V=set(U); R=set()
    for a,b,c in combinations(U,3):
        x=tuple(sorted((a,b,c,a^b,b^c,a^c)))
        if len(set(x))==6 and set(x)<=V:R.add(x)
    for x,y in combinations(sorted(R),2):
        if set(x)&set(y) or any(not g[a^b] for a in x for b in y):continue
        z=reduce(xor,x+y)
        for a in U:
            b=a^z
            if a<b and b in V and g[a^b] and all(w not in x+y and all(g[w^c]for c in x+y)for w in (a,b)):
                h=x+y+(a,b)
                if rank(h)==7:yield h


def decomp3(F,g):
    U=usable(F,g)
    V=set(U); R=set()
    for a,b,c in combinations(U,3):
        x=tuple(sorted((a,b,c,a^b,b^c,a^c)))
        if len(set(x))==6 and set(x)<=V:R.add(x)
    R=sorted(R)
    by={}
    for i,x in enumerate(R):by.setdefault(reduce(xor,x),[]).append(i)
    for i,x in enumerate(R):
        for j in range(i+1,len(R)):
            y=R[j]
            if set(x)&set(y) or any(not g[a^b]for a in x for b in y):continue
            for k in by.get(reduce(xor,x+y),[]):
                if k<=j:continue
                z=R[k]
                if set(x+y)&set(z) or any(not g[a^b]for a in x+y for b in z):continue
                h=x+y+z
                if rank(h)==8:yield h
def pairsF(G,H):
    v=fw([64*int(t in H)+16*G[t]+128*(t==0)for t in range(256)])
    if not(v[0]==256*12 and all(x%512==0 and x in(0,512,1024)for x in v[1:])):return None
    return Counter({i:x//512 for i,x in enumerate(v) if i and x})



def groupgens():
    gens=[]
    for i in range(3):
        a,b=1<<(2*i),2<<(2*i)
        gens.append([x^((a^b)if bool(x&a)!=bool(x&b)else 0) for x in range(256)])
        gens.append([x^(a if x&b else 0)for x in range(256)])
        # independently shift origins along block i
        for c in (a,b):
            row=[x^(c if (bool(x&64)*((i==0)^(i==1)) ^ bool(x&128)*((i==0)^(i==2))) else 0)for x in range(256)]
            gens.append(row)
    for p in ((1,0,2),(0,2,1)):
        R=[0,64,128]
        v=R[p[0]]^R[p[1]]
        w=R[p[0]]^R[p[2]]
        gens.append([sum(((x>>(2*j))&3)<<(2*p[j])for j in range(3))^(v if x&64 else 0)^(w if x&128 else 0) for x in range(256)])
    for g in gens:
        assert len(set(g))==256
        assert all(g[x^e]==g[x]^g[e] for x in range(256) for e in (1,2,4,8,16,32,64,128))
        assert any({g[x]^y for x in B}==set(B) for y in B)
    return gens

gens=groupgens()

def all4():
    # Most significant leading bits, all other pivot positions zero.
    for pivots in combinations(range(8),4):
        rows=[1<<d for d in pivots]
        free=[(i,j) for i,d in enumerate(pivots) for j in range(d) if j not in pivots]
        def go(k):
            if k==len(free):
                yield tuple(sorted(span(rows)))
            else:
                i,j=free[k]
                yield from go(k+1)
                rows[i]^=1<<j
                yield from go(k+1)
                rows[i]^=1<<j
        yield from go(0)

def coverage():
    # Generate all images of the six templates; compare to literal RREF.
    covered=set()
    for idx,h in enumerate(templates):
        start=tuple(sorted(span(h)))
        R=[start]
        assert start not in covered
        covered.add(start)
        for H in R:
            for g in gens:
                T=tuple(sorted(g[x] for x in H))
                if T not in covered:
                    R.append(T);covered.add(T)
        print("template",idx+1,"size",len(R))
    raw=ok=0
    for H in all4():
        raw+=1
        # Each point needs at least one other point in its coset.
        W=set(H)
        if not all(any(i!=j and i^j in W for j in B)for i in B):
            continue
        ok+=1
        covered.remove(H)
    assert not covered and raw==200787
    print("rank 4 RREF",raw,"admissible supports",ok)

def signs(H):
    m=span(H)
    masks=[x | sum(((x>>i)&(x>>j)&1)<<n for n,(i,j) in
                    enumerate(combinations(range(4),2),4)) for x in range(16)]
    for s in range(1024):
        vals=[1-2*bit(s,x)for x in masks]
        if sum(vals)!=4 or any(abs(a)!=4 for a in fw(vals)):continue
        J=[0]*256
        for i,x in enumerate(m):J[x]=vals[i]
        yield s,J

def two():
    seen=set()
    for a,b in combinations(range(1,256),2):
        if (a,b)in seen:continue
        R=[(a,b)]
        seen.add((a,b))
        for x,y in R:
            for g in gens:
                r=tuple(sorted((g[x],g[y])))
                if r not in seen:seen.add(r);R.append(r)
        print("rank 2 positive pair",a,b,"size",len(R))
        J=[0]*256
        J[0]=J[a]=J[b]=1
        J[a^b]=-1
        yield (a,b),J
    assert len(seen)==32385
    print("rank 2 covered",len(seen))

def pairs(S):
    return Counter(x^y for x,y in combinations(S,2))

def spectrum(S):
    return fw([int(x in S) for x in range(256)])
f=spectrum(B)
m=pairs(B)

def positive():
    for p,S in [(3,B),(1,[192,132,8,12,1,17,33,49,66,22,42,62])]:
        F=spectrum(S)
        assert rank([x^S[0] for x in S])==8 and reduce(xor,S)==0
        assert sum(1 for a,b,c,d in combinations(S,4)if a^b^c^d==0)==p
        h={t for t in range(1,256)if abs(F[t])==8}
        g=[x//4%2 for x in F]
        search=(decomp3 if p==3 else decomp1)
        assert [set(w) for w in search([int(i not in h)for i in range(256)],g)]==[h]
        assert pairsF(g,h)==pairs(S)
        print("control",p,"high",len(h),"pairs",sum(pairs(S).values()))

def search(label,D,items):
    C=Counter()
    for code,J in items:
        C["all"]+=1
        d=[(1 if D==6 else 2)*sum(J[i^j] for i in B)-1 for j in B]
        if min(d)<1:continue
        C["row"]+=1
        # sum d = 12 + 2*(D-3-p)
        assert sum(d)%2==0
        p=D+3-sum(d)//2
        if not 0<=p<=3:continue
        assert p in (1,3)
        C["planes"]+=1
        T=fw(J)
        assert all(abs(x)==(4 if D==6 else 2)for x in T)
        g=[(f[t]//4%2)^(T[t]<0)for t in range(256)]
        if sum(g)!=136-8*p:continue
        C["weight"]+=1
        if any(g[t]for t in range(1,256)if abs(f[t])==8):continue
        if sum(x!=0 for x in fw([1-2*a for a in g]))!=64:continue
        C["parity"]+=1
        items2=list((decomp3 if p==3 else decomp1)(f,g))
        C["systems"]+=len(items2)
        print("sign",label,code,"p",p,"eligible",len(usable(f,g)),"systems",len(items2))
        for high in items2:
            q=pairsF(g,set(high))
            if q is None:
                C["invalid"]+=1;continue
            if max((m+q).values())>2:
                C["over"]+=1;continue
            C["open"]+=1
            print("OPEN",label,code,*high)
    print("counts",label,*(C[k] for k in ("all","row","planes","weight","parity","systems","invalid","over","open")))
    assert C["all"]==(280 if D==6 else 46) and C["open"]==0
    return C

positive()
coverage()
six=sum((search(i+1,6,signs(H))for i,H in enumerate(templates)),Counter())
ten=search(0,10,two())
assert (six['parity'],six['systems'])==(14,0)
assert (ten['parity'],ten['systems'],ten['invalid'],ten['over'])==(2,212,180,32)
print("PASS")
