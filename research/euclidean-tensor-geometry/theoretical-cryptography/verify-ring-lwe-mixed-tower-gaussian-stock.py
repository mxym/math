#!/usr/bin/env python3
"""Exact checks for the supplied-ideal mixed ramified tower formulas."""
from fractions import Fraction
from itertools import product
from math import comb, gcd, prod
import random


def vecs(p, f):
    return tuple(product(range(p), repeat=f))


def add(p, u, v, a=1):
    return tuple((x + a*y) % p for x, y in zip(u, v))


def inv_pascal(p, moment):
    return tuple(tuple(sum(((-1)**(j-b))*comb(j,b)*moment[j][i]
                           for j in range(b,p)) % p
                       for i in range(len(moment[0]))) for b in range(p))


def make_local(p, fs, ds, W):
    alph = tuple(vecs(p, f) for f in fs)
    low = tuple(i for i,d in enumerate(ds) if d+1 <= p-d)
    high = tuple(i for i in range(len(ds)) if i not in low)
    ll = tuple(product(*(alph[i] for i in low)))
    zero = tuple((0,)*fs[i] for i in low for _ in range(ds[i]+1))
    hi_choices = [tuple(product(*(alph[i] for _ in range(p-ds[i])))) for i in high]
    tabs, groups = {}, {}
    for hs in product(*hi_choices):
        hi = {i: inv_pascal(p, ((0,)*fs[i],)*ds[i]+ms) for i,ms in zip(high,hs)}

        def pack(b, ls, hi=hi):
            out = [None]*len(fs)
            for i,v in zip(low,ls):
                out[i] = v
            for i in high:
                out[i] = hi[i][b]
            return tuple(out)

        def advance(b, state, ls):
            out, k = [], 0
            for i,v in zip(low,ls):
                for a in range(ds[i]+1):
                    out.append(add(p,state[k],v,comb(b,a)))
                    k += 1
            return tuple(out)

        layers = [{zero:1}]
        for b in range(p):
            new = {}
            for q,w in layers[-1].items():
                for ls in ll:
                    s = advance(b,q,ls)
                    new[s] = new.get(s,0)+w*W[b][pack(b,ls)]
            layers.append(new)
        hword = tuple(hi[i] for i in high)
        tabs[hword] = layers
        for state,num in layers[-1].items():
            out = [None]*len(fs)
            k = 0
            for i in low:
                if any(any(v) for v in state[k:k+ds[i]]):
                    break
                out[i] = state[k+ds[i]]
                k += ds[i]+1
            else:
                for i,ms in zip(high,hs):
                    out[i] = ms[0]
                c = tuple(out)
                groups[c] = groups.get(c,0)+num

    def conditional(word, c):
        probs = 1
        key = tuple(tuple(z[i] for z in word) for i in high)
        layers = tabs[key]
        prev = zero
        steps = []
        for b,z in enumerate(word):
            nxt = advance(b,prev,tuple(z[i] for i in low))
            steps.append((prev,nxt))
            prev = nxt
        # Probability of selecting this high part, followed by probabilities
        # of selecting each low transition in reverse order.
        probs = Fraction(layers[-1][prev], groups[c])
        for b,(prev,nxt) in reversed(tuple(enumerate(steps))):
            probs *= Fraction(layers[b][prev]*W[b][word[b]], layers[b+1][nxt])
        return probs
    return groups, conditional


def moment_word(p, fs, word, ds):
    return tuple(tuple(sum(comb(b,d)*word[b][i][j] for b in range(len(word))) % p
                       for j in range(f)) for i,(f,d) in enumerate(zip(fs,ds)))


def in_code(p, fs, word, depths):
    for i,(f,d) in enumerate(zip(fs,depths)):
        for a in range(d):
            for j in range(f):
                if sum(comb(b,a)*word[b][i][j] for b in range(len(word))) % p:
                    return False
    return True


