"""Relative-to-support signed messages: exact physical bounds and four echoes."""
if not __debug__:
    raise RuntimeError("Run in normal Python mode.")
from fractions import Fraction as F
from random import Random
from time import monotonic
from verify_factor_signed_role_contraction import residual, make_system, minfill
from verify_factor_regular_echo_stress import exact_circuit
from verify_factor_constrained_signed_scaling import family, iso_coordinate, triangles
from verify_factor_fixed_affine_guard_search import ix, out
from verify_factor_physical_signed_cubic_telescope import xorf_int

def estimate(V,Q,R):
    seq,width=minfill(R,Q,V)
    G={i:set() for i in V}
    for C in [set(ix(t)) for t in R]+[set(i for t in q for i in ix(t)) for q in Q]:
        for i in C:G[i]|=C-{i}
    total=0
    for i in seq:
        U=G.pop(i)
        total+=1<<len(U)
        for j in U:G[j]=(G[j]|U)-{j,i}
    return width,total,seq
from fractions import Fraction as F
from math import prod

def planner(V,C,P,order):
    nodes=[];live=[]
    def leaf(scope, u, v):
        i=len(nodes);nodes.append((scope, (), None, u, v, ()))
        live.append(i)
    for a in sorted(P):
        B=tuple(ix(a))
        leaf(B,tuple(1 for _ in range(1<<len(B))),
             tuple(-1 if t==(1<<len(B))-1 else 1 for t in range(1<<len(B))))
    for p in C:
        B=tuple(sorted(set(i for a in p for i in ix(a))))
        V0=[xorf_int(1<<B[i] for i in ix(k)) for k in range(1<<len(B))]
        U=tuple(1-out(p,k) for k in V0)
        leaf(B,U,U)
    nodes0=len(nodes)
    for v in order:
        children=[i for i in live if v in nodes[i][0]]
        left=[i for i in live if i not in children]
        scope=tuple(sorted(set(i for j in children for i in nodes[j][0])-{v}))
        projections=[]
        for j in children:
            C0=nodes[j][0]
            power={a:1<<i for i,a in enumerate(C0)}
            arr=[0]
            for a in scope:
                bit=power.get(a,0)
                arr.extend(x^bit for x in arr[:])
            projections.append((arr,power[v]))
        U=[0]*(1<<len(scope))
        for t in range(len(U)):
            plus=minus=1
            for j,(a,s) in zip(children,projections):
                h=a[t];E=nodes[j][3]
                plus*=E[h];minus*=E[h^s]
                if not plus and not minus:break
            U[t]=plus+minus
        i=len(nodes)
        nodes.append((scope,tuple(children),v,tuple(U),None,tuple(projections)))
        live=left+[i]
    assert all(not nodes[i][0] for i in live)
    tally=prod(nodes[i][3][0] for i in live)
    return nodes,nodes0,live,tally

def support_round(V,C,P,order,e,eps):
    nodes,n0,finished,Z=planner(V,C,P,order)
    volume=F(2)**(e-len(V))*Z
    if not Z:return F(0),F(0),(0,0,F(0),0,0,0)
    b=0
    while volume*len(order)*F(2)**(-b-1)>eps:b+=1
    unit=1<<b
    Svals=[tuple(x*unit for x in leaf[4]) for leaf in nodes[:n0]]
    err=F(0);changed=0;cells=0;front=0
    for scope,children,v,U,_,rows in nodes[n0:]:
        out0=[0]*len(U);deltaN=0;deltaD=1
        cells+=len(U);front=max(front,len(scope))
        for t,z in enumerate(U):
            if not z:continue
            plus=minus=1
            for j,(arr,mask) in zip(children,rows):
                h=arr[t];E=nodes[j][3];S=Svals[j]
                plus*=E[h]*S[h];minus*=E[h^mask]*S[h^mask]
                if not plus and not minus:break
            V0=plus+minus
            den=z << (b*max(0,len(children)-1))
            if not children:V0*=unit
            a,r=divmod(abs(V0),den)
            if r+r>=den:a+=1
            q=a if V0>=0 else -a
            assert abs(q)<=unit
            out0[t]=q
            errN=abs(q*den-V0)
            if errN*deltaD>deltaN*den:deltaN,deltaD=errN,den
        if deltaN:
            assert 2*deltaN<=deltaD
            changed+=1;err+=F(deltaN,deltaD*unit)
        Svals.append(tuple(out0))
    result=volume*prod(F(Svals[j][0],unit) for j in finished)
    certified=volume*err
    assert certified<=eps
    return result,certified,(b,changed,volume,front,cells,len(nodes)-n0)

def alt_prep(n,M,t):
    N,P,e=residual(n,M,0,t);rng=Random(15300+n);T=[];seen=set()
    for j in range(24):
        order=list(range(N));rng.shuffle(order)
        S=iso_coordinate(P,N,order)
        if tuple(S) in seen:continue
        seen.add(tuple(S))
        V,C,R=make_system(N,P,S)
        a,work,seq=estimate(V,C,R)
        tri=triangles(V,C,R)
        b,w,_=estimate(*tri[:3])
        T.append((a,work,tuple(S),V,C,R,seq,e,b,w,tri[-1]))
    return min(T,key=lambda x:x[:3])

