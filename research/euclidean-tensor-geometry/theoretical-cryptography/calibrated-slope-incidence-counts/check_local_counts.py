#!/usr/bin/env python3
from functools import lru_cache
from itertools import product
from random import Random

rng = Random(2026112901)

def companion(f, Q):
    m = len(f)
    return [[(j+1 == i) if j < m-1 else (-f[i]) % Q
             for j in range(m)] for i in range(m)]

def diagonal(matrices):
    n = sum(map(len, matrices))
    out = [[0]*n for _ in range(n)]
    start = 0
    for t in matrices:
        for i, row in enumerate(t):
            out[start+i][start:start+len(t)] = row
        start += len(t)
    return out

def expanded(rows, r, T, Q):
    d = len(T)
    for a, typ in rows:
        for h in range(d):
            u = [(-a[j]*T[h][i] if typ==3 else
                  -a[j]*(h==i) if typ==2 else
                  a[j]*(h==i) if typ==1 else 0)
                 for j in range(r) for i in range(d)]
            v = [a[j]*(h==i) if typ!=1 else 0
                 for j in range(r) for i in range(d)]
            yield [(x % Q) for x in u+v]

def val(x, p, L):
    if not x:
        return L
    k = 0
    while k < L and x%p == 0:
        x //= p
        k += 1
    return k

