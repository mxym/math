"""Coefficient-panel and large symbolic-length fixtures, no group search."""
from collections import defaultdict
from fractions import Fraction as Q
from random import Random


def fold(rows,p):
    a=defaultdict(int)
    for k,c in rows:
        a[k]=(a[k]+c)%p
    return {k:c for k,c in a.items() if c}


def mlt(a,b):
    x,i=a
    y,j=b
    return x+Q(2)**i*y, i+j


def mult(A,B,p):
    return fold(((mlt(a,b),r*s) for a,r in A.items() for b,s in B.items()),p)


def transport_panels():
    rng=Random(754987)
    panels=solutions=residue_checks=0
    for j in range(240):
        p=(2,3,5,7)[j%4]
        n=rng.randrange(-4,5)
        D=[]
        for _ in range(2+j%3):
            F=fold((((Q(rng.randrange(-8,9)),0),rng.randrange(1,p))
                     for k in range(8)),p)
            H={(x/Q(2)**n,0):c for (x,_),c in F.items()}
            if j%5==0:
                H=fold(list(H.items())+[((Q(1,137),0),1)],p)
            D.append((F,H))
        X=fold((((Q(rng.randrange(-8,9),4), n if j%3!=1 else n+rng.randrange(-2,3)),
                  rng.randrange(1,p)) for k in range(9)),p)
        active={i for _,i in X}
        for F,H in D:
            E=fold(list(mult(F,X,p).items())+[(a,-c) for a,c in mult(X,H,p).items()],p)
            # Actual cross-coefficient cancellation vs independently collapsible cosets.
            for i in active:
                got=any(k==i for _,k in E)
                expect=F!={(Q(2)**i*x,0):c for (x,_),c in H.items()}
                assert got==expect
                residue_checks+=1
            solutions+=not E
            panels+=1
    return panels,solutions,residue_checks


class Grammar:
    def __init__(self):
        self.rules=[()]
        self.ids={():0}

    def make(self,x):
        if x not in self.ids:
            self.ids[x]=len(self.rules)
            self.rules.append(x)
        return self.ids[x]

    def word(self,w):
        q=0
        for v in w:
            q=self.cat(q,self.make((v,)))
        return q

    def cat(self,x,y):
        if not x or not y:
            return x or y
        return self.make((x,y))

    def power(self,x,k):
        if k==0:
            return 0
        q=0
        while k:
            if k&1:
                q=self.cat(q,x)
            k>>=1
            if k:
                x=self.cat(x,x)
        return q

    def count(self,x):
        out=[None]*len(self.rules)
        for i,z in enumerate(self.rules):
            if i==0:
                continue
            elif len(z)==1:
                out[i]=unit(z[0])
            else:
                out[i]=tuple(a+b for a,b in zip(out[z[0]],out[z[1]]))
        return out[x] if x else (0,)*8


alphabet=(1,2,3,4,-1,-2,-3,-4)


def unit(x):
    return tuple(int(a==x) for a in alphabet)


def length_panels():
    # Two torus axes on disjoint commuting vertex sets, no exponent factorization.
    supports=((1,2),(3,4))
    roots=((1,2,-1,-2),(3,4))
    opposite=lambda w:tuple(-x for x in reversed(w))
    panels=largest_grammar=large_bits=0
    for bits in (5,24,120,420,1500):
        T=Grammar()
        # exact exponents in a chart, each independently rounded by signed lengths
        vector=[(1<<bits)-1, (1<<(bits-1))+11]
        e0=[-vector[0],vector[1]]
        poly=[((4,1),2),((-3,2),5),((0,0),3),(tuple(vector),1)]
        for z,coeff in poly:
            assert coeff>0
            flattened=[]
            for x in (z,e0,tuple(a+b for a,b in zip(z,e0))):
                w=0
                for r,p in zip(roots,x):
                    w=T.cat(w,T.power(T.word(r if p>=0 else opposite(r)),abs(p)))
                count=T.count(w)
                one=tuple(sum(n for t,n in zip(alphabet,count) if abs(t) in an)
                          for an in supports)
                assert one==tuple(abs(v)*len(r) for v,r in zip(x,roots))
                flattened.append(one)
                large_bits=max(large_bits,int(sum(one)).bit_length())
            W,A,S=flattened
            sign=tuple(0 if not b else b if c==a+b else -b
                       for a,b,c in zip(A,W,S))
            assert sign==(-z[0]*len(roots[0]),z[1]*len(roots[1]))
            panels+=1
        largest_grammar=max(largest_grammar,len(T.rules))
    return panels,largest_grammar,large_bits


if __name__=="__main__":
    print("Biordered semidirect coefficient equations / zero / active slices:",
          *transport_panels())
    print("Symbolic length panels / grammar nodes / largest length bits:",
          *length_panels())
