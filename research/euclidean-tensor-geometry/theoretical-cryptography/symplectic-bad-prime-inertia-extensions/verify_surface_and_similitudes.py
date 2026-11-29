from itertools import product
from collections import Counter
from functools import lru_cache

ONE=(1,0,0,1)
base=tuple(x for x in product(range(2),repeat=4) if (x[0]*x[3]^x[1]*x[2])==1)
ix={g:i for i,g in enumerate(base)}
unit=ix[ONE]

class Ring:
    def __init__(self,mixed):
        self.A=tuple(tuple(x^y^((x&y&1)<<1 if mixed else 0)
                           for y in range(8)) for x in range(8))
        def mul(x,y):
            a,b=x&1,y&1
            return (a&b)^((x&6) if b else 0)^((y&6) if a else 0)
        self.M=tuple(tuple(mul(x,y) for y in range(8)) for x in range(8))
        self.N=tuple(x^((x&1)<<1 if mixed else 0) for x in range(8))
        self.lifts=[]
        for v in base:
            a,b,c,d=v
            u=self.det(v)
            assert self.M[u][u]==1
            self.lifts.append((self.M[u][a],b,self.M[u][c],d))
        self.cbase=tuple(ix[self.red(self.comm(g,h))] for g,h in product(base,repeat=2))
    def red(self,g):return tuple(x&1 for x in g)
    def det(self,g):
        a,b,c,d=g; m=self.M; x=self.A; n=self.N
        return x[m[a][d]][n[m[b][c]]]
    def mul(self,g,h):
        a,b,c,d=g; e,f,k,l=h; m=self.M; x=self.A
        return (x[m[a][e]][m[b][k]],x[m[a][f]][m[b][l]],
                x[m[c][e]][m[d][k]],x[m[c][f]][m[d][l]])
    def inv(self,g):
        a,b,c,d=g; n=self.N; u=self.det(g)
        assert u&1
        m=self.M[u]
        return (m[d],m[n[b]],m[n[c]],m[a])
    def comm(self,g,h):
        return self.mul(self.mul(g,h),self.mul(self.inv(g),self.inv(h)))
    def mask(self,g):
        assert self.red(g)==ONE
        return sum((x>>1)<<(2*j) for j,x in enumerate(g))

def surface(r):
    K=[(1|a,b,c,1|a) for a,b,c in product(range(0,8,2),repeat=3)]
    G=[[(g,r.inv(g)) for g in [r.mul(k,h) for k in K]] for h in r.lifts]
    assert len({g for H in G for g,_ in H})==384
    multiply=r.mul
    word=[]
    for R,T in product(G,repeat=2):
        C=Counter()
        for g,gi in R:
            for h,hi in T:
                C[multiply(multiply(g,h),multiply(gi,hi))]+=1
        assert len({r.red(v) for v in C})==1
        word.append(C)
    one={i:Counter({r.mask(v):w for v,w in C.items()})
         for i,C in enumerate(word) if r.cbase[i]==unit}
    two={}
    for i,j in product(range(36),repeat=2):
        if r.red(multiply(base[r.cbase[i]],base[r.cbase[j]]))!=ONE:continue
        V=Counter()
        for x,a in word[i].items():
            for y,b in word[j].items():
                V[r.mask(multiply(x,y))]+=a*b
        assert sum(V.values())==64**4 and len(set(V.values()))==1
        two[i,j]=V
    return one,two

def similitudes(r):
    # GL_2(S)=GSp_2(S) and all residue multipliers are 1.
    # Evaluate central pushouts by actual cocycles, independently of the proof.
    section=r.lifts
    @lru_cache(None)
    def cb(a,b):
        t=r.mul(section[a],section[b])
        c=ix[r.red(t)]
        return c,r.mask(r.mul(t,r.inv(section[c])))
    def fixed(q,g):
        h=section[g]; hi=r.inv(h)
        for j in range(8):
            B=list(ONE); B[j//2]|=2<<(j%2)
            z=r.mask(r.mul(r.mul(h,tuple(B)),hi))
            if ((q&z).bit_count()^ (q>>j))&1:return False
        return True
    full=projective=order=largest=0
    for q in range(256):
        H=[g for g in range(6) if fixed(q,g)]
        assert unit in H
        if not q:continue
        s=[2*g for g in H]
        n=2*unit
        def mul(x,y):
            z,d=cb(x//2,y//2)
            return 2*z+(((q&d).bit_count()^x^y)&1)
        inv={x:next(y for y in s+[a+1 for a in s] if mul(x,y)==n)
             for x in s}
        comm=[mul(mul(x,y),mul(inv[x],inv[y])) for x,y in product(s,repeat=2)]
        seen={n}; Q=[n]
        for x in Q:
            for y in comm:
                z=mul(x,y)
                if z not in seen:seen.add(z); Q.append(z)
        assert n+1 not in seen
        largest=max(largest,len(seen));full+=1;order+=len(H)
        if ((q&0b01000001).bit_count()&1)==0 and ((q&0b10000010).bit_count()&1)==0:
            projective+=1
    print('similitude chars / scalar-annihilating / stabilizer sum / max derived:',
          full,projective,order,largest)
    return full,projective,order,largest

A=Ring(False);B=Ring(True)
X=surface(A);Y=surface(B)
assert X==Y
print('Sp2 dimension-two ideal: genus 1 / genus 2 fibres, then supported targets:',
      len(X[0]),len(X[1]),sum(map(len,X[0].values())),sum(map(len,X[1].values())))
assert similitudes(A)==similitudes(B)
