"""Literal rectangular minors, exact torsion, and mixed-field fixtures."""
from itertools import combinations, product
from math import gcd
from random import Random


def det(M):
    if not M:
        return 1
    A=[a[:] for a in M]
    n=len(A)
    last,s=1,1
    for j in range(n-1):
        hit=next((i for i in range(j,n) if A[i][j]),None)
        if hit is None: return 0
        if hit!=j:
            A[hit],A[j]=A[j],A[hit]
            s=-s
        p=A[j][j]
        for i in range(j+1,n):
            for k in range(j+1,n):
                num=p*A[i][k]-A[i][j]*A[j][k]
                assert num%last==0
                A[i][k]=num//last
            A[i][j]=0
        last=p
    return s*A[-1][-1]


def mod_kernel(A,p,k):
    # A rectangular integer matrix, modules reduced actually modulo p**k.
    w=len(A[0])
    B=[list(a) for a in A]
    m=p**k
    B=[[a%m for a in row] for row in B]
    vals=0
    def nu(x):
        k0=0
        while x%p==0:
            k0+=1
            x//=p
        return k0
    while w:
        entries=[(nu(x),i,j) for i,b in enumerate(B) for j,x in enumerate(b) if x]
        if not entries:
            return p**(vals+k*w)
        v,i,j=min(entries)
        d=p**v
        a=B.pop(i)
        a=[x*pow(a[j]//d,-1,m)%m for x in a]
        assert a[j]==d
        B=[[(x-(b[j]//d)*y)%m for j0,(x,y) in enumerate(zip(b,a)) if j0!=j]
           for b in B]
        vals+=v
        w-=1
    return p**vals


class Masks:
    def __init__(self):
        self.labels=1
        self.marks=[]
        self.recipe=[]
        self.inputs=[]
    def new(self):
        x=self.labels; self.labels+=1
        return x
    def add(self,a,b,k):
        assert a!=b and k in ("u","v","w")
        self.marks.append((a,b,k))
    def pair(self):
        a,b=self.new(),self.new()
        self.add(a,0,"w")
        self.add(b,0,"u")
        self.add(a,b,"v")
        return a,b
    def mul(self,X,Y):
        P=self.new()
        a,b=self.pair()
        self.add(P,X[0],"u")
        self.add(P,Y[1],"w")
        self.add(P,a,"v")
        self.recipe.append((P,X,Y,(a,b)))
        return a,b
    def power(self,m):
        x=self.pair()
        self.inputs.append(x)
        y=x
        for d in bin(m)[3:]:
            y=self.mul(y,y)
            if d=="1": y=self.mul(y,x)
        self.add(y[0],0,"v")
    def matrix(self):
        A=[]
        for a,b,k in self.marks:
            row=[0]*2*(self.labels-1)
            u,v={"u":(1,0),"v":(0,1),"w":(-1,1)}[k]
            for i,s in ((a,1),(b,-1)):
                if i:
                    row[2*(i-1)]        +=s*u
                    row[2*(i-1)+1]      +=s*v
            A.append(row)
        return A
    def check_raw_cyclic(self,m,G,xs):
        # Units of an explicitly supplied cyclic group, read as actual rows
        # in a small finite field. Column/anchor scales are nontrivial.
        g,p=G
        n=p-1
        u0,v0=2%n,3%n
        R=[None]*self.labels
        R[0]=(0,0)
        def pair(X,x):
            R[X[0]]=(x,x); R[X[1]]=(0,x)
        for X,x in zip(self.inputs,xs): pair(X,x)
        for P,X,Y,Z in self.recipe:
            x,y=R[X[0]][0],R[Y[1]][1]
            R[P]=(x,(x+y)%n)
            pair(Z,(x+y)%n)
        cols=[]
        for i,(u,v) in enumerate(R):
            s=(3*i+1)%n
            cols.append([pow(g,t%n,p) for t in (s,s+u0+u,s+v0+v)])
        rps={"u":(0,1),"v":(0,2),"w":(1,2)}
        for a,b,k in self.marks:
            i,j=rps[k]
            assert (cols[a][i]*cols[b][j]-cols[a][j]*cols[b][i])%p==0


def torsions():
    panels=counts=raw=0
    for M in ([2],[3],[4],[5],[8],[9],[6],[10],[12],[18],[45],
              [2,4],[6,9],[8,15],[3,5,9],[3,3,8],[2,7,13]):
        X=Masks()
        for a in M: X.power(a)
        A=X.matrix()
        D=1
        for a in M: D*=a
        assert len(A)==len(A[0]) and abs(det(A))==D
        panels+=1
        for p,k in product((2,3,5,7),range(1,4)):
            want=1
            for a in M: want*=gcd(p**k,a)
            assert mod_kernel(A,p,k)==want
            counts+=1
        for g,p in ((2,3),(2,5),(3,7)):
            for xs in product(*(tuple(t for t in range(p-1) if a*t%(p-1)==0) for a in M)):
                X.check_raw_cyclic(M,(g,p),xs)
                raw+=1
    return panels,counts,raw


def full_contact():
    # All three row pairs of 3-by-2. Their active exponent rows
    # have the rank-two graphic relation in the normalized column charts.
    rng=Random(1079)
    raw=classes=0
    for mode in ("mixed","equal"):
        L=3; p=2
        m=p**L
        def mul(a,b):
            if mode=="mixed": return a*b%m
            c=0
            for i in range(L):
                if b>>i&1: c^=a<<i
            return c%m
        def sub(a,b):
            if mode=="mixed": return (a-b)%m
            return a^b
        def nu(a):
            return L if not a else (a & -a).bit_length()-1
        P=list(combinations(range(3),2))
        for j in range(80):
            depths=[0]*6 if j<10 else [rng.randrange(L) for _ in range(6)]
            K=[rng.randrange(L+1) for _ in P]
            cells=[tuple(a for a in range(m) if nu(a)==k) for k in depths]
            total=good=0
            for x in product(*cells):
                total+=1
                good+=all(nu(sub(mul(x[2*i],x[2*j+1]),mul(x[2*i+1],x[2*j])))>=t
                          for (i,j),t in zip(P,K))
            wanted,ds=True,[]
            for (i,j),t in zip(P,K):
                a,b=depths[2*i]+depths[2*j+1],depths[2*i+1]+depths[2*j]
                if a!=b: wanted &= min(a,b)>=t
                elif t>a: ds.append(t-a)
            c=2**sum(d-1 for d in sorted(ds,reverse=True)[:2])
            assert c*good==total if wanted else good==0
            raw+=total; classes+=1
    return classes,raw


def ramification():
    # Literal (a+b*pi)^m multiplication, pi^2=p. Test same q
    # in two mixed characteristic rings.
    panels=folds=0
    for p in (2,3,5):
        fine=[]
        for L in range(1,9 if p==2 else 7):
            m=p**L
            U,V=p**((L+1)//2),p**(L//2)
            def rp(x,y):
                a,b=x
                c,d=y
                return (a*c+p*b*d)%U,(a*d+b*c)%V
            def power(x,j):
                z=(1,0)
                while j:
                    if j&1: z=rp(z,x)
                    x=rp(x,x); j//=2
                return z
            row=[]
            for a in (1,2,3):
                j=p**a
                n1=sum(pow(x,j,m)==1 for x in range(1,m) if x%p)
                n2=sum(power((x,y),j)==(1,0) for x,y in product(range(U),range(V))
                       if x%p)
                assert n2>=1
                row.append((n1,n2))
                panels+=1
                if a==1 and n2>n1: folds+=1
            fine.append(row)
        assert fine[-1][0][1]>fine[-1][0][0]
    return panels,folds


def mixed_shallow_and_deep():
    # In Z_2 the unit chart is (-1)^epsilon 5^z, epsilon mod 2 and
    # z mod 2**(L-2). Only the epsilon component matters at depth 2.
    rng=Random(621)
    checks=tuples=0
    for L in (3,4,5):
        m=2**L
        h=L-2
        all_units=tuple(range(1,m,2))
        assert {s*pow(5,a,m)%m for s in (1,-1) for a in range(2**h)}==set(all_units)
        for _ in range(48):
            nr,nc=rng.randrange(1,5),rng.randrange(1,4)
            A=[[rng.randrange(-6,7) for _ in range(nc)] for _ in range(nr)]
            depths=[rng.randrange(1,L+1) for _ in A]
            sign=[a for a,d in zip(A,depths) if d>=2]
            free=[[x*(2**(h-max(0,d-2))) for x in a]
                  for a,d in zip(A,depths)]
            sign_count=mod_kernel(sign,2,1) if sign else 2**nc
            free_count=mod_kernel(free,2,h)
            good=0
            for xs in product(all_units,repeat=nc):
                ok=True
                for a,d in zip(A,depths):
                    z=1
                    for x,v in zip(xs,a):
                        z=z*pow(x,v,2**d)%(2**d)
                    if z!=1: ok=False; break
                good+=ok
            assert good==sign_count*free_count
            checks+=1; tuples+=len(all_units)**nc
    return checks,tuples


if __name__=="__main__":
    print("Literal torsion designs / prime-power kernels / finite-field raw realizations:", *torsions())
    print("Whole coordinate-minor depth panels / raw matrix tuples:", *full_contact())
    print("Mixed ramification power-kernel panels / strict p-power contrasts:", *ramification())
    print("Heterogeneous shallow-to-deep Z2 panels / unit tuples:", *mixed_shallow_and_deep())