def check_round():
    rnd=Random(412);nr=0
    for j in range(96):
        n=1+j%7
        P={a for a in range(1<<n) if a.bit_count()<=3 and rnd.randrange(10)==0}
        C=[{a for a in range(1<<n) if a.bit_count()<=3 and rnd.randrange(14)==0}
            for _ in range(j%4)]
        s=list(range(n));rnd.shuffle(s)
        e=j%5
        val,err,S=support_round(list(range(n)),C,P,s,e,F(1,20))
        expect=F(2)**(e-n)*sum((1-2*out(P,a)) for a in range(1<<n) if not any(out(g,a) for g in C))
        assert abs(expect-val)<=err<=F(1,20)
        nr+=bool(err)
    return nr

class DD:
    def __init__(self,n):
        self.n=n;self.data=[];self.unique={}
        self.mulc={};self.addc={}
        self.zero=self.term(0);self.one=self.term(1)
        self.multiplications=self.additions=0
    def term(self,v):
        P=(self.n,v,0)
        if P not in self.unique:
            self.unique[P]=len(self.data);self.data.append(P)
        return self.unique[P]
    def node(self,x,a,b):
        if a==b:return a
        assert x<min(self.data[a][0],self.data[b][0])
        P=(x,a,b)
        if P not in self.unique:
            self.unique[P]=len(self.data);self.data.append(P)
        return self.unique[P]
    def co(self,r,x):
        y,a,b=self.data[r]
        if x==y:return a,b
        assert x<y
        return r,r
    def value(self,r):
        v,a,_=self.data[r]
        assert v==self.n
        return a
    def add(self,a,b):
        if a==self.zero:return b
        if b==self.zero:return a
        if a>b:a,b=b,a
        Q=(a,b)
        if Q in self.addc:return self.addc[Q]
        x=min(self.data[a][0],self.data[b][0]);self.additions+=1
        if x==self.n:E=self.term(self.value(a)+self.value(b))
        else:
            s,t=self.co(a,x);u,v=self.co(b,x)
            E=self.node(x,self.add(s,u),self.add(t,v))
        self.addc[Q]=E
        return E
    def mul(self,a,b):
        if self.zero in (a,b):return self.zero
        if a==self.one:return b
        if b==self.one:return a
        if a>b:a,b=b,a
        Q=(a,b)
        if Q in self.mulc:return self.mulc[Q]
        x=min(self.data[a][0],self.data[b][0]);self.multiplications+=1
        if x==self.n:E=self.term(self.value(a)*self.value(b))
        else:
            s,t=self.co(a,x);u,v=self.co(b,x)
            E=self.node(x,self.mul(s,u),self.mul(t,v))
        self.mulc[Q]=E
        return E
    def lift(self,S,f):
        def go(j,x):
            if j==len(S):return self.term(f(x))
            i,raw=S[j]
            return self.node(i,go(j+1,x),go(j+1,x|(1<<raw)))
        return go(0,0)
    def bucket(self,g,v):
        z=o=self.one
        for x in g:
            a,b=self.co(x,v)
            z=self.mul(z,a);o=self.mul(o,b)
        return self.add(z,o)
    def round(self,u,v,b,exp):
        unit=1<<b
        M={};errN=0;errD=1
        def go(r,s):
            nonlocal errN,errD
            if r==self.zero:
                assert s==self.zero
                return self.zero
            k=(r,s)
            if k in M:return M[k]
            x=min(self.data[r][0],self.data[s][0])
            if x==self.n:
                u,z=self.value(r),self.value(s)
                assert u>0
                den=u<<exp
                a,j=divmod(abs(z),den)
                if j+j>=den:a+=1
                q=a if z>=0 else -a
                assert abs(q)<=unit
                err=abs(q*den-z)
                if err*errD>errN*den:errN,errD=err,den
                E=self.term(q*u)
            else:
                a,b_=self.co(r,x);c,d=self.co(s,x)
                E=self.node(x,go(a,c),go(b_,d))
            M[k]=E
            return E
        d=go(u,v)
        assert 2*errN<=errD
        return d,F(errN,errD*unit),len(M)
    def count(self,roots):
        marked=set();pending=list(roots)
        while pending:
            a=pending.pop()
            if a in marked:continue
            marked.add(a)
            x,l,r=self.data[a]
            if x<self.n:pending.extend([l,r])
        return len(marked)