def kernel_log(rows, n, p, L):
    Q = p**L
    A = [list(row) for row in rows]
    answer = 0
    while A and n:
        s, i, j = min((val(x,p,L),i,j)
                      for i,row in enumerate(A) for j,x in enumerate(row))
        if s == L:
            break
        A[i], A[0] = A[0], A[i]
        for row in A:
            row[j], row[0] = row[0], row[j]
        g = p**s
        pivot = [x*pow(A[0][0]//g,-1,Q) % Q for x in A[0]]
        assert pivot[0] == g
        A = [[(y-(row[0]//g)*z)%Q for y,z in zip(row[1:],pivot[1:])]
             for row in A[1:]]
        n -= 1
        answer += s
    return answer + n*L

def log_for(T, rows, r, p, L):
    return kernel_log(expanded(rows,r,T,p**L),2*r*len(T),p,L)

def probe(f, Q):
    b = len(f)
    B = companion(f,Q)
    basis = [tuple(int(i==j) for j in range(2*b)) for i in range(2*b)]
    ans = []
    for i in range(b):
        ans.extend([(basis[i],0),(basis[i+b],1),
                    (tuple(x+y for x,y in zip(basis[i],basis[i+b])),2)])
        a = list(basis[i])
        a[b:] = [B[j][i] for j in range(b)]
        ans.append((tuple(a),3))
    return ans

def closeness(f,g,p,L):
    Q = p**L
    return min(val((x-y)%Q,p,L) for x,y in zip(f,g))

def admissibles(p,L,m):
    # Only degrees 1,2,3 occur, so absence of field roots is sufficient for degree >1.
    Q = p**L
    def can(a):
        if m == 1:
            return a[0]%p not in [0,p-1]
        return all((pow(x,m,p)+sum(y*pow(x,i,p) for i,y in enumerate(a)))%p
                   for x in range(p))
    return [f for f in product(range(Q),repeat=m) if can(f)]

def verify_profiles():
    panels = probes = tests = subtests = changed = 0
    for p,L,m in [(3,3,1),(5,2,1),(2,4,2),(3,2,2),(2,2,3),(2,1,3)]:
        Q = p**L
        F = admissibles(p,L,m)
        T = [companion(f,Q) for f in F]
        D = [[closeness(f,g,p,L) for f in F] for g in F]
        panels += len(F)
        for g, dists in list(zip(F,D))[::max(1,len(F)//20)]:
            obs = [log_for(t,probe(g,Q),2*m,p,L) for t in T]
            assert obs == [m*k for k in dists]
            probes += len(F)
        all_queries = []
        r = 2*m
        for _ in range(28):
            a,b = (probe(rng.choice(F),Q) for _ in range(2))
            rows = []
            for aa,typ in a+b:
                if rng.randrange(5):
                    scale = p**rng.randrange(L+1)
                    rows.append((tuple(scale*x % Q for x in aa),typ))
            # Invertible shear of the slot coordinates; the whole count is unaltered.
            i,j = rng.sample(range(r),2)
            def shear(aa):
                c = list(aa)
                c[i] = (c[i]+3*c[j]) % Q
                return tuple(c)
            all_queries.append([(shear(aa),typ) for aa,typ in rows])
        for _ in range(16):
            rows = [(tuple(rng.randrange(Q) for _ in range(r)),rng.randrange(4))
                    for _ in range(rng.randrange(1,1+4*r))]
            all_queries.append(rows)
        all_queries.extend(probe(rng.choice(F),Q) for _ in range(5))
        for rows in all_queries:
            z = [log_for(t,rows,r,p,L) for t in T]
            base = min(z)
            # Residue may have one admissible first digit, so baseline in (1) may be lower
            # than the smallest observed exponent. Trying all centers and caps computes
            # their required baseline from the actual minimum.
            assert len(set(z)) == 1 or any(
                all(x-base==m*(min(h,y)-min(h,min(dists))) for x,y in zip(z,dists))
                for dists in D for h in range(L+1))
            changed += len(set(z))>1
            tests += len(z)
            reduced = [(a[:-1],typ) for a,typ in rows]
            y = [log_for(t,reduced,r-1,p,L) for t in T]
            assert len(set(y))==1
            subtests += len(y)
    return panels,probes,tests,changed,subtests

def verify_brute():
    nchecks = 0
    for p,L,m,r in [(3,1,1,2),(2,1,2,1),(2,2,2,1),(5,1,1,1)]:
        Q = p**L
        T = companion(admissibles(p,L,m)[0],Q)
        n = 2*r*m
        for _ in range(19):
            rows = [(tuple(rng.randrange(Q) for _ in range(r)),rng.randrange(4))
                    for _ in range(rng.randrange(7))]
            exp = list(expanded(rows,r,T,Q))
            brute = sum(all(sum(x*y for x,y in zip(a,v))%Q==0 for a in exp)
                        for v in product(range(Q),repeat=n))
            assert brute==p**kernel_log(exp,n,p,L)
            nchecks += 1
    return nchecks

def verify_direct_sum():
    p,L = 3,3
    Q = p**L
    blocks = [(1,),(4,),(4,),(13,),(1,0),(4,0),(4,0)]
    T = diagonal([companion(f,Q) for f in blocks])
    d = len(T)
    checks = 0
    for m in [1,2]:
        for g in admissibles(p,L,m)[::max(1,len(admissibles(p,L,m))//29)] + blocks:
            if len(g)!=m:
                continue
            ans = []
            rows = probe(g,Q)
            for j in range(1,L+1):
                scaled = [(tuple((p**(L-j)*x)%Q for x in a),typ) for a,typ in rows]
                observed = log_for(T,scaled,2*m,p,L)-(L-j)*4*m*d
                true = m*sum(min(j,closeness(f,g,p,L)) for f in blocks if len(f)==m)
                assert observed==true
                ans.append(observed)
                checks += 1
            assert ans[-1]-ans[-2]==m*blocks.count(g)
    return checks

def check_trie():
    cases = []
    for bs in [(1,1,1),(2,2,2),(3,2,2),(2,3,2),(1,4,4),(5,3)]:
        words = list(product(*(range(b) for b in bs)))
        n = len(words)
        masks = []
        for word in words:
            ms = [0]*(len(bs)+1)
            for j,x in enumerate(words):
                l = next((i for i,a in enumerate(x) if a!=word[i]),len(bs))
                ms[l] |= 1<<j
            masks.append(ms)
        @lru_cache(None)
        def minimax(s):
            if s.bit_count()<=1: return 0
            return 1+min(max(minimax(b&s) for b in row if b&s)
                         for row in masks if all(s&b!=s for b in row))
        optimal = minimax((1<<n)-1)
        assert optimal==sum(b-1 for b in bs)
        cases.append((n,optimal))
    return cases

def arbitrary_polynomial_probe(g, Q):
    b = len(g)-1
    slot = [tuple(int(i==j) for j in range(2*b)) for i in range(2*b)]
    rows = []
    for i in range(b):
        rows.extend([(slot[i],0),(slot[b+i],1),
                     (tuple(x+y for x,y in zip(slot[i],slot[b+i])),2)])
        row = (tuple(x+y for x,y in zip(slot[i],slot[b+i+1]))
               if i+1<b else tuple(g[-1]*x % Q for x in slot[i][:b])+
                 tuple(-x % Q for x in g[:b]))
        rows.append((row,3))
    return rows

def verify_plateau():
    count = nonconst = 0
    for p,L,m in [(2,3,2),(2,2,3)]:
        Q=p**L
        F=admissibles(p,L,m)
        T=[companion(f,Q) for f in F]
        for f in F[::max(1,len(F)//8)]:
            base=list(f)+[1]
            # Primitive reduction loses its top term in the first family, or has
            # an extra coprime factor X in the second.
            for monic_high in (False,True):
                g=([0]+base if monic_high else base+[p])
                g=[(x+p*rng.randrange(Q//p))%Q for x in g[:-1]]+[g[-1]]
                b=len(g)-1
                r=2*b
                assert 2*m<r<4*m
                vals=[log_for(x,arbitrary_polynomial_probe(g,Q),r,p,L) for x in T]
                assert any(vals==[m*closeness(f0,h,p,L) for f0 in F] for h in F)
                count+=len(F)
                nonconst+=len(set(vals))!=1
    F=admissibles(2,2,2)
    both=[log_for(companion(f,4),probe(F[0],4),4,2,2)+
          log_for(companion(f,4),probe(F[1],4),4,2,2) for f in F]
    assert both==[6,6,4,4]
    return count,nonconst,both

def verify_equal_char():
    # R=F_2[t]/(t^2), low bit constant, high bit t coefficient.
    def times(a,b):
        return ((a&b)&1)|((((a&1)*(b>>1))^((a>>1)*(b&1)))<<1)
    def times_root(f,x):
        u,v=x
        return times(f[0],v),u^times(f[1],v)
    A=list(product((1,3),repeat=2))
    V=list(product(range(4),repeat=2))
    checked=0
    for f in A:
        for g in A:
            # Explicitly count intertwiners using the images of 1 and X.
            count=0
            for u,v in product(V,repeat=2):
                if times_root(f,u)!=v:
                    continue
                rhs=tuple(times(g[0],x)^times(g[1],y) for x,y in zip(u,v))
                count+=times_root(f,v)==rhs
            assert count==(16 if f==g else 4)
            checked+=1
    return checked

if __name__=='__main__':
    print("Admissible targets / companion probes / critical observations / nonconstant tests / subcritical observations:",
          *verify_profiles())
    print("Exhaustive small kernels and direct-sum depth checks:",verify_brute(),verify_direct_sum())
    print("Exact decision trees (leaves, optimum):",check_trie())
    g=(1,1)
    dyadic=[2**log_for(companion(f,4),probe(g,4),4,2,2) for f in (g,(3,1))]
    assert dyadic==[16,4]
    print("Dyadic same-residue companion separation at arity four:",dyadic)
    print("Equal-characteristic dual number companion pairs:",verify_equal_char())
    print("Plateau observations / nonconstant profiles / first two-centre exponents:",verify_plateau())
