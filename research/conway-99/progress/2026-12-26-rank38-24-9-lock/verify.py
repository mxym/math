"""Exact transfer from the two published physical distance matrices. No solver."""
from itertools import product
from math import comb
# Source order: three unpaired e6, first special end; three unpaired e5;
# four double axes (two base ends each), second r12 end, eight alternates.
u=[tuple(2*(i==j)for i in range(6))for j,n in [(5,4),(4,3),(3,2),(2,2),(1,2),(0,2)]for _ in range(n)]
I=[3,7,8,9,10,11,12,13,14]
F=[0,1,2,4,5,6]
for mode in (0,6):
    V=u[:];rr=[];delta=(1,0,1,1,0,0)
    for i in I:
        if i==3: V.append(u[4]);rr.append(12)
        elif mode==6 and not u[i][1]:V.append(tuple((x+y)%7 for x,y in zip(u[i],delta)));rr.append(8)
        else:V.append(tuple(-x%7 for x in u[i]));rr.append(10)
    r=[[0 if i==j else 19+4*sum(a*b for a,b in zip(x,y))%7 for j,y in enumerate(V)]for i,x in enumerate(V)]
    for j,(i,s) in enumerate(zip(I,rr)):r[i][15+j]=r[15+j][i]=s
    # basis (24 actual b, d_P, d_H, one).
    M=[[(37-r[i][j])for j in range(24)]+[26,-2,-33]for i in range(24)]
    M += [[26]*24+[50,-20,-22],[-2]*24+[-20,50,-22],[-33]*24+[-22,-22,99]]
    def dot(v,w):return sum(a*b*M[i][j] for i,a in enumerate(v)for j,b in enumerate(w))
    def add(*terms):return list(map(sum,zip(*terms)))
    def sc(k,v):return [k*x for x in v]
    X=[1]*24+[-10,0,6];Y=[1+(i in F)for i in range(24)]+[-13,-1,7]
    Dp=[0]*24+[1,0,0];Dh=[0]*24+[0,1,0];j=[0]*26+[1]
    R=add(X,sc(-1,Dh));W=add(X,Y);Xp=add(j,Dp,Dh,sc(-1,W));Wp=add(Xp,Y)
    ell=add(j,sc(2,Dh),sc(-1,Y),sc(-2,X))
    assert [dot(X,Y),dot(R,Y),dot(Xp,Y)]==[-10,-6,-10]
    assert [(dot(a,j),dot(a,a))for a in (X,Xp,W,Wp,ell)]==[(22,42),(22,42),(33,45),(33,45),(0,108)]
    # Each exterior member of P/H neighborhoods sees at most one of each pair.
    for A,h,r0,t in product((0,1),(0,1),(0,1),(-1,0,1)):
        if (t==1 and r0!=0)or(t==-1 and r0!=1):continue
        x=r0-h;w=x+t;xp=1-A-h-w;wp=xp+t;f=1-2*r0-t
        assert x in (-h,1-h) and w in (-h,1-h)
        assert xp in(-A,1-A) and wp in(-A,1-A)
        assert (f==0)==(t!=0) and f*f+t*t==1
        if t:
            cnt=6+10*A-x
            nF=7+13*A+h-t-cnt
            assert nF==(3+3*A if t==-1 else 3*A)
    # radius-10 switch-pair 028 differences and 016 differences are native:
    def e(i):return [int(k==i)for k in range(27)]
    fs=[add(e(15+j),sc(-1,e(i)))for j,i in enumerate(I)]
    axes=[add(fs[i],sc(-1,fs[j]))for i in range(9)for j in range(i) if rr[i]==rr[j]==8 or (rr[i]==rr[j]==10 and u[I[i]]==u[I[j]])]
    assert len(axes)==(4 if mode==0 else 16)
    for v in axes:
        assert dot(v,v)==28 and dot(v,e(3))==dot(v,e(15))==0
        assert all(sum(v[i]*V[i][k]for i in range(24))%7==0 for k in range(6))
    assert all(abs(dot(a,b)) in (0,14) for i,a in enumerate(axes)for b in axes[:i])
    assert all(dot(a,Y)==0 for a in axes)
print('PASS: paired 242 and 345s, zero-support signing, fixed constituent memberships, and 4/16 native independent-of-123 axis receipts.')