def diagram(V,C,P,seq,e,eps):
    n=len(seq);D=DD(n)
    where={v:j for j,v in enumerate(seq)}
    N=[];live=[]
    def addleaf(S,fn,mode):
        S=tuple(sorted((where[i],i) for i in S))
        H=D.lift(S,fn)
        live.append(len(N))
        N.append((tuple(i for i,j in S),(),None,H,mode))
    for h in sorted(P):
        addleaf(list(ix(h)),lambda x,h=h:1-2*(x&h==h),True)
    for Q in C:
        S=sorted(set(i for a in Q for i in ix(a)))
        addleaf(S,lambda x,Q=Q:1-out(Q,x),False)
    count=len(N)
    for j,v in enumerate(seq):
        chosen=[k for k in live if j in N[k][0]]
        remain=[k for k in live if k not in chosen]
        U=tuple(sorted(set(a for k in chosen for a in N[k][0])-{j}))
        Z=D.bucket([D.one if N[k][4] else N[k][3] for k in chosen],j)
        live=remain+[len(N)]
        N.append((U,tuple(chosen),j,Z,False))
    Z=prod((1 if N[k][4] else D.value(N[k][3])) for k in live)
    if not Z:return F(0),F(0),(0,0,F(0),0,0,0,0)
    vol=F(2)**(e-n)*Z
    b=0
    while vol*n*F(2)**(-b-1)>eps:b+=1
    signs=[D.mul(g,D.term(1<<b)) for S,C,v,g,f in N[:count]]
    maxsz=0;visited=0;rounded=0;err=F(0)
    for S,C,v,G,_ in N[count:]:
        if not C:
            z=D.mul(G,D.term(1<<b))
            h=F(0);num=0
        else:
            T=D.bucket([signs[i] for i in C],v)
            z,h,num=D.round(G,T,b,b*(len(C)-1))
        signs.append(z)
        err+=h;rounded+=bool(h);maxsz=max(maxsz,D.count((G,z)));visited+=num
    val=F(2)**(e-n)*prod(F(D.value(signs[i]),1<<b) for i in live)
    assert vol*err<=eps
    return val,vol*err,(b,rounded,vol,maxsz,visited,len(D.data),D.multiplications+D.additions)

def check_dd():
    g=Random(894);nonzero=0
    for i in range(80):
        n=1+i%6
        P={v for v in range(1<<n) if v.bit_count()<=3 and g.randrange(8)==0}
        C=[{v for v in range(1<<n) if v.bit_count()<=2 and g.randrange(11)==0}
           for _ in range(i%4)]
        order=list(range(n));g.shuffle(order)
        aa,ae,st=support_round(list(range(n)),C,P,order,i%5,F(1,20))
        bb,be,u=diagram(list(range(n)),C,P,order,i%5,F(1,20))
        assert (aa,ae)==(bb,be)
        nonzero+=bool(ae)
    return nonzero

EXPECTED={
  6:((8,1855,12,10751,14),F(12603,262144),
     F(47141897229403892019,3789970942202918993920),
     (13,16,F(4201,256),8,1855,31),
     (13,16,F(4201,256),649,2038,5686,4833),
     F(25,512)),
  9:((10,11663,21,4194303,23),F(207,512),
     F(6443816726407684604563553261,317175014238446257994918264832),
     (15,22,F(64),10,11663,45),
     (15,22,F(64),572,7967,16000,13170),
     F(3309,8192)),
  12:((15,215103,24,33554431,27),F(133691145,536870912),
      F(998354402010815269,73785709662274846720),
      (16,31,F(524279,8192),15,215103,52),
      (16,31,F(524279,8192),8053,54103,113377,97227),
      F(16259,65536)),
  15:((16,378631,27,369131519,28),F(1706716479,8589934592),
      F(1370787370617822003797493515807651555298030515282031627876617,
        103942263584299265764528883825718601618473411935244749950156800),
      (17,33,F(7722699,65536),16,378631,59),
      (17,33,F(7722699,65536),26672,104786,185969,167409),
      F(6509,32768)),
}
if __name__=="__main__":
    import sys
    assert all(a=="--quick" for a in sys.argv[1:])
    assert check_round()==28
    assert check_dd()==14
    print("96 signed error and 80 diagram-versus-dense checks: PASS",flush=True)
    for n in ((6,9) if "--quick" in sys.argv else (6,9,12,15)):
        start=monotonic()
        M,t,U=family(n)
        a,v,s,V,C,R,seq,e,b,w,piv=alt_prep(n,M,t)
        built=monotonic()
        X,E,S=support_round(V,C,R,seq,e,F(1,20))
        dense=monotonic()
        Y,H,T=diagram(V,C,R,seq,e,F(1,20))
        ddag=monotonic()
        B=exact_circuit(n,U,t)
        assert (X,E)==(Y,H)
        assert abs(X-B)<=E<=F(1,20)
        assert ((a,v,b,w,piv),X,E,S,T,B)==EXPECTED[n]
        print("echo",n,"certified",E,"measured",abs(X-B),"dense",S,"diagram",T,
              "preparation, dense and diagram seconds",
              tuple(round(x,5) for x in (built-start,dense-built,ddag-dense)),flush=True)
    print("support-normalized signed contraction: exact PASS")