def tree(p, fs, depths, W):
    r = len(W)
    if not any(depths):
        sizes = [sum(tab.values()) for tab in W]
        Z = prod(sizes)
        return Z, lambda word: Fraction(prod(tab[z] for tab,z in zip(W,word)),Z)
    assert r % p == 0
    m = r//p
    ds = tuple(v//m for v in depths)
    loc = [make_local(p,fs,ds,[W[j+b*m] for b in range(p)]) for j in range(m)]
    Z, choose = tree(p,fs,tuple(v%m for v in depths),[tab for tab,_ in loc])

    def report(word):
        cols = [tuple(word[j+b*m] for b in range(p)) for j in range(m)]
        filtered = tuple(moment_word(p,fs,col,ds) for col in cols)
        return choose(filtered)*prod(prob(col,c) for (_,prob),col,c in zip(loc,cols,filtered))
    return Z, report


def crt_checks():
    cases = {
        (2,(1,2),4):[(0,0),(0,1),(1,2),(2,1),(2,3),(3,2),(3,3)],
        (2,(1,1),8):[(1,1),(1,7),(3,6),(5,2),(6,5),(7,7)],
        (3,(1,1),3):list(product(range(3),repeat=2)),
        (3,(2,1),3):[(0,2),(1,0),(1,2),(2,1),(2,2)],
        (5,(1,),5):[(1,),(2,),(3,),(4,)]
    }
    rng = random.Random(61019)
    checked, allowed = 0,0
    for (p,fs,r),depths in cases.items():
        alph = tuple(product(*(vecs(p,f) for f in fs)))
        W = [{z:rng.randint(1,19) for z in alph} for _ in range(r)]
        for dep in depths:
            Z,F = tree(p,fs,dep,W)
            brut = 0
            for word in product(alph,repeat=r):
                if in_code(p,fs,word,dep):
                    raw = prod(tab[z] for tab,z in zip(W,word))
                    brut += raw
                    assert F(word) == Fraction(raw,Z)
                    allowed += 1
                checked += 1
            assert Z == brut
    # A local check across one low + one high component at p=5.
    p=5
    fs,ds=(1,1),(1,3)
    alph=tuple(product(vecs(p,1),repeat=2))
    W=[{z:rng.randint(1,20) for z in alph} for _ in range(p)]
    count, how=make_local(p,fs,ds,W)
    independent={}
    for free in product(range(p),repeat=6):
        # Build each polynomial directly in powers of (X-1), then
        # compute standard coefficients by polynomial multiplication.
        cols=[]
        for d,v in [(1,(0,)+free[:4]),(3,(0,0,0)+free[4:])]:
            coef=[0]*p
            cur=[1]
            for a,g in enumerate(v):
                for j,ch in enumerate(cur): coef[j]=(coef[j]+g*ch)%p
                nxt=[0]*(len(cur)+1)
                for j,ch in enumerate(cur):
                    nxt[j]-=ch
                    nxt[j+1]+=ch
                cur=nxt
            cols.append(coef)
        word=tuple(((a,),(b,)) for a,b in zip(*cols))
        c=((free[0],),(free[4],))
        raw=prod(W[b][z] for b,z in enumerate(word))
        independent[c]=independent.get(c,0)+raw
        assert how(word,c)==Fraction(raw,count[c])
    assert count==independent
    return checked,allowed,len(count)


def mobius(n):
    distinct,p=0,2
    while p*p<=n:
        if n%p==0:
            n//=p
            distinct+=1
            if n%p==0:
                return 0
        p+=1
    return (-1)**(distinct+(n>1))


def trace(n,a):
    return sum(d*mobius(n//d) for d in range(1,gcd(n,a)+1)
               if n%d==0 and a%d==0)


def trace_checks():
    checked, packed = 0,0
    rng = random.Random(115)
    for M,p,h,h0 in [(1,2,5,1),(3,2,3,1),(7,2,4,1),(8,3,2,1),
                     (5,3,3,2),(15,2,4,2),(8,5,2,1),(9,5,2,1)]:
        r=p**(h-h0)
        for a in range(-3,6):
            for e in range(-2*r,2*r+1):
                # Relative comparison includes differences of different blocks:
                # if a quotient exponent changes but e is not divisible by r,
                # the complete relative trace is still zero.
                t=trace(M,a)*trace(p**h,e)
                want=0 if e%r else r*trace(M,a)*trace(p**h0,e//r)
                assert t == want
                checked+=1
        for _ in range(15):
            # Comparing the two exact base norms, with a nontrivial trace Gram.
            coeff=[tuple(rng.randrange(-4,5) for _ in range(3)) for j in range(p)]
            sumcoeff=tuple(sum(v[i] for v in coeff) for i in range(3))
            G=[[trace(M,i-j) for j in range(3)] for i in range(3)]
            def inner(x,y):
                return sum(G[i][j]*x[i]*y[j] for i in range(3) for j in range(3))
            t=sum(inner(x,y)*trace(p,i-j) for i,x in enumerate(coeff) for j,y in enumerate(coeff))
            u=p*sum(inner(x,x) for x in coeff)-inner(sumcoeff,sumcoeff)
            assert t==u
            lab=tuple(v%p for v in sumcoeff)
            delta=tuple((u-v)//p for u,v in zip(lab,sumcoeff))
            adjusted=[tuple(a+b for a,b in zip(x,delta)) for x in coeff]
            assert tuple(map(sum,zip(*adjusted)))==lab
            assert all(tuple(a-b for a,b in zip(x,adjusted[-1]))
                       ==tuple(a-b for a,b in zip(y,coeff[-1]))
                       for x,y in zip(adjusted,coeff))
            packed+=1
    # Carryless multiplication of the two degree-three factors in F2.
    lhs=(1<<3)|(1<<1)|1
    rhs=(1<<3)|(1<<2)|1
    c=0
    for i in range(4):
        if rhs>>i&1:
            c^=lhs<<i
    assert c==sum(1<<i for i in range(7))
    assert all(x.bit_count()%2 for x in [lhs,rhs])  # no root 1 (no root 0 either)
    assert all(x&1 for x in [lhs,rhs])
    return checked,packed


def checksum_checks():
    rng=random.Random(803)
    cases=0
    for p,maxcoord in [(2,2),(3,2),(4,1)]:
        labels=tuple(product(range(-maxcoord,maxcoord+1),repeat=2))
        W=[]
        for j in range(p):
            X,Y=rng.randint(-1,1),rng.randint(-1,1)
            W.append({(a,b):Fraction(1,2**(2*((a-X)**2+(b-Y)**2)+(a-X)*(b-Y)))
                      for a,b in labels})
        F={(0,0):Fraction(1)}
        for tab in W:
            F2={}
            for (u,v),a in F.items():
                for (x,y),b in tab.items():
                    t=(u+x,v+y)
                    F2[t]=F2.get(t,Fraction(0))+a*b
            F=F2
        G={}
        for word in product(labels,repeat=p):
            k=tuple(map(sum,zip(*word)))
            G[k]=G.get(k,Fraction(0))+prod(tab[z] for tab,z in zip(W,word))
            cases+=1
        assert F==G
    for d in (1,2,3):
        for p in (2,3,5):
            # determinant of the checksum e_j-e_p Gram I+11^t.
            A=[[Fraction(1+(i==j)) for j in range(p-1)] for i in range(p-1)]
            D=1
            for j in range(p-1):
                D*=A[j][j]
                for k in range(j+1,p-1):
                    t=A[k][j]/A[j][j]
                    for i in range(j,p-1): A[k][i]-=t*A[j][i]
            assert D**d==p**d
    return cases


if __name__=='__main__':
    print("PASS joint words / exact backward weights / p=5 output labels:", crt_checks())
    print("PASS trace sectors / vector projections:", trace_checks())
    print("PASS vector checksums:", checksum_checks())
