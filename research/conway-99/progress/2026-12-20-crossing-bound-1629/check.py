"""Exact finite checks for the 1629 crossing bound (Python 3.10+, standard library)."""
from functools import lru_cache
from itertools import combinations, combinations_with_replacement
P = (0, 168, 112, 91, 84, 76, 48)
B = 112
L = 336

def complement_matching_degrees():
    """Best complement matching for each realized positive degree sequence."""
    result = {}
    for a in range(2, 8):
        pairs = list(combinations(range(a), 2))
        full = (1 << a) - 1
        adj = [0]*a
        ds = [0]*a
        previous = 0
        for j in range(1 << len(pairs)):
            mask = j ^ (j >> 1)
            toggle = mask ^ previous
            previous = mask
            if toggle:
                x,y = pairs[toggle.bit_length()-1]
                adj[x] ^= 1 << y
                adj[y] ^= 1 << x
                delta = 1 if mask & toggle else -1
                ds[x] += delta
                ds[y] += delta
            if 0 in ds:
                continue
            key = tuple(sorted(ds))
            old = result.get(key,-1)
            upper = min(a//2,len(pairs)-mask.bit_count())
            if old == upper:
                continue
            @lru_cache(None)
            def mm(f):
                if not f:
                    return 0
                x = f & -f
                tail = f ^ x
                nbr = tail & ~adj[x.bit_length()-1]
                best = mm(tail)
                while nbr and best < f.bit_count()//2:
                    y = nbr & -nbr
                    nbr ^= y
                    best = max(best,1+mm(tail^y))
                return best
            result[key] = max(old,mm(full))
            mm.cache_clear()
    return result

def check():
    degrees = complement_matching_degrees()
    assert len(degrees) == 341
    for ds, b in degrees.items():
        for s in range(len(ds)+1):
            c = s-min(s//2,b)
            assert 2*(sum(P[d] for d in ds)-B*s) >= 2*L-L*c, (ds,s,b)
    lines=0
    for c,b,a in combinations_with_replacement(range(7),3):
        v = (a,b,c)
        k = sum(v)
        if k==0 or a+b>6:
            continue
        d = [k-j for j in v]
        for parity in range(2):
            m = [max(v[(i+1)%3],v[(i+2)%3]) for i in range(3)]
            m = [q+(q+v[i]-parity)%2 for i,q in enumerate(m)]
            if k==1:
                # Exchange the two equivalent zero-V sides if necessary.
                m[1] += max(0,4-m[1]-m[2])
            unit = [i for i in range(3) if m[i]+v[i]==1]
            minimal = [m] if len(unit)<2 else [
                [q+2*(i in unit and i!=keep) for i,q in enumerate(m)]
                for keep in unit
            ]
            for m0 in minimal:
                M = sum(m0)
                s = sum(d[i]>0 and M-m0[i]>d[i] for i in range(3))
                assert sum(P[j] for j in d) <= B*(s+k), (v,m0)
                lines += 1
    print('degree profiles:',len(degrees), 'line profiles:',lines)

def rows(n):
    for g in range(232):
        delta = n+9*g-2079
        cap = 9*(2*n-2772-8*g)
        if min(delta,cap)<0:
            continue
        for v in range(cap//12+1):
            u = v+delta
            cap_h = cap-12*v-2*u
            if cap_h<0:
                continue
            for y in range(min(99,delta+4*v//3)+1):
                X=99-y
                for T in range(min(X,2*g//3)+1):
                    for I in range(min(T,2*g-3*T)+1):
                        if 3*I-2*(I//2)<=g and (lower:=13*X-6*T-5*I)<=cap_h:
                            yield (g,v,y,X,T,I,lower,cap_h)

if __name__=='__main__':
    check()
    assert not list(rows(1626))
    r=list(rows(1629))
    assert r==[(57,6,71,28,28,28,56,60),(58,0,72,27,27,27,54,54)],r
    print('n=1629 (g,V,y,X,T,I,Hlower,Hcap):',r)
