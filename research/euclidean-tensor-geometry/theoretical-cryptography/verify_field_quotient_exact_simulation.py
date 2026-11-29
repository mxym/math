#!/usr/bin/env python3
"""Exact small-field checks of the p-adic simulation reductions (not a zeta code)."""
from itertools import product
from random import Random

if not __debug__:
    raise RuntimeError("Run without -O")


class Field:
    def __init__(self, p, lower):
        self.p = p
        self.a = len(lower)
        self.q = p**self.a
        self.lower = lower
        words = [tuple(x//p**i % p for i in range(self.a)) for x in range(self.q)]
        def pack(w):
            return sum(a*p**i for i,a in enumerate(w))
        def m(x,y):
            out = [0]*(2*self.a-1)
            for i,a in enumerate(words[x]):
                for j,b in enumerate(words[y]):
                    out[i+j] = (out[i+j]+a*b)%p
            for z in range(len(out)-1,self.a-1,-1):
                for i,a in enumerate(lower):
                    at=z-self.a+i
                    out[at]=(out[at]-a*out[z])%p
            return pack(out[:self.a])
        self.add = [[pack([(u+v)%p for u,v in zip(a,b)]) for b in words] for a in words]
        self.mul = [[m(x,y) for y in range(self.q)] for x in range(self.q)]
        self.neg = [pack([(-u)%p for u in a]) for a in words]
        self.inv = [None]+[self.mul[x].index(1) for x in range(1,self.q)]
        self.trace = [self.t(x) for x in range(self.q)]
        assert all(t<p for t in self.trace)
        self.eta = self.trace.index(1)

    def sums(self, values):
        ans=0
        for x in values:
            ans=self.add[ans][x]
        return ans

    def prod(self, values):
        ans=1
        for x in values:
            ans=self.mul[ans][x]
        return ans

    def pow(self,x,n):
        a=1
        while n:
            if n&1:
                a=self.mul[a][x]
            x=self.mul[x][x]
            n//=2
        return a

    def t(self,x):
        return self.sums(self.pow(x,self.p**i) for i in range(self.a))

    def words(self,k):
        return product(range(self.q),repeat=k)


def reduced(v):
    return tuple(a-v[-1] for a in v[:-1])


def hist(K,phase):
    out=[0]*K.p
    for x in phase:
        out[K.trace[x]]+=1
    return out


def cyc(a,b):
    v=[0]*len(a)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            v[(i+j)%len(a)] += x*y
    return v


def rotated(a,t):
    return [a[(j-t)%len(a)] for j in range(len(a))]


def artsch(K, phase):
    direct=hist(K,phase)
    for r,val in enumerate(direct):
        root=sum(K.add[K.pow(w,K.p)][K.neg[w]] ==
                 K.add[x][K.neg[K.mul[r][K.eta]]] for x in phase for w in range(K.q))
        assert root==K.p*val
    return len(direct)


def test_gauss(K,rng):
    total=0
    for trial in range(12):
        n=2+(trial%2)
        # v-coordinates are independently mixed by an invertible triangular map.
        mats=[[rng.randrange(K.q) if j>i else int(j==i) for j in range(n)]
              for i in range(n)]
        m=K.mul
        add=K.add
        const=[rng.randrange(K.q) for i in range(n)]
        linear=[rng.randrange(K.q) for i in range(n)]
        square=[rng.randrange(K.q) for i in range(n)]
        if K.p==2:
            c=(rng.randrange(1,K.q) if trial%3 else 0)
        else:
            c=0
        for u in range(K.q):
            L=[add[a][m[b][u]] for a,b in zip(const,linear)]
            base=K.pow(u,3)
            vals=[]
            for x in K.words(n):
                y=[K.sums(m[mats[i][j]][x[j]] for j in range(n)) for i in range(n)]
                out=K.sums([base,K.prod((c,y[0],y[1]))] +
                           [m[L[i]][y[i]] for i in range(n)] +
                           [K.prod((square[i],y[i],y[i])) for i in range(n)])
                vals.append(out)
            expected=hist(K,vals)
            ans=[0]*K.p
            ans[K.trace[base]]=1
            if K.p==2:
                lin=[add[a][K.pow(e,K.q//2)] for a,e in zip(L,square)]
                start=0
                if c:
                    off=m[m[lin[0]][lin[1]]][K.inv[c]]
                    ans=[K.q*b for b in rotated(ans,K.trace[off])]
                    start=2
                for a in lin[start:]:
                    ans=cyc(ans,hist(K,[m[a][x] for x in range(K.q)]))
            else:
                for e,a in zip(square,L):
                    if e:
                        h=hist(K,[K.prod((e,x,x)) for x in range(K.q)])
                        d=K.prod((4%K.p,e))
                        off=K.neg[m[m[a][a]][K.inv[d]]]
                        h=rotated(h,K.trace[off])
                    else:
                        h=hist(K,[m[a][x] for x in range(K.q)])
                    ans=cyc(ans,h)
            assert reduced(ans)==reduced(expected)
            total+=1
    return total


def circuit(K,start):
    # U = H(second) * D * H(first) * affine * D * H(first),
    # written in chronological order by the list below. Each word has two labels.
    ops=("H0","D","A","H0","D","H1")
    def step(op,x):
        a,b=x
        m=K.mul
        if op=="D":
            return [(x,K.sums((K.prod((a,a,b)),m[a][b])))]
        if op=="A":
            return [((K.add[a][b],K.add[b][1]),0)]
        if op=="H0":
            return [((z,b),m[a][z]) for z in range(K.q)]
        return [((a,z),m[b][z]) for z in range(K.q)]

    # Branch expansion in actual gate order.
    paths=[(start,0)]
    for op in ops:
        paths=[(y,K.add[phase][v])
               for x,phase in paths for y,v in step(op,x)]
    actual={y:hist(K,[phase for z,phase in paths if z==y])
            for y in K.words(2)}

    # Independent symbolic path normal form in t=(first H0, second H0, H1).
    symbolic={}
    for u,v,w in K.words(3):
        b=K.add[start[1]][1]
        a=K.add[u][start[1]]
        phase=K.sums((K.mul[start[0]][u],K.prod((u,u,start[1])),
                      K.mul[u][start[1]],K.mul[a][v],
                      K.prod((v,v,b)),K.mul[v][b],K.mul[b][w]))
        symbolic.setdefault((v,w),[]).append(phase)
    predicted={y:hist(K,symbolic[y]) for y in K.words(2)}
    assert actual==predicted
    value=[0]*K.p
    for hist_y in predicted.values():
        pair=cyc(hist_y,[hist_y[-i%K.p] for i in range(K.p)])
        value=[a+b for a,b in zip(value,pair)]
    # Three H gates, unconditional probability is exactly q^3*q^(-3).
    assert reduced(value)==(K.q**3,)+(0,)*(K.p-2)
    return artsch(K,symbolic[start])


def tensor_example(K):
    assert K.p==2
    m=K.mul
    q=K.q
    pairs=0
    radicals=0
    for u in K.words(3):
        for v in K.words(3):
            good=all(m[u[i]][v[j]]==m[u[j]][v[i]]
                     for i,j in ((0,1),(0,2),(1,2)))
            radicals+=good
            pairs+=1
    assert pairs==q**6 and radicals==q**3+(q**3-1)*q
    if q>4:
        return pairs,0
    def invol(x,y,z):
        return x,y,z^m[x][y]
    v=[]
    for row in K.words(6):
        s,x=row[:3],row[3:]
        u=invol(*x)
        v.append((-1)**K.trace[K.sums(m[a][b] for a,b in zip(s,u))])
    h=[[(-1)**K.trace[m[x][y]] for y in range(q)] for x in range(q)]
    block=1
    for _ in range(6):
        for big in range(0,len(v),q*block):
            for off in range(block):
                xs=[v[big+off+block*j] for j in range(q)]
                for i in range(q):
                    v[big+off+block*i]=sum(a*b for a,b in zip(h[i],xs))
        block*=q
    for row,z in zip(K.words(6),v):
        u,t=row[:3],row[3:]
        x=invol(*u)
        assert z==q**3*(-1)**K.trace[K.sums(m[a][b] for a,b in zip(t,x))]
    return pairs,len(v)


def main():
    fields=[Field(2,(1,)),Field(2,(1,1)),Field(2,(1,1,0)),
            Field(3,(1,)),Field(3,(1,0))]
    rng=Random(1729)
    g=a=t=f=0
    for K in fields:
        g+=test_gauss(K,rng)
        for i in range(4):
            a+=circuit(K,(rng.randrange(K.q),rng.randrange(K.q)))
        if K.p==2:
            d,e=tensor_example(K)
            t+=d
            f+=e
    print("PASS five_fields Gauss_slices=%d Artin_Schreier_counts=%d "
          "polar_pairs=%d Fourier_coeffs=%d" %(g,a,t,f))


if __name__=="__main__":
    main()
