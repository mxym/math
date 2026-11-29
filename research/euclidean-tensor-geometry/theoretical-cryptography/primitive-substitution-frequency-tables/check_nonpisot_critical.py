from collections import Counter
from fractions import Fraction as F
from functools import cmp_to_key
def plus(x,y):return(x[0]+y[0],x[1]+y[1])
def neg(x):return(-x[0],-x[1])
def sub(x,y):return plus(x,neg(y))
def mul(x,y):return(x[0]*y[0]+2*x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def scale(x,c):return (x[0]*c,x[1]*c)
def div(x,y):
    z=mul(x,(y[0],-y[1])); return scale(z,F(1,y[0]**2-2*y[1]**2))
def sgn(x):
    a,b=x
    if a==0:return (b>0)-(b<0)
    if b==0:return (a>0)-(a<0)
    if a*b>0:return (a>0)-(a<0)
    return ((a*a>2*b*b)-(a*a<2*b*b))*((a>0)-(a<0))
def cmp(x,y):return sgn(sub(x,y))
key=cmp_to_key(cmp)
O=(0,0);I=(1,0);lam=(3,1)
mua=(1,F(-1,2));mub=(0,F(1,2))
def app(w):return ''.join('aab' if c=='a' else 'abbbb' for c in w)
def power(w,n):
    for _ in range(n):w=app(w)
    return w
def cov(l):
    n=0
    while min(len(power(a,n)) for a in "ab")<l:n+=1
    vals={}
    for xy,z in [('aa',mua),('ab',I),('ba',I),('bb',scale(mub,3))]:
        z=div(z,powerf(lam,n+1))
        s=power(xy,n); ma=len(power(xy[0],n))
        for v,t in Counter(s[j:j+l] for j in range(ma)).items():
            vals[v]=plus(vals.get(v,O),scale(z,t))
    return dict(sorted(vals.items()))
def powerf(x,n):
    y=I
    while n:
        if n&1:y=mul(y,x)
        x=mul(x,x);n>>=1
    return y
# 2*integer level length = p * len sigma^k(a) + q * len sigma^k(b) + c
Z=(0,0,0); ONE=(0,0,2); N3=(0,0,-2)
def p3(x,y):return tuple(a+b for a,b in zip(x,y))
def n3(x):return tuple(-a for a in x)
def d3(x,y):return p3(x,n3(y))
def lead(x):return (F(x[0]+x[1],4),F(x[1],4))
def cmp3(x,y):return cmp(lead(x),lead(y)) or ((x[2]>y[2])-(x[2]<y[2]))
key3=cmp_to_key(cmp3)
def cut(x,y,left):
    if x==y:return None
    i=next(j for j,(a,b) in enumerate(zip(x,y)) if a!=b)
    ca=x[:i].count('a');cb=i-ca
    return (2*ca-1,2*cb+1,0) if left else (2*ca+3,2*cb-1,-2)
def chains(v,i,left):
    ds=[cut(v[i],w,left) for w in v]
    unique=sorted(set(x for x in ds if x is not None),key=key3)
    low=Z
    for hi in unique:
        yield (low,hi,frozenset(j for j,d in enumerate(ds) if d is None or cmp3(d,hi)>=0))
        low=p3(hi,ONE)
    yield (low,None,frozenset(j for j,d in enumerate(ds) if d is None))
def project(ds,ls,hs):
    al=[(0,Z),(-1,p3(ds,hs[0]))];au=[(0,ds),(1,n3(ls[0]))]
    if ls[1] is not None:al.append((1,n3(ls[1])))
    if hs[1] is not None:au.append((-1,p3(ds,hs[1])))
    lo=[((0,4,0),1)];hi=[((4,16,-2),1)]
    for a,c in al:
        for b,d in au:
            sl=a-b;df=d3(d,c)
            if sl==0:
                if cmp3(df,Z)<0:return None
            elif sl>0:hi.append((df,sl))
            else:lo.append((n3(df),-sl))
    return (lo,hi)
def leadbound(allbounds,lower):
    return (max if lower else min)((scale(lead(t),F(1,m)) for t,m in allbounds),key=key)
def calc(C=24):
    v=cov(2*C+1); outcome=[]; stats=[]
    for a in 'ab':
        G=[w for w in v if w[C]==a]
        L=[w[:C][::-1] for w in G]; D=[w[C+1:] for w in G]
        width=(2,0,-2) if a=='a' else (0,2,-2)
        ct=ce=0
        for i in range(len(G)):
            for ll in chains(L,i,True):
                for rr in chains(D,i,False):
                    E=ll[2]&rr[2]
                    if min(E)!=i:continue
                    ct+=1
                    V=project(width,ll[:2],rr[:2])
                    if not V:continue
                    ce+=1
                    lo=leadbound(V[0],True);hi=leadbound(V[1],False)
                    if cmp(lo,hi)>0:continue
                    w=O
                    for j in E:w=plus(w,v[G[j]])
                    outcome.append((w,lo,hi,V,G[i],len(E),a))
        stats.append((a,len(G),ct,ce))
    return outcome,stats
def ceildiv(a,b):return -((-a)//b)
def check_integer_projection():
    # A separate exhaustive small rectangle check. The upper/lower clipping
    # of m includes all integer points of the stated tier.
    checks=0
    for D in (3,4,5):
        for l0 in range(0,5):
            for l1 in range(l0,6):
                for r0 in range(0,5):
                    for r1 in range(r0,6):
                        ls=((0,0,2*l0),(0,0,2*l1))
                        hs=((0,0,2*r0),(0,0,2*r1))
                        width=(0,0,2*(D-1))
                        bounds=project(width,ls,hs)
                        brute=[m for m in range(10) if any(l0<=m-j<=l1 and r0<=m+j-(D-1)<=r1 for j in range(D))]
                        if bounds is None:ans=[]
                        else:
                            L,H=bounds
                            L=L[1:]; H=H[1:] # replace the artificial example-specific tier
                            lb=max([0]+[ceildiv(v[2],2*d) for v,d in L])
                            ub=min([9]+[v[2]//(2*d) for v,d in H])
                            ans=list(range(lb,ub+1))
                        assert ans==brute,(D,l0,l1,r0,r1,ans,brute)
                        checks+=1
    return checks

if __name__=="__main__":
    out,st=calc()
    assert st==[('a',36,366,366),('b',89,1051,1051)]
    thick=[(w,l,h) for w,l,h,*_ in out if cmp(l,h)<0]
    assert len(out)==len(thick)==211 and len({w for w,l,h in thick})==10
    A=max((mul(w,h) for w,l,h in thick),key=key)
    B=min((mul(w,l) for w,l,h in thick),key=key)
    HA,PB=div(I,A),div(I,B)
    assert A==(F(9,28),F(15,56)) and B==(F(1,7),F(-5,56))
    assert HA==(-8,F(20,3)) and PB==(32,20)
    print("Ancestor contexts / candidate classes / thick intervals / frequency levels:",sum(x[1] for x in st),sum(x[2] for x in st),len(thick),len({w for w,l,h in thick}))
    print("Integer projection vs exhaustive offset tests:",check_integer_projection())
    print("A, B in ascending basis 1,sqrt(2):",A,B)
    print("Hausdorff mass, radius-packing mass:",HA,PB)
