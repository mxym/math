#!/usr/bin/env python3
"""Exact rational backwards-core intersections; p-scaled indices are sparse."""
from itertools import product

def trim(a):
    a = list(a)
    while a and not a[-1]:
        a.pop()
    return tuple(a)

class Field:
    def __init__(self, p):
        self.p=p

    def add(self,a,b,sgn=1):
        return trim(((a[i] if i<len(a) else 0)+sgn*(b[i] if i<len(b) else 0))%self.p
                    for i in range(max(len(a),len(b))))

    def mul(self,a,b):
        if not a or not b:
            return ()
        z=[0]*(len(a)+len(b)-1)
        for i,x in enumerate(a):
            for j,y in enumerate(b):
                z[i+j]=(z[i+j]+x*y)%self.p
        return trim(z)

    def div(self,a,b):
        assert b
        if len(a)<len(b):
            return (),a
        z=[0]*(len(a)-len(b)+1)
        a=list(a)
        s=pow(b[-1],-1,self.p)
        for k in range(len(z)-1,-1,-1):
            x=a[k+len(b)-1]*s%self.p
            z[k]=x
            for j,y in enumerate(b):
                a[k+j]=(a[k+j]-x*y)%self.p
        return trim(z),trim(a)

    def gcd(self,a,b):
        while b:
            a,b=b,self.div(a,b)[1]
        return tuple(x*pow(a[-1],-1,self.p)%self.p for x in a) if a else ()

    def exact(self,a,b):
        q,r=self.div(a,b)
        assert not r
        return q

    def rat(self,a,b=(1,)):
        a=trim(x%self.p for x in a)
        b=trim(x%self.p for x in b)
        assert b
        if not a:
            return ((),(1,))
        g=self.gcd(a,b)
        a,b=self.exact(a,g),self.exact(b,g)
        z=pow(b[-1],-1,self.p)
        return tuple(x*z%self.p for x in a),tuple(x*z%self.p for x in b)

    def plus(self,a,b,sgn=1):
        return self.rat(self.add(self.mul(a[0],b[1]),self.mul(a[1],b[0]),sgn),
                        self.mul(a[1],b[1]))

    def times(self,a,b):
        return self.rat(self.mul(a[0],b[0]),self.mul(a[1],b[1]))

    def inv(self,a):
        return self.rat(a[1],a[0])

    def mm(self,A,B):
        R=[]
        for a in A:
            row=[]
            for b in zip(*B):
                c=self.rat(())
                for x,y in zip(a,b):
                    c=self.plus(c,self.times(x,y))
                row.append(c)
            R.append(row)
        return R

    def mi(self,A):
        d=len(A)
        R=[list(row)+[self.rat((int(i==j),)) for j in range(d)]
           for i,row in enumerate(A)]
        for j in range(d):
            k=next(k for k in range(j,d) if R[k][j][0])
            R[j],R[k]=R[k],R[j]
            z=self.inv(R[j][j])
            R[j]=[self.times(x,z) for x in R[j]]
            for k in range(d):
                if k!=j and R[k][j][0]:
                    z=R[k][j]
                    R[k]=[self.plus(x,self.times(y,z),-1) for x,y in zip(R[k],R[j])]
        return [row[d:] for row in R]

    def common(self,A):
        D=(1,)
        for a in A:
            for _,b in a:
                D=self.mul(self.exact(D,self.gcd(D,b)),b)
        return [[self.mul(a,self.exact(D,b)) for a,b in row] for row in A],D

    def pol_power_map(self,a):
        if not a:
            return ()
        z=[0]*((len(a)-1)*self.p+1)
        for i,x in enumerate(a):
            z[i*self.p]=x
        return tuple(z)

    def mat_frob_small(self,A):
        assert self.p<30
        return [[self.rat(self.pol_power_map(a),self.pol_power_map(b))
                 for a,b in row] for row in A]

def rref(rows,n,p):
    A=[list(x) for x in rows]
    j=0; piv=[]
    for i in range(n):
        k=next((u for u in range(j,len(A)) if A[u][i]),None)
        if k is None:
            continue
        A[j],A[k]=A[k],A[j]
        z=pow(A[j][i],-1,p)
        A[j]=[x*z%p for x in A[j]]
        for u in range(len(A)):
            if u==j or not A[u][i]:
                continue
            z=A[u][i]
            A[u]=[(x-z*y)%p for x,y in zip(A[u],A[j])]
        j+=1; piv.append(i)
        if j==len(A):
            break
    return A,piv

def null(rows,n,p):
    A,piv=rref(rows,n,p)
    ans=[]
    for j in range(n):
        if j in piv:
            continue
        v=[0]*n; v[j]=1
        for k,i in enumerate(piv):
            v[i]=-A[k][j]%p
        ans.append(v)
    return ans

