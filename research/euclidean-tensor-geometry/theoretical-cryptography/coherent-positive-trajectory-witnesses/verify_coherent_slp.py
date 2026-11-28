"""Exact positive SLP replay for the coherent box construction; no external data."""
from fractions import Fraction
from math import gcd, lcm

def add(a,b): return tuple(x+y for x,y in zip(a,b))
def sub(a,b): return tuple(x-y for x,y in zip(a,b))
def mul(n,a): return tuple(n*x for x in a)
def egcd(a,b):
    if not b: return a,1,0
    g,u,v=egcd(b,a%b)
    return g,v,u-a//b*v

class Walks:
    def __init__(self,d,M,action):
        self.d,self.M,self.C,self.act=d,M,2**d,action
        self.nodes=[];self.zero={};self.products={}
    def node(self,s,e,t,x,kind):
        self.nodes.append((s,e,t,x,kind))
        return len(self.nodes)-1
    def empty(self,o):
        if o not in self.zero: self.zero[o]=self.node(o,o,0,(0,)*self.d,())
        return self.zero[o]
    def edge(self,s,e,t,x):
        assert t>0
        return self.node(s,e,t,x,None)
    def time(self,P): return self.nodes[P][2]
    def val(self,P): return self.nodes[P][2:4]
    def cat(self,P,Q):
        s,u,t,x,_=self.nodes[P];v,e,h,y,_=self.nodes[Q]
        assert u==v
        if not t: return Q
        if not h: return P
        key=P,Q
        if key not in self.products: self.products[key]=self.node(s,e,t+h,add(x,self.act(t,y)),key)
        return self.products[key]
    def pw(self,P,n):
        assert n>=0
        s,e,*_=self.nodes[P];assert s==e
        r=self.empty(s)
        while n:
            if n&1: r=self.cat(r,P)
            n//=2
            if n: P=self.cat(P,P)
        return r
    def finish(self,P,Q):
        a,b=self.time(P),self.time(Q)
        if not a or not b: return Q,P
        L=lcm(self.M,a,b)
        A,B=self.pw(P,L//a),self.pw(Q,L//b)
        U,V=self.pw(P,L//a-1),self.pw(Q,L//b-1)
        for j in range(self.d):
            U,V=self.cat(U,B),self.cat(V,A)
            A,B=self.cat(A,B),self.cat(B,A)
        assert self.val(self.cat(P,U))==self.val(self.cat(Q,V))==self.val(A)==self.val(B)
        assert self.time(A)==self.C*L
        return U,V
    def frac_product(self,a,b):
        P,Q=a;R,S=b
        U,V=self.finish(Q,R)
        return self.cat(P,U),self.cat(S,V)
    def collapse(self,Ds):
        a,b,c=Ds
        t=self.time(a);assert t==self.time(b)==self.time(c)
        U,V=self.finish(a,b)
        first=self.cat(a,U); pad=self.pw(c,self.C-1); third=self.cat(c,pad)
        assert self.time(first)==self.time(third)==self.C*t
        X,Y=self.finish(first,third)
        w=self.cat(first,X)
        trails=(self.cat(U,X),self.cat(V,X),self.cat(pad,Y))
        assert all(self.val(self.cat(u,v))==self.val(w) for u,v in zip(Ds,trails))
        return w,trails
    def compile(self,pairs,k):
        assert pairs and k
        L=lcm(self.M,*(self.time(p) for p,_ in pairs))
        ds=[];r=len(pairs)
        for i,(P,Q) in enumerate(pairs):
            suffix=self.pw(Q,L//self.time(Q)-1)
            ds.append((self.cat(P,suffix),self.cat(Q,suffix)))
        start=ds[0][1];Y=start;table=[];a=0
        for j in range(k):
            for i in range(r):
                P,Q=ds[i]; assert self.time(P)==self.time(Q)==L*self.C**j
                U,W=self.finish(Q,P)
                D=self.cat(Q,U)
                choices=(self.cat(Q,W),D,self.cat(P,U))
                completions=[self.finish(Y,Z) for Z in choices]
                cand=[self.cat(D,V_) for U_,V_ in completions]
                Y,ts=self.collapse(cand)
                table.append(tuple(self.cat(S,T) for (S,_),T in zip(completions,ts)))
                a=max(a,j+1)+3
                assert self.time(Y)==L*self.C**a
                if j+1<k: ds[i]=self.frac_product((P,Q),(P,Q))
        assert a<=k+3*r*k
        return start,Y,table
    def read(self,start,table,cs):
        X=start;r=len(cs)
        for l,choices in enumerate(table):
            j,i=divmod(l,r);s=-1 if cs[i]<0 else 1
            digit=s*((abs(cs[i])>>j)&1)
            X=self.cat(X,choices[digit+1])
        return X
    def pad(self,generators,z):
        ts=[self.time(P) for P in generators];g=0;coefs=[]
        for t in ts:
            g,u,v=egcd(g,t)
            coefs=[u*q for q in coefs]+[v]
        assert sum(u*t for u,t in zip(coefs,ts))==g
        A=[t//g for t in ts];a=A[0];J=(a-1)*sum(A)
        assert z>=J
        cs=[(z*u)%a for u in coefs];S=sum(v*t for v,t in zip(cs,A))
        cs[0]+=(z-S)//a
        o=self.nodes[generators[0]][0];ret=self.empty(o)
        for P,m in zip(generators,cs): ret=self.cat(ret,self.pw(P,m))
        assert self.time(ret)==g*z
        return ret,J

def unipotent(n,x):
    a,b,c=x
    return a,b+n*a,c+n*b+(n*(n-1)//2)*a
def rot(n,x):
    a,b=x
    return ((a,b),(-b,a),(-a,-b),(b,-a))[n%4]
def run(d,M,action,generators_spec,B,compressed_fixture=False):
    W=Walks(d,M,action)
    A,Q,R=[W.edge(*us) for us in generators_spec]
    F=W.cat(Q,R)  # one or two real edges only; ends at the base
    # AB and BA need not agree; denominator synchronization keeps real equality only.
    pairs=[(W.cat(A,F),W.cat(F,A)),(W.cat(A,W.cat(A,F)),W.cat(A,W.cat(F,A)))]
    betas=[sub(W.val(P)[1],W.val(S)[1]) for P,S in pairs]
    assert any(betas[0][i]*betas[1][j]!=betas[0][j]*betas[1][i] for i in range(d) for j in range(i))
    k=B.bit_length()
    start,Y,table=W.compile(pairs,k)
    samples=[]
    for c in (-B,-1,0,1,B):
        for e in (-B,0,B): samples.append((c,e))
    a=W.time(A);t=W.time(F);g=gcd(a,t)
    # Different endpoint in the genuinely two-vertex examples.
    J=(a//g-1)*(a//g+t//g)
    pad,_=W.pad([A,F],J+2**(128 if compressed_fixture else 5)+11)
    base=W.cat(W.cat(Y,pad),Q)
    for cc in samples:
        X=W.read(start,table,cc)
        lhs=W.cat(W.cat(X,pad),Q)
        assert W.time(X)==W.time(Y)
        assert W.time(lhs)==W.time(base)
        assert sub(W.val(lhs)[1],W.val(base)[1])==add(mul(cc[0],betas[0]),mul(cc[1],betas[1]))
    return len(samples),len(W.nodes)

panels=0
for d,M,T,spec in [
 (3,1,unipotent,[(0,0,5,(1,0,2)),(0,1,2,(0,1,0)),(1,0,3,(2,0,0))]),
 (2,4,rot,[(0,0,3,(1,2)),(0,1,1,(Fraction(2,3),1)),(1,0,4,(1,0))]),
 (3,2,lambda n,v:mul((-1)**(n%2),unipotent(n,v)),[(0,0,7,(1,0,2)),(0,1,4,(1,1,0)),(1,0,8,(1,0,0))]),
]:
    count,_=run(d,M,T,spec,11)
    panels+=count
huge=(1<<36)+19
count,nodes=run(3,1,unipotent,
    [(0,0,(1<<171)+3,(1,0,2)),(0,1,2,(0,1,0)),(1,0,9,(2,0,0))],huge,True)
panels+=count
W=Walks(1,1,lambda n,v:v); A=2**127
x=W.edge(0,0,A,(0,));y=W.edge(0,0,A+1,(1,))
P,Q=W.pw(y,A),W.pw(x,A+1)
assert W.val(P)==(A*(A+1),(A,)) and W.val(Q)==(A*(A+1),(0,))
start,Y,table=W.compile([(P,Q)],9)
for m in range(-257,258):
    F=W.read(start,table,(m,))
    assert W.time(F)==W.time(Y)
    assert W.val(F)[1][0]-W.val(Y)[1][0]==m*A
assert len(W.nodes)<20000 and nodes<220000
print('common baseline and synchronized endpoint panels:',panels)
print('widest coefficient bit length:',huge.bit_length(),'; positive SLP nodes:',nodes)
print('exponential expansion fixture: 515 offsets replayed; minimum individual edge count >= 2^127')