def sparse_core(p, B, EA, D, deg_bound, numvars=1):
    """B/EA is the matrix; input polynomials are dictionaries on exponent tuples."""
    d=len(B); basis=[]
    inds=[v for v in product(range(deg_bound+1),repeat=numvars) if sum(v)<=deg_bound]
    anchors=[(i,x) for i in range(d) for x in inds]
    m=len(anchors)
    location={u:i for i,u in enumerate(anchors)}
    for i in range(m):
        basis.append([int(i==j) for j in range(m)])
    Dp={tuple(p*y for y in k):v for k,v in D.items()}
    def mul(a,b):
        z={}
        for x,u in a.items():
            for y,v in b.items():
                r=tuple(i+j for i,j in zip(x,y))
                z[r]=(z.get(r,0)+u*v)%p
        return {x:u for x,u in z.items() if u}
    # Build the two clearing maps on the fixed dense numerator frame.
    EL=mul(EA,Dp)
    RR=[[mul(D,v) for v in row] for row in B]
    rows={}
    for j,(i,a) in enumerate(anchors):
        for e,v in EL.items():
            r=i,tuple(x+y for x,y in zip(e,a))
            q=rows.setdefault(r,[0]*(2*m)); q[j]=(q[j]+v)%p
        pa=tuple(p*x for x in a)
        for k in range(d):
            for e,v in RR[k][i].items():
                r=k,tuple(x+y for x,y in zip(e,pa))
                q=rows.setdefault(r,[0]*(2*m)); q[m+j]=(q[m+j]-v)%p
    nsteps=0
    while basis:
        n=len(basis)
        M=[]
        for row in rows.values():
            M.append([sum(x*y for x,y in zip(row[:m],u))%p for u in basis]
                    +[sum(x*y for x,y in zip(row[m:],u))%p for u in basis])
        Z=null(M,2*n,p)
        U=[[sum(z[i]*basis[i][j] for i in range(n))%p for j in range(m)] for z in Z]
        assert len(U)<=n
        if len(U)==n:
            break
        basis=U; nsteps+=1
    return basis,location,nsteps,len(rows)

def univar_cases():
    cases=rows=steps=0
    for p in (2,3,5):
        F=Field(p); I=F.rat((1,)); zero=F.rat(()); t=F.rat((0,1))
        inv_t=F.inv(t)
        for mode in range(4):
            if mode==0:
                C=[[I]]; dims=[0]
            elif mode==1:
                C=[[I,t],[zero,I]]; dims=[0]
            elif mode==2:
                C=[[I,zero],[zero,F.rat((1,1))]]; dims=[0,1] if p==2 else [0]
            else:
                C=[[I,I,zero],[zero,I,zero],[zero,zero,I]]; dims=[0,1,2]
            d=len(C)
            for shift in (0,1,2):
                P=[[zero for _ in range(d)] for _ in range(d)]
                for i in range(d):
                    e=(i+shift)%3
                    g=[I,t,inv_t][e]
                    P[i][i]=g
                    if i+1<d and shift:
                        P[i][i+1]=F.rat((1,shift))
                A=F.mm(F.mm(P,C),F.mi(F.mat_frob_small(P)))
                B,EA=F.common(A); N,D=F.common(F.mi(A))
                ld=len(D)-1
                R=ld+max(0,max(len(v)-1 for u in N for v in u)-ld)//(p-1)
                sp=lambda u:{(i,):v for i,v in enumerate(u) if v}
                W,loc,a,b=sparse_core(p,[[sp(u) for u in row] for row in B],
                                      sp(EA),sp(D),R)
                assert len(W)==len(dims),(p,mode,shift,len(W),dims)
                for j in dims:
                    w=[0]*len(loc)
                    for i in range(d):
                        a0,b0=P[i][j]
                        if p==2 and mode==2 and j==1:
                            a0,b0=F.times((a0,b0),F.inv(F.rat((1,1))))
                        H=F.mul(a0,F.exact(D,b0))
                        for e,x in enumerate(H):
                            w[loc[i,(e,)]]=x
                    assert len(rref(W+[w],len(loc),p)[1])==len(W)
                cases+=1;rows+=b;steps+=a
    return cases,steps,rows

def boundary_cases():
    # These challenge sparse exponent handling independent of degree p.
    p=2147483647
    C=[[{(1,):1},{}],[{},{(0,):2}]]
    W,L,a,b=sparse_core(p,C,{(0,):1},{(1,):1},1)
    z=[0]*len(L); z[L[1,(1,)]]=1
    assert len(W)==1 and len(rref(W+[z],len(L),p)[1])==1
    assert b<30
    # u=t1+t2 has a pole at infinity and u/u^3=u^-2;
    # the infinity estimate is attained. Second diagonal t1 is nonconstant.
    B=[[{(0,0):1},{}],[{},{(3,0):1,(2,1):2,(1,2):1}]]
    EA={(2,0):1,(1,1):2,(0,2):1}; D={(1,0):1}
    W2,L2,c,d=sparse_core(3,B,EA,D,2,2)
    v=[0]*len(L2);v[L2[0,(2,0)]]=v[L2[0,(1,1)]]=1
    assert len(W2)==1 and len(rref(W2+[v],len(L2),3)[1])==1
    return a,b,c,d

def main():
    print("Univariate gauge panels, strict core drops, coefficient rows:",*univar_cases())
    print("Binary prime and bivariate tests (drops/rows):",*boundary_cases())

if __name__=="__main__":
    main()
